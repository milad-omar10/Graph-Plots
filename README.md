# Graph-Plots

A simple script to read Excel data and create a **smore plot** (raw points + smoothed trend line).

## Requirements

Install dependencies:

```bash
pip install pandas matplotlib openpyxl
```

## Usage

```bash
python smore_plot.py --file data.xlsx --x Date --y Sales --window 7 --output charts/smore_plot.png
```

### Arguments

- `--file`: Path to your Excel file (`.xlsx`)
- `--sheet`: Sheet name or index (default: `0`)
- `--x`: Column for x-axis
- `--y`: Column for y-axis
- `--window`: Rolling mean window size for smoothing (default: `5`)
- `--output`: Output image file path (default: `smore_plot.png`)
- `--title`: Custom chart title (default: `Smore Plot`)

## Example

If your Excel file has columns `Month` and `Revenue`:

```bash
python smore_plot.py --file sales.xlsx --x Month --y Revenue --window 3
```

This will create `smore_plot.png` in the current directory.
