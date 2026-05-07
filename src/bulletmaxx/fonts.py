import os
import platform
from pathlib import Path


def _get_system_font_dirs() -> list[Path]:
    """Return font directories for the current OS."""
    system = platform.system()
    dirs = []

    if system == "Windows":
        dirs.append(Path("C:/Windows/Fonts"))
    elif system == "Darwin":
        dirs.append(Path("/Library/Fonts"))
        dirs.append(Path("/System/Library/Fonts"))
        dirs.append(Path.home() / "Library" / "Fonts")
    else:  # Linux
        dirs.append(Path("/usr/share/fonts"))
        dirs.append(Path("/usr/local/share/fonts"))
        dirs.append(Path.home() / ".fonts")

    return [d for d in dirs if d.exists()]


def build_font_map() -> dict[str, Path]:
    """Scan system font directories and return a {name: path} lookup."""
    fonts: dict[str, Path] = {}

    for font_dir in _get_system_font_dirs():
        for path in font_dir.rglob("*"):
            if path.suffix.lower() in (".ttf", ".otf"):
                name = path.stem.lower()
                fonts[name] = path

    return fonts


# Built once on import
_FONT_MAP: dict[str, Path] | None = None


def get_font_map() -> dict[str, Path]:
    """Return the cached font map, building it on first call."""
    global _FONT_MAP
    if _FONT_MAP is None:
        _FONT_MAP = build_font_map()
    return _FONT_MAP


def get_font_path(name: str) -> Path:
    """Look up a font by name. Tries exact match, then substring match."""
    font_map = get_font_map()
    key = name.lower().replace(" ", "")

    # Exact match
    if key in font_map:
        return font_map[key]

    # Substring match — find fonts that contain the query
    matches = [(k, v) for k, v in font_map.items() if key in k]
    if matches:
        # Prefer shortest name (most likely the regular weight)
        matches.sort(key=lambda x: len(x[0]))
        return matches[0][1]

    available = sorted(set(font_map.keys()))
    raise FileNotFoundError(
        f"Font '{name}' not found on this system. "
        f"Available fonts: {', '.join(available[:20])}..."
    )
