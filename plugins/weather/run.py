#!/usr/bin/env python3
"""Weather plugin for SmartopolAI — uses wttr.in (no API key required)."""
import os
import json
import sys
import urllib.request

params = json.loads(os.environ["SKYNET_INPUT"])
city = params.get("city", "").strip()

if not city:
    print("Error: city parameter is required", file=sys.stderr)
    sys.exit(1)

url = f"https://wttr.in/{urllib.parse.quote(city)}?format=3"
try:
    import urllib.parse
    url = f"https://wttr.in/{urllib.parse.quote(city)}?format=3"
    with urllib.request.urlopen(url, timeout=10) as response:
        result = response.read().decode("utf-8").strip()
    print(result)
except Exception as e:
    print(f"Error fetching weather for '{city}': {e}", file=sys.stderr)
    sys.exit(1)
