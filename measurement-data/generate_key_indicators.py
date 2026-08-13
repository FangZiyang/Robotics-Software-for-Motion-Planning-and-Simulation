"""Generate the key-indicator figure directly from the measured CSV.

The script intentionally has one data source: ``summary.csv``.  Keeping the
counts out of the plotting code prevents the figure from drifting away from
the measurement table when a binary item is re-audited.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Indicator:
    label: str
    metric_fragment: str
    qualifies: Callable[[str], bool]


def starts_yes(value: str) -> bool:
    return value.strip().lower().startswith("yes")


def records_tool(value: str) -> bool:
    return value.strip().lower() not in {"", "no", "none", "unclear", "n/a"}


INDICATORS = (
    Indicator(
        "Expected user characteristics documented",
        "Are expected user characteristics documented?",
        starts_yes,
    ),
    Indicator(
        "Explicit coding standard identified",
        "Explicit identification of a coding standard?",
        starts_yes,
    ),
    Indicator(
        "Compatible OS versions listed",
        "Are compatible operating system versions listed?",
        starts_yes,
    ),
    Indicator(
        "Required package versions listed",
        "Are required package versions listed?",
        starts_yes,
    ),
    Indicator(
        "Development process defined",
        "Is the development process defined?",
        starts_yes,
    ),
    Indicator(
        "Code review / contribution guide",
        "Is there any information on how code is reviewed",
        starts_yes,
    ),
    Indicator("Unit tests available", "Are unit tests available?", starts_yes),
    Indicator(
        "Installation validation procedure available",
        "Is there a specified way to validate the installation?",
        starts_yes,
    ),
    Indicator("Release notes published", "Are there release notes?", starts_yes),
    Indicator(
        "Getting-started tutorial present",
        "Is there a getting started tutorial?",
        starts_yes,
    ),
    Indicator(
        "Installation instructions present",
        "Are there installation instructions?",
        starts_yes,
    ),
    Indicator(
        "Installation automation provided",
        "Is there something in place to automate the installation",
        starts_yes,
    ),
    Indicator(
        "Issue tracking via GitHub or equivalent",
        "What issue tracking tool is employed?",
        records_tool,
    ),
    Indicator(
        "Version control via git",
        "Which version control system is in use?",
        records_tool,
    ),
)


def read_counts(csv_path: Path) -> tuple[int, list[tuple[str, int, int]]]:
    with csv_path.open(newline="", encoding="utf-8-sig") as stream:
        rows = list(csv.reader(stream))

    if not rows or len(rows[0]) < 2:
        raise ValueError(f"No package columns found in {csv_path}")

    total = len(rows[0]) - 1
    if total != 28:
        raise ValueError(f"Expected 28 packages, found {total} in {csv_path}")

    results: list[tuple[str, int, int]] = []
    for indicator in INDICATORS:
        matches = [row for row in rows if indicator.metric_fragment in row[0]]
        if len(matches) != 1:
            raise ValueError(
                f"Expected one row containing {indicator.metric_fragment!r}; "
                f"found {len(matches)}"
            )
        values = matches[0][1:]
        if len(values) != total:
            raise ValueError(f"Malformed row for {indicator.label!r}")
        count = sum(indicator.qualifies(value) for value in values)
        percent = round(100 * count / total)
        results.append((indicator.label, count, percent))

    # Python's sort is stable, preserving the declared order for equal values.
    results.sort(key=lambda item: item[2])
    return total, results


def blend_color(percent: int) -> tuple[float, float, float]:
    light = (0xDE, 0xEB, 0xF7)
    dark = (0x08, 0x51, 0x9C)
    ratio = percent / 100
    return tuple(
        (light[channel] + (dark[channel] - light[channel]) * ratio) / 255
        for channel in range(3)
    )


def draw_chart(output_path: Path, total: int, rows: list[tuple[str, int, int]]) -> None:
    width, height = 675, 369
    plot_left, plot_right = 205, 653
    plot_bottom, plot_top = 31, 330
    plot_width = plot_right - plot_left
    row_step = (plot_top - plot_bottom) / len(rows)
    bar_height = 17

    output_path.parent.mkdir(parents=True, exist_ok=True)
    chart = canvas.Canvas(str(output_path), pagesize=(width, height), invariant=1)
    chart.setTitle("Selected template indicators across the 28 packages")

    chart.setFillColorRGB(0.05, 0.05, 0.05)
    chart.setFont("Times-Bold", 14)
    chart.drawString(6, 349, f"Selected template indicators across the {total} packages")

    chart.setStrokeColorRGB(0.84, 0.84, 0.84)
    chart.setLineWidth(0.8)
    for tick in range(0, 101, 10):
        x = plot_left + plot_width * tick / 100
        chart.line(x, plot_bottom, x, plot_top)
        chart.setFillColorRGB(0.08, 0.08, 0.08)
        chart.setFont("Times-Roman", 8.5)
        chart.drawCentredString(x, 16, str(tick))

    chart.setStrokeColorRGB(0.35, 0.35, 0.35)
    chart.line(plot_left, plot_bottom, plot_right, plot_bottom)
    chart.setFont("Times-Bold", 11)
    chart.drawCentredString((plot_left + plot_right) / 2, 2, f"% of {total} packages")

    for index, (label, _count, percent) in enumerate(rows):
        centre_y = plot_top - (index + 0.5) * row_step
        bar_y = centre_y - bar_height / 2
        bar_width = plot_width * percent / 100

        chart.setFillColorRGB(0.06, 0.06, 0.06)
        chart.setFont("Times-Roman", 8.5)
        chart.drawRightString(plot_left - 7, centre_y - 3, label)

        chart.setFillColorRGB(*blend_color(percent))
        chart.rect(plot_left, bar_y, bar_width, bar_height, stroke=0, fill=1)

        chart.setFillColorRGB(0.12, 0.12, 0.12)
        chart.setFont("Times-Roman", 8.5)
        value_x = min(plot_left + bar_width + 3, width - 14)
        chart.drawString(value_x, centre_y - 3, str(percent))

    chart.showPage()
    chart.save()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "summary.csv")
    parser.add_argument(
        "--output", type=Path, default=ROOT / "figures" / "fig_key_indicators.pdf"
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    total, rows = read_counts(args.input)
    draw_chart(args.output, total, rows)
    for label, count, percent in rows:
        print(f"{label}: {count}/{total} ({percent}%)")


if __name__ == "__main__":
    main()
