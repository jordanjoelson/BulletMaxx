from fastmcp import FastMCP
from bulletmaxx.measure import measure_bullet

mcp = FastMCP("BulletMaxx")


@mcp.tool()
def measure_bullet_tool(
    text: str,
    font: str = "Calibri",
    size: int = 10,
    usable_width: float = 6.0,
) -> dict:
    """Measure a resume bullet's text width against the available line width.

    Args:
        text: The bullet text to measure.
        font: Font name used in the resume (e.g. "Calibri", "Arial", "Times New Roman").
        size: Font size in points.
        usable_width: Available line width in inches (page width minus margins and indent).

    Returns:
        text_width: Measured width of the text in inches.
        usable_width: The target line width in inches.
        fit_percent: How much of the line the text fills (100% = perfect fit).
        status: "good" (90-100%), "short" (<90%), or "overflow" (>100%).
    """
    return measure_bullet(text, font, size, usable_width)


def main():
    mcp.run()


if __name__ == "__main__":
    main()
