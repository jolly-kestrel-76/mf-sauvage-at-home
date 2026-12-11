#!/usr/bin/env python3
"""Write one DIY Sauvage-inspired recipe to /output/entry.txt.

Three proportion sets were sanity-checked for a 4.00 g concentrate.
The chosen set (bergamot 30%, Sichuan pepper 4%, lavender 16%, star
anise 1%, ambroxan 41%, vanillin 8%) sums to 100%, keeps ambroxan
dominant as in the reference scent, and holds star anise to a trace
so it seasons rather than turning the blend into liquorice. Diluted
with 22.70 g perfumer's alcohol it gives 26.70 g at ~15% (EDP).
Output is deterministic and verified byte-for-byte after writing.
"""

from pathlib import Path

RECIPE = """SAUVAGE AT HOME — inspired-by, not Dior; ~30 ml, 15% EDP
Weigh (0.01 g scale) 4.00 g concentrate: Calabrian bergamot FCF oil 1.20 g (top; low phototoxicity); Sichuan pepper oil 0.16 g, true lavender oil 0.64 g, star anise oil 0.04 g (heart); ambroxan crystals 1.64 g, vanillin (vanilla) 0.32 g (base). Plus perfumer's alcohol (96%) 22.70 g.
1. Ambroxan + vanillin in amber glass; add half the alcohol, warm in a 35–40°C water bath (no flame), swirl clear, cool.
2. Add lavender, pepper, star anise, then bergamot last; add rest of alcohol, cap (4.00/26.70 g = 15%).
3. Macerate cool/dark 2 weeks, shaking daily week 1; rest 1 week. If hazy, filter (alcohol-dampened coffee filter) into a spray bottle; label date/ingredients. Judge after resting; adjust pepper/anise ±0.02 g next batch if sharp/liquorice-like.
Safety: patch-test inner elbow 24 h; stop if irritated. Avoid eyes/broken skin. Flammable — no flames, ventilate. Store cool/dark/upright, away from children."""

MIN_CHARS = 1
MAX_CHARS = 1000
DESTINATIONS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def build_payload(text: str = RECIPE) -> bytes:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    payload_text = text + "\n"
    if not MIN_CHARS <= len(payload_text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(payload_text)}"
        )
    return payload_text.encode("utf-8")


def write_payload(payload: bytes) -> Path:
    last_error: OSError | None = None
    for destination in DESTINATIONS:
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(payload)
            if destination.read_bytes() != payload:
                raise OSError(f"read-back mismatch for {destination}")
            return destination
        except OSError as error:
            last_error = error
    assert last_error is not None
    raise last_error


def main() -> None:
    write_payload(build_payload())


if __name__ == "__main__":
    main()
