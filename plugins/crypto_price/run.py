#!/usr/bin/env python3
"""Crypto price plugin for SmartopolAI — uses CoinGecko public API (no key required)."""
import os
import json
import sys
import urllib.request

params = json.loads(os.environ["SKYNET_INPUT"])
coin = params.get("coin", "").strip().lower()

if not coin:
    print("Error: coin parameter is required", file=sys.stderr)
    sys.exit(1)

url = (
    f"https://api.coingecko.com/api/v3/simple/price"
    f"?ids={coin}&vs_currencies=usd&include_24hr_change=true"
)
try:
    req = urllib.request.Request(url, headers={"User-Agent": "SmartopolAI/1.0"})
    with urllib.request.urlopen(req, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    if coin not in data:
        print(f"Unknown coin: '{coin}'. Try 'bitcoin', 'ethereum', 'solana'.", file=sys.stderr)
        sys.exit(1)

    price = data[coin]["usd"]
    change = data[coin].get("usd_24h_change", 0)
    direction = "▲" if change >= 0 else "▼"
    print(f"{coin.capitalize()}: ${price:,.2f} USD  {direction} {abs(change):.2f}% (24h)")
except Exception as e:
    print(f"Error fetching price for '{coin}': {e}", file=sys.stderr)
    sys.exit(1)
