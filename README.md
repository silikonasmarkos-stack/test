# Hello World

This repository contains simple Python scripts.

## Usage

Run the hello script with Python:

```bash
python hello.py
```

## Energy prices

Fetch hourly prices from an energypress.gr diagram page, print them, and save them to a text file:

```bash
python energy_prices.py <diagram_url>
```

Prices are written to `energy_prices.txt` in the current directory. Use the `-o` option to choose a different file:

```bash
python energy_prices.py <diagram_url> -o prices.txt
```

If no URL is provided, the script defaults to `https://energypress.gr/`. The page must include a Highcharts configuration with `categories` and `data` arrays.
