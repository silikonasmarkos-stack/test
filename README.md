# Hello World

This repository contains simple Python scripts.

## Usage

Run the hello script with Python:

```bash
python hello.py
```

## Energy prices

Fetch hourly prices from an energypress.gr diagram page and print them:

```bash
python energy_prices.py <diagram_url>
```

If no URL is provided, the script defaults to `https://energypress.gr/`. The page must include a Highcharts configuration with `categories` and `data` arrays.
