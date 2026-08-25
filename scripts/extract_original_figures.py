from __future__ import annotations

from pathlib import Path
import pymupdf as fitz

REPO = Path(__file__).resolve().parents[1]
SHARED_SOURCES = REPO.parent / "sources"
OUT = REPO / "figures"

# Physical PDF page number (1-based), then crop rectangle in PDF points.
# The appendix starts on physical PDF p.450 (printed p.437).
CROPS: dict[str, tuple[int, tuple[float, float, float, float]]] = {
    "1_3": (450, (165, 305, 305, 432)),
    "1_10": (451, (65, 108, 220, 205)),
    "1_11": (451, (260, 105, 390, 205)),
    "1_13": (451, (245, 290, 385, 390)),
    "1_15": (452, (55, 60, 230, 190)),
    "1_17": (452, (65, 215, 215, 310)),
    "1_21": (452, (285, 190, 375, 310)),
    "2_4": (455, (80, 295, 195, 460)),
    "2_5": (455, (240, 365, 410, 460)),
    "3_3": (457, (245, 85, 375, 190)),
    "3_6": (457, (65, 460, 225, 580)),
    "4_20": (461, (125, 315, 305, 410)),
    "5_2": (462, (150, 55, 305, 205)),
    "5_3": (462, (50, 225, 230, 285)),
    "5_9": (462, (55, 480, 235, 610)),
    "5_10": (462, (245, 460, 390, 610)),
    "6_6": (463, (75, 365, 205, 455)),
    "6_12": (464, (75, 160, 190, 245)),
    "6_16": (464, (80, 390, 175, 480)),
    "6_19": (464, (235, 385, 390, 480)),
    "13_2": (472, (80, 170, 210, 270)),
    "13_9": (472, (260, 300, 355, 472)),
    "13_16": (473, (155, 270, 310, 435)),
}


def find_source() -> Path:
    candidates = []
    for pdf in SHARED_SOURCES.glob("*.pdf"):
        try:
            with fitz.open(pdf) as doc:
                if doc.page_count == 494:
                    candidates.append(pdf)
        except Exception:
            continue
    preferred = [p for p in candidates if "理论力学" in p.name]
    if len(preferred) == 1:
        return preferred[0]
    # Stable fallback for the compact 494-page searchable copy used by this repo.
    compact = [p for p in candidates if 25_000_000 <= p.stat().st_size <= 40_000_000]
    if len(compact) == 1:
        return compact[0]
    raise RuntimeError(f"Cannot uniquely identify source textbook PDF under {SHARED_SOURCES}")


def main() -> None:
    source = find_source()
    OUT.mkdir(parents=True, exist_ok=True)
    with fitz.open(source) as doc:
        for key, (page_number, rect_tuple) in CROPS.items():
            page = doc[page_number - 1]
            pix = page.get_pixmap(
                matrix=fitz.Matrix(3, 3),
                clip=fitz.Rect(*rect_tuple),
                colorspace=fitz.csGRAY,
                alpha=False,
            )
            target = OUT / f"original_fig_{key}.png"
            pix.save(target)
            print(f"{target.relative_to(REPO)} <- source PDF p.{page_number} {rect_tuple}")


if __name__ == "__main__":
    main()
