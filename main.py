import base64
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    parts = sorted(HERE.glob("img_*.txt"))
    data = base64.b64decode("".join(p.read_text().strip() for p in parts))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    out.write_bytes(data)
    assert out.read_bytes() == data and len(data) > 1000
    assert data[:3] == b"\xff\xd8\xff"  # JPEG magic, gate accepts JPEG


if __name__ == "__main__":
    main()
