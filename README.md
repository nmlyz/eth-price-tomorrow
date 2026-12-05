# ETH Price Tomorrow

A small tool that writes a one-day ETH price forecast: a price call, the
thesis behind it, and the level at which the idea is wrong. The forecast is
built from live market data — the current price, the 24-hour move, liquidation
flows and the news behind them — and printed as a short text.

## Usage

```sh
python3 main.py
```

Writes the forecast to `/output/entry.txt` and prints it to stdout.
