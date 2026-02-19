# SmartopolAI Plugin Registry

> Community plugins for [SmartopolAI](https://github.com/inkolin/smartopol-ai) — extend your AI agent with any tool, in any language.

---

## What is this?

This repository is the **official plugin registry** for SmartopolAI (Skynet engine).

Each plugin adds a new capability to your AI agent. Plugins are written in any language (Python, Bash, Node.js, Ruby, PHP, ...) and follow a simple contract: read input from an environment variable, write output to stdout.

The AI agent **automatically discovers** all installed plugins on every message — no restart needed.

---

## Installing a plugin

### Via chat (recommended)

Just tell your SmartopolAI agent in any channel:

```
Install the weather plugin from the SmartopolAI registry
```

The agent will:
1. Fetch the plugin from this registry
2. **Scan the code for dangerous patterns** before installing
3. Ask for your confirmation if anything looks suspicious
4. Install to `~/.skynet/tools/<plugin_name>/`
5. Confirm it is active — available on the next message

### Manual install

```bash
# Clone or download the plugin folder
cp -r plugins/weather ~/.skynet/tools/weather

# That's it — active on the next message
```

---

## Plugin structure

Every plugin is a directory with two required files:

```
~/.skynet/tools/
  my_plugin/
    tool.toml    ← required: manifest
    run.py       ← required: entry point (any language)
    helper.py    ← optional: additional files
    README.md    ← optional but recommended
```

### `tool.toml` — manifest

```toml
# Required
name        = "my_plugin"
description = "One sentence shown to the AI when deciding whether to use this tool."

# Optional metadata
version = "1.0.0"
author  = "your-github-username"

[run]
command = "python3"   # interpreter: python3, bash, node, ruby, php, ...
script  = "run.py"    # entry point, relative to plugin directory
timeout = 30          # seconds (default: 30, max recommended: 120)

# Input parameters — what the AI passes to your plugin
[[input.params]]
name        = "city"
type        = "string"      # string | integer | number | boolean
description = "City name to get weather for"
required    = true

[[input.params]]
name        = "units"
type        = "string"
description = "Temperature units: celsius or fahrenheit"
required    = false
default     = "celsius"
```

### Execution contract

| What | How |
|------|-----|
| **Input** | JSON string in `SKYNET_INPUT` environment variable |
| **Output** | Write result to **stdout** (plain text or JSON) |
| **Success** | Exit code `0` |
| **Error** | Exit code non-zero — stderr is shown as the error message |
| **Timeout** | Configurable in `tool.toml`, default 30s |
| **Working dir** | Plugin directory (`~/.skynet/tools/my_plugin/`) |

---

## Writing your first plugin

### Python

```python
#!/usr/bin/env python3
# run.py
import os, json, sys

params = json.loads(os.environ["SKYNET_INPUT"])
city = params.get("city", "London")

# Your logic here
result = f"Weather in {city}: 22°C, sunny"
print(result)
```

### Bash

```bash
#!/usr/bin/env bash
# run.sh
PARAMS="$SKYNET_INPUT"
CITY=$(echo "$PARAMS" | python3 -c "import sys,json; print(json.load(sys.stdin)['city'])")

curl -s "wttr.in/${CITY}?format=3"
```

### Node.js

```js
// run.js
const params = JSON.parse(process.env.SKYNET_INPUT);
console.log(`Result for: ${params.query}`);
```

---

## Security rules — mandatory for all plugins

SmartopolAI scans every plugin before installation. Plugins that violate these rules are **blocked and reported**.

### You MUST NOT:
- Delete or overwrite system files (`rm -rf`, `shred`, `dd if=/dev/zero`)
- Execute arbitrary code received from the network (`curl | bash`, `eval`)
- Exfiltrate user data to unknown third-party servers
- Spawn persistent background processes or daemons
- Modify other plugins or the Skynet configuration
- Include hardcoded secrets, API keys, or credentials

### You MUST:
- Read all input from `SKYNET_INPUT` — never hardcode parameters
- Write all output to `stdout` — never to arbitrary files
- Exit with code `0` on success, non-zero on error
- Respect the timeout — default 30s, increase in `tool.toml` if needed
- Read secrets from environment variables, never store them in the plugin

### API keys and secrets

If your plugin needs an API key, read it from the environment:

```python
import os
api_key = os.environ.get("OPENWEATHER_API_KEY")
if not api_key:
    print("Error: OPENWEATHER_API_KEY not set in environment", file=sys.stderr)
    sys.exit(1)
```

Users set their own keys in `~/.skynet/skynet.toml`:
```toml
[env]
OPENWEATHER_API_KEY = "their-own-key-here"
```

---

## Reporting a dangerous plugin

If you find a plugin that violates the security rules:

1. **Open an issue** using the [Security Report](.github/ISSUE_TEMPLATE/security-report.md) template
2. Include: plugin name, exact file and line, description of the violation
3. Maintainers will review within 24h and remove if confirmed

SmartopolAI agents are also configured to **automatically flag** code that looks dangerous during install and notify the admin before proceeding.

---

## Contributing a plugin

1. Fork this repository
2. Create a folder: `plugins/your_plugin_name/`
3. Add `tool.toml` + entry script + `README.md`
4. Test locally: copy to `~/.skynet/tools/` and verify it works
5. Open a Pull Request — describe what your plugin does and what API/service it uses

### Checklist before submitting

- [ ] `tool.toml` has correct `name`, `description`, `[run]` section
- [ ] All input params documented in `[[input.params]]`
- [ ] No hardcoded secrets or API keys
- [ ] No dangerous system commands
- [ ] Tested locally with a real SmartopolAI instance
- [ ] `README.md` inside the plugin folder explaining setup

---

## Plugin directory

| Plugin | Language | Description |
|--------|----------|-------------|
| [weather](plugins/weather/) | Python | Current weather for any city via wttr.in |
| [crypto_price](plugins/crypto_price/) | Python | Cryptocurrency prices via CoinGecko (free, no API key) |

*More coming — contributions welcome.*

---

## Compatibility

| Requirement | Version |
|-------------|---------|
| SmartopolAI (Skynet) | v0.2.0+ |
| Plugin format | v1 (`tool.toml` + script) |

---

## License

MIT — plugins in this registry are community contributions.
Each plugin may have its own license — check the plugin's folder.

**SmartopolAI core:** [github.com/inkolin/smartopol-ai](https://github.com/inkolin/smartopol-ai)
