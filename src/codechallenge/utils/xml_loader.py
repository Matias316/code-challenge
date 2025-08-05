from pathlib import Path

def load_sample_xml(filename: str) -> str:
    path = Path(__file__).parent.parent / "examples" / filename
    return path.read_text(encoding="utf-8")
