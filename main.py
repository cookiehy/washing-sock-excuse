import os
from pathlib import Path

# Washing machine voice: first person, the spin cycle it blames, the
# partner sock's bass-pedal kicking as the grudge, drawer as revenge.
LINE = (
    "I ate the left sock on the spin cycle because its partner "
    "kicked my drum every wash like a bass pedal; now let it keep "
    "time alone in your drawer."
)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
