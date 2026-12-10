from pathlib import Path

OBSERVATION = (
    "Four billion years of tides, and the tenants finally looked back, "
    "waved, and left footprints on my lawn"
)
VERDICT = "three stars, would orbit again."
ENTRY = ": ".join((OBSERVATION, VERDICT))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
