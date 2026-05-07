from fontTools.ttLib import TTFont
from bulletmaxx.fonts import get_font_path

# Cache loaded fonts to avoid re-parsing .ttf files
_FONT_CACHE: dict[str, TTFont] = {}


def _load_font(font_name: str) -> TTFont:
    """Load and cache a TTFont by name."""
    key = font_name.lower()
    if key not in _FONT_CACHE:
        path = get_font_path(font_name)
        _FONT_CACHE[key] = TTFont(str(path))
    return _FONT_CACHE[key]


def measure_text_width(text: str, font_name: str, size_pt: float) -> float:
    """Measure text width in inches using font glyph metrics.

    Args:
        text: The string to measure.
        font_name: Font name (e.g. "Calibri").
        size_pt: Font size in points.

    Returns:
        Width of the text in inches.
    """
    font = _load_font(font_name)
    cmap = font.getBestCmap()
    glyph_set = font.getGlyphSet()
    units_per_em = font["head"].unitsPerEm

    total_units = 0
    for char in text:
        code_point = ord(char)
        glyph_name = cmap.get(code_point)
        if glyph_name and glyph_name in glyph_set:
            total_units += glyph_set[glyph_name].width
        else:
            # Fallback: use space width for unmapped characters
            space_name = cmap.get(ord(" "))
            if space_name and space_name in glyph_set:
                total_units += glyph_set[space_name].width

    # Convert font units → inches
    # font units → points: (total_units / units_per_em) * size_pt
    # points → inches: / 72
    width_inches = (total_units / units_per_em) * size_pt / 72

    return width_inches


def measure_bullet(
    text: str,
    font: str = "Calibri",
    size: int = 10,
    usable_width: float = 6.0,
) -> dict:
    """Measure a bullet and return fit data.

    Returns:
        dict with text_width, usable_width, fit_percent, status
    """
    text_width = measure_text_width(text, font, size)
    fit_percent = round((text_width / usable_width) * 100, 1)

    if fit_percent > 100:
        status = "overflow"
    elif fit_percent < 90:
        status = "short"
    else:
        status = "good"

    return {
        "text_width": round(text_width, 3),
        "usable_width": usable_width,
        "fit_percent": fit_percent,
        "status": status,
    }
