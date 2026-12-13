"""Compare local files with the published Hub metadata snapshot. No network or model loading."""
import argparse
import hashlib
import json
from pathlib import Path


def verify(path, record):
    size = path.stat().st_size
    if size != record["bytes"]:
        return f"size mismatch ({size} bytes, expected {record['bytes']})"
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    if digest.hexdigest() != record["sha256"]:
        return "SHA-256 mismatch"
    return "OK"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", help="full Hugging Face repository ID")
    parser.add_argument("directory", type=Path, help="folder containing the listed files")
    args = parser.parse_args()
    data = json.loads(Path(__file__).with_name("manifest.json").read_bytes())
    models = [m for m in data["models"] if m["repo"] == args.repo]
    if len(models) != 1 or not models[0]["files"]:
        parser.error("expected one matching repository with files in manifest.json")
    model = models[0]
    print(model["repo"], model["revision"])
    failed = False
    for record in model["files"]:
        name = record["path"]
        if not name or Path(name).name != name or name in (".", ".."):
            parser.error("expected a plain filename")
        try:
            result = verify(args.directory / name, record)
        except FileNotFoundError:
            result = "missing file"
        except OSError as exc:
            result = str(exc)
        print(name, result)
        failed |= result != "OK"
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
