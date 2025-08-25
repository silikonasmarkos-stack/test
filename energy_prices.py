import argparse
import re
import sys
from typing import List, Tuple

import requests


def parse_chart_data(html: str) -> Tuple[List[str], List[float]]:
    """Extract hour categories and price data from a Highcharts config block.

    The page at energypress.gr uses a JavaScript chart with arrays like
    ``categories: ["01:00", "02:00", ...]`` and ``data: [100.5, 101.0, ...]``.
    This function searches the HTML for those arrays and returns them.
    """
    categories_match = re.search(r"categories\s*:\s*\[(.*?)\]", html, re.S)
    data_match = re.search(r"data\s*:\s*\[(.*?)\]", html, re.S)
    if not (categories_match and data_match):
        raise ValueError("Could not locate chart data in page")

    hours = [c.strip().strip("'\"") for c in categories_match.group(1).split(',')]
    price_strings = re.findall(r"[0-9]+(?:\.[0-9]+)?", data_match.group(1))
    prices = [float(p) for p in price_strings]
    if len(hours) != len(prices):
        raise ValueError("Mismatched lengths for hours and prices")
    return hours, prices


def fetch_prices(url: str) -> Tuple[List[str], List[float]]:
    """Fetch the energypress diagram page and parse prices."""
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    return parse_chart_data(resp.text)


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Print hourly energy prices from an energypress diagram page"
    )
    parser.add_argument(
        "url",
        nargs="?",
        default="https://energypress.gr/",
        help="URL to the energypress diagram page",
    )
    parser.add_argument(
        "-o",
        "--outfile",
        default="energy_prices.txt",
        help="write output to this text file",
    )
    args = parser.parse_args(argv)

    try:
        hours, prices = fetch_prices(args.url)
    except Exception as exc:  # network or parsing errors
        print(f"Error fetching or parsing data: {exc}")
        return 1

    with open(args.outfile, "w", encoding="utf-8") as fh:
        for hour, price in zip(hours, prices):
            line = f"{hour}: {price}"
            print(line)
            fh.write(line + "\n")

    print(f"Prices written to {args.outfile}")
    return 0


if __name__ == "__main__":  # pragma: no cover - script entry point
    raise SystemExit(main())
