"""ETH price call for tomorrow: prints a short forecast (price call, thesis,
invalidation level) and writes it to /output/entry.txt."""

import os

ENTRY = (
    "Call: ETH closes tomorrow near $1,420, trading $1,380\u2013$1,450.\n"
    "Thesis: today's \u221217% was a liquidation cascade, not new fundamentals "
    "\u2014 $2.3B of longs were force-closed in one hour, ETH open interest "
    "shrank sharply, and the trigger, the NSA quantum warning, carries no "
    "near-term threat to ETH (the agencies themselves say so). Forced sellers "
    "are now flushed; with fear at 9/100, the marginal flow flips to "
    "short-covering and dip-buying at the January 2023 low.\n"
    "Wrong if: an hourly close below $1,280, today's low \u2014 that would mean "
    "real spot selling, not liquidations, is driving the move.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
