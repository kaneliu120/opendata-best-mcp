#!/usr/bin/env python3
"""Check the agent plugin package against the Agent Plugins v1.0.0 and Agent Skills formats.

    pip install jsonschema pyyaml
    python3 scripts/validate_plugin.py
"""
import json
import pathlib
import re
import sys
import urllib.request

import jsonschema
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins/opendata-best"
SCHEMAS = {
    "plugin.json": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
    "mcp.json": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
}
errors = []


def check(cond, msg):
    if not cond:
        errors.append(msg)


def load(path):
    return json.loads(path.read_text())


for name, url in SCHEMAS.items():
    with urllib.request.urlopen(url, timeout=30) as r:
        schema = json.load(r)
    doc = load(PLUGIN / name)
    validator = jsonschema.validators.validator_for(schema)(schema)
    for e in validator.iter_errors(doc):
        errors.append(f"{name}: {e.message} at {list(e.absolute_path)}")

plugin = load(PLUGIN / "plugin.json")
mcp = load(PLUGIN / "mcp.json")
name = plugin["name"]
check(re.fullmatch(r"[a-z0-9](?:[a-z0-9.-]{0,62}[a-z0-9])?", name) and "--" not in name, "plugin name format")

# Hermes extension: server names must exist in mcp.json; costs must be well formed.
hermes = plugin.get("extensions", {}).get("com.nousresearch.hermes", {}).get("servers", {})
for server, cfg in hermes.items():
    check(server in mcp["mcpServers"], f"hermes extension names unknown server {server}")
    check(cfg.get("trust", "full") in ("full", "untrusted"), "hermes trust value")
    for tool, cost in cfg.get("costs", {}).items():
        val = cost.get("credits") if isinstance(cost, dict) else cost
        ok = (isinstance(val, (int, float)) and val >= 0) or (
            isinstance(val, list) and len(val) == 2 and all(isinstance(v, (int, float)) and v >= 0 for v in val) and val[0] <= val[1])
        check(ok, f"hermes cost for {tool} malformed")

for server, cfg in mcp["mcpServers"].items():
    if cfg["type"] in ("streamable-http", "sse"):
        check(cfg["url"].startswith("https://"), f"{server} url must be https")
        check("headers" not in cfg or not any(k.lower() == "authorization" for k in cfg["headers"]), f"{server} carries a credential header")

# Agent Skills: frontmatter name matches directory, description length.
skills = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
check(skills, "no skills found")
for s in skills:
    text = s.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    check(m, f"{s}: missing frontmatter")
    if not m:
        continue
    fm = yaml.safe_load(m.group(1))
    check(fm.get("name") == s.parent.name, f"{s}: name {fm.get('name')} != dir {s.parent.name}")
    check(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fm.get("name", "")) and len(fm["name"]) <= 64, f"{s}: bad name")
    desc = fm.get("description", "")
    check(0 < len(desc) <= 1024, f"{s}: description length {len(desc)}")
    for link in re.findall(r"\]\((references/[^)]+)\)", text):
        check((s.parent / link).exists(), f"{s}: broken link {link}")

# The other manifests must agree on name, version and server URL.
claude = load(PLUGIN / ".claude-plugin/plugin.json")
claude_mcp = load(PLUGIN / ".mcp.json")
market = load(ROOT / ".claude-plugin/marketplace.json")
codex = load(ROOT / ".agents/plugins/marketplace.json")
gemini = load(ROOT / "gemini-extension.json")
skills_sh = load(ROOT / "skills.sh.json")
url = mcp["mcpServers"][name]["url"]
check(claude["name"] == name and claude["version"] == plugin["version"], "claude plugin.json name/version drift")
check(claude_mcp["mcpServers"][name]["url"] == url, ".mcp.json url drift")
check(load(PLUGIN / "mcp_config.json")["mcpServers"][name]["serverUrl"] == url, "mcp_config.json url drift")
check(gemini["mcpServers"][name]["httpUrl"] == url and gemini["version"] == plugin["version"], "gemini-extension.json drift")
for entry in market["plugins"]:
    check((ROOT / entry["source"] / ".claude-plugin/plugin.json").exists(), f"marketplace source {entry['source']} has no plugin")
for entry in codex["plugins"]:
    src = entry["source"]["path"] if isinstance(entry["source"], dict) else entry["source"]
    check((ROOT / src / "plugin.json").exists(), f"codex marketplace source {src} has no plugin.json")
    check({"installation", "authentication"} <= set(entry.get("policy", {})) and entry.get("category"), "codex entry needs policy + category")
for p in skills_sh["paths"]:
    check((ROOT / p).is_dir(), f"skills.sh path {p} missing")
check((ROOT / gemini.get("contextFileName", "GEMINI.md")).exists(), "gemini context file missing")

if errors:
    print("FAIL")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"OK: {name} {plugin['version']}, {len(skills)} skill(s), servers {list(mcp['mcpServers'])}")
