"""Local English-to-Korean title translation for the personal community reader."""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
import venv
from pathlib import Path


PROJECT = Path(__file__).resolve().parent.parent
MODEL_REVISION = "9e63a771e9ec358ef812d2ea149d97e16d5f8cee"
MODEL_URL = f"https://huggingface.co/mydubber-org/nllb-200-distilled-600M-ct2-int8/resolve/{MODEL_REVISION}/"
# Meta NLLB-200 distilled, distributed in CTranslate2 format under CC BY-NC 4.0.
MODEL_FILES = {
    "config.json": (233, "72901fbd8abd89fb5cf4a388f26fc681f5c4c58a1e1a88b30b879f107270e7ee"),
    "model.bin": (619704329, "2dd4860e679616ff223f46b7d8262d816996a7f25aea0adc39836131b1ef8558"),
    "shared_vocabulary.json": (6177383, "768aa4170693765cb4c62fc485ea4fd954cd3e5a44bc645d11d83f41f2393776"),
    "sentencepiece.bpe.model": (4852054, "14bb8dfb35c0ffdea7bc01e56cea38b9e3d5efcdcb9c251d6b40538e1aab555a"),
    "LICENSE": (19347, "41003d4a74749c0220e33dd415042164b5a1093ed401f36277234f772d22d3d0"),
}


def _python(runtime):
    engine = runtime / "engine"
    return engine / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def _model_ready(model):
    return all((model / name).is_file() and (model / name).stat().st_size == size
               for name, (size, _) in MODEL_FILES.items())


def _download_model_file(path, size, expected_hash):
    if path.is_file() and path.stat().st_size == size:
        with path.open("rb") as existing:
            if hashlib.file_digest(existing, "sha256").hexdigest() == expected_hash:
                return

    request = urllib.request.Request(MODEL_URL + path.name + "?download=true",
                                     headers={"User-Agent": "SignalDeskTranslation/1.0"})
    digest = hashlib.sha256()
    temporary = None
    try:
        with urllib.request.urlopen(request, timeout=60) as response, tempfile.NamedTemporaryFile(
            dir=path.parent, prefix=path.name + ".", suffix=".download", delete=False,
        ) as output:
            temporary = Path(output.name)
            for chunk in iter(lambda: response.read(1024 * 1024), b""):
                if output.tell() + len(chunk) > size:
                    raise ValueError(f"번역 모델 파일이 예상 크기를 넘었습니다. {path.name}")
                output.write(chunk)
                digest.update(chunk)
        if temporary.stat().st_size != size or digest.hexdigest() != expected_hash:
            raise ValueError(f"번역 모델 파일의 크기 또는 지문이 일치하지 않습니다. {path.name}")
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def install(root):
    """Install the translator into the private store without altering system Python."""
    runtime = root / "translation-runtime"
    python = _python(runtime)
    if not python.is_file():
        venv.EnvBuilder(with_pip=True).create(runtime / "engine")
    subprocess.run([str(python), "-m", "pip", "--disable-pip-version-check", "install", "--only-binary=:all:",
                    "ctranslate2==4.9.1", "sentencepiece==0.2.1"], check=True)
    model = runtime / "nllb"
    model.mkdir(exist_ok=True)
    for name, (size, expected_hash) in MODEL_FILES.items():
        _download_model_file(model / name, size, expected_hash)
    if not re.search(r"[가-힣]", translate_batch(root, ["A search tool for local documents"])[0]):
        raise RuntimeError("설치된 영한 번역기의 실행 확인에 실패했습니다.")


def translate_batch(root, titles):
    runtime = root / "translation-runtime"
    python = _python(runtime)
    if not python.is_file() or not _model_ready(runtime / "nllb"):
        raise RuntimeError("로컬 영한 번역기가 설치되지 않아 원문 제목을 표시합니다.")
    try:
        completed = subprocess.run(
            [str(python), "-X", "utf8", "-B", "-m", "housing_watch.community_translation",
             "--worker", "--root", str(root)],
            cwd=PROJECT, input=json.dumps(titles, ensure_ascii=False), encoding="utf-8",
            capture_output=True, check=True, timeout=45,
        )
        result = json.loads(completed.stdout)
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        raise RuntimeError("로컬 영한 번역을 마치지 못해 원문 제목을 표시합니다.") from exc
    if not isinstance(result, list) or len(result) != len(titles) or not all(isinstance(v, str) for v in result):
        raise RuntimeError("로컬 영한 번역 결과를 읽지 못해 원문 제목을 표시합니다.")
    return [title.strip() for title in result]


def _infer(model, titles):
    import ctranslate2
    import sentencepiece

    tokenizer = sentencepiece.SentencePieceProcessor(model_file=str(model / "sentencepiece.bpe.model"))
    translator = ctranslate2.Translator(str(model), device="cpu", compute_type="int8", intra_threads=2)
    # These prefixes identify Hacker News post types rather than the text to translate.
    text = [re.sub(r"^(?:Show|Ask|Tell) HN:\s*", "", title, flags=re.I) for title in titles]
    encoded = tokenizer.encode([title.replace("–", "-").replace("—", "-") for title in text], out_type=str)
    tokens = [["eng_Latn", *pieces, "</s>"] for pieces in encoded]
    translations = translator.translate_batch(tokens, target_prefix=[["kor_Hang"] for _ in tokens], beam_size=4)
    return [tokenizer.decode(item.hypotheses[0][1:]) for item in translations]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Install the community home’s offline English-to-Korean translator.")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--install", action="store_true")
    action.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--root", type=Path, default=PROJECT / "data" / "personal-research")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.worker:
        print(json.dumps(_infer(root / "translation-runtime" / "nllb", json.load(sys.stdin)), ensure_ascii=False))
    elif sys.version_info < (3, 11):
        parser.error("설치는 Python 3.11 이상에서 실행하세요.")
    else:
        install(root)
