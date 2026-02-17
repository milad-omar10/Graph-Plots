#!/usr/bin/env python3
"""Read Excel data and create a smoothed plot.

A "smore plot" here is implemented as:
- Raw data points
- A rolling-mean smoothed curve over the same x/y series

Usage:
    python smore_plot.py --file data.xlsx --x Time --y Sales
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Read Excel data and generate a smoothed (smore) plot."
    )
    parser.add_argument("--file", required=True, help="Path to the Excel file (.xlsx)")
    parser.add_argument("--sheet", default=0, help="Sheet name or index (default: 0)")
    parser.add_argument("--x", required=True, help="Column name for x-axis")
    parser.add_argument("--y", required=True, help="Column name for y-axis")
    parser.add_argument(
        "--window",
        type=int,
        default=5,
        help="Rolling window size for smoothing (default: 5)",
    )
    parser.add_argument(
        "--output",
        default="smore_plot.png",
        help="Output image path (default: smore_plot.png)",
    )
    parser.add_argument(
        "--title",
        default="Smore Plot",
        help="Plot title (default: Smore Plot)",
    )
    return parser.parse_args()


def validate_columns(df: pd.DataFrame, x_col: str, y_col: str) -> None:
    missing = [col for col in [x_col, y_col] if col not in df.columns]
    if missing:
        raise ValueError(
            f"Missing column(s): {missing}. Available columns: {list(df.columns)}"
        )


def build_smore_plot(
    df: pd.DataFrame,
    x_col: str,
    y_col: str,
    window: int,
    output_path: Path,
    title: str,
) -> None:
    plot_df = df[[x_col, y_col]].dropna().copy()

    # Convert x to numeric/date where possible; preserve as-is otherwise.
    try:
        plot_df[x_col] = pd.to_datetime(plot_df[x_col])
        plot_df = plot_df.sort_values(x_col)
    except (ValueError, TypeError):
        pass

    # Ensure y is numeric for smoothing.
    plot_df[y_col] = pd.to_numeric(plot_df[y_col], errors="coerce")
    plot_df = plot_df.dropna(subset=[y_col])

    if plot_df.empty:
        raise ValueError("No valid data left after cleaning for plotting.")

    plot_df["smoothed"] = (
        plot_df[y_col].rolling(window=max(1, window), min_periods=1).mean()
    )

    plt.figure(figsize=(10, 6))
    plt.scatter(plot_df[x_col], plot_df[y_col], alpha=0.6, label="Raw data")
    plt.plot(plot_df[x_col], plot_df["smoothed"], linewidth=2.5, label="Smoothed")
    plt.title(title)
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    plt.legend()
    plt.grid(alpha=0.25)
    plt.tight_layout()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=150)
    plt.close()


def main() -> None:
    args = parse_args()
    input_path = Path(args.file)
    output_path = Path(args.output)

    if not input_path.exists():
        raise FileNotFoundError(f"Excel file not found: {input_path}")

    df = pd.read_excel(input_path, sheet_name=args.sheet)
    validate_columns(df, args.x, args.y)

    build_smore_plot(
        df=df,
        x_col=args.x,
        y_col=args.y,
        window=args.window,
        output_path=output_path,
        title=args.title,
    )

    print(f"Saved smore plot to: {output_path}")


if __name__ == "__main__":
    main()
