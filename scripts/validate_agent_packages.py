#!/usr/bin/env python3
"""Validate the provider-neutral agent package layer."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = {"chain-of-command": 28, "webops": 28, "publishing-house": 23, "videoops": 6}
PERMS = {"OBSERVE": 0, "PROPOSE": 1, "ACT": 2}


def validate_collaboration_index(profile_ids: set[str]) -> list[str]:
    path = ROOT / "collaboration-integrations.json"
    if not path.is_file():
        return []
    try:
        index = json.loads(path.read_text())
        if (index.get("schema") != "kujo.collaboration.compatibility/v1"
                or not isinstance(index.get("entries"), list) or len(index["entries"]) > 500):
            raise ValueError("unsupported compatibility index")
        seen = set()
        for entry in index["entries"]:
            required = {"agent_ids", "platform", "host", "protocol_major", "status", "operations"}
            qualified = entry["status"] == "qualified"
            fields = required | ({"setup_url", "qualification_url"} if qualified else set())
            if "preview_url" in entry:
                if (entry["status"] != "experimental" or entry["platform"] != "slack"
                        or not re.fullmatch(r"https://agents[.]kujolang[.]ai/connect-slack(?:-[a-z0-9-]+)?/", entry["preview_url"])):
                    raise ValueError("invalid preview link")
                fields.add("preview_url")
            if set(entry) != fields or entry["protocol_major"] != 1:
                raise ValueError("invalid compatibility fields")
            platform, host = entry["platform"], entry["host"]
            if (platform not in {"local", "slack", "matrix", "teams", "paperclip", "board", "mcp"}
                    or not re.fullmatch(r"[a-z0-9-]{1,60}", host)
                    or entry["status"] not in {"fixture-only", "experimental", "qualified"}):
                raise ValueError("invalid compatibility value")
            if qualified and any(not re.fullmatch(r"https://(?:agents[.]kujolang[.]ai|github[.]com)/[A-Za-z0-9_./-]+", entry[key])
                                 for key in ("setup_url", "qualification_url")):
                raise ValueError("invalid qualification link")
            operations = entry["operations"]
            if (not isinstance(operations, list) or not operations or len(set(operations)) != len(operations)
                    or any(not re.fullmatch(r"[a-z.-]{1,48}", operation) for operation in operations)):
                raise ValueError("invalid compatibility operations")
            profiles = entry["agent_ids"]
            if not isinstance(profiles, list) or not profiles:
                raise ValueError("compatibility entry has no profiles")
            if (entry.get("preview_url") == "https://agents.kujolang.ai/connect-slack/"
                    and (host != "local-setup" or set(profiles) != profile_ids)):
                raise ValueError("Slack setup preview must cover the canonical catalog")
            for agent in profiles:
                key = (agent, platform, host)
                if agent not in profile_ids or key in seen:
                    raise ValueError("unknown or duplicate compatibility profile")
                seen.add(key)
    except (OSError, TypeError, ValueError, KeyError, AttributeError) as exc:
        return [f"collaboration index: {exc}"]
    return []


def main() -> int:
    errors: list[str] = []
    registry_path = ROOT / "agent-registry.json"
    if not registry_path.is_file():
        errors.append("missing agent-registry.json")
        registry = {}
    else:
        registry = json.loads(registry_path.read_text())
    entries = registry.get("agents") if isinstance(registry, dict) else None
    if (not isinstance(entries, list)
            or registry.get("schema") != "kujo.agent.registry/v1"
            or registry.get("agent_count") != sum(PACKAGES.values())
            or len(entries) != registry["agent_count"]):
        errors.append("registry schema or agent inventory does not match the catalog")
        entries = []
    expected_entries: dict[str, dict[str, str]] = {}
    for package, expected in PACKAGES.items():
        folders = [path for path in (ROOT / package).iterdir() if path.is_dir() and (path / "AGENT.md").is_file()]
        if len(folders) != expected:
            errors.append(f"{package}: expected {expected} role directories, found {len(folders)}")
        for folder in folders:
            paths = [folder / name for name in ("AGENT.md", "SKILL.md", "manifest.json", "input.schema.json", "output.schema.json")]
            for path in paths:
                if not path.is_file(): errors.append(f"{folder.name}: missing {path.name}")
            if not (folder / "manifest.json").is_file(): continue
            try: manifest = json.loads((folder / "manifest.json").read_text())
            except json.JSONDecodeError as exc:
                errors.append(f"{folder.name}: invalid manifest JSON: {exc}"); continue
            required = {"schema", "id", "name", "version", "contract", "classification", "permissions", "capabilities", "inputs", "outputs", "handoff", "stop_conditions", "adapters"}
            missing = required - set(manifest)
            if missing: errors.append(f"{folder.name}: manifest missing {sorted(missing)}")
            agent_id = manifest.get("id")
            prefix = "chain" if package == "chain-of-command" else package
            if agent_id != f"{prefix}.{folder.name}" or not isinstance(manifest.get("name"), str):
                errors.append(f"{folder.name}: invalid manifest identity")
            elif agent_id in expected_entries:
                errors.append(f"duplicate agent id: {agent_id}")
            else:
                expected_entries[agent_id] = {
                    "id": agent_id, "name": manifest["name"], "package": package,
                    "path": folder.relative_to(ROOT).as_posix(),
                }
            if manifest.get("schema") != "kujo.agent.manifest/v1": errors.append(f"{folder.name}: manifest schema mismatch")
            perms = manifest.get("permissions", {})
            if perms.get("minimum") not in PERMS or perms.get("maximum") not in PERMS or PERMS.get(perms.get("minimum"), 99) > PERMS.get(perms.get("maximum"), -1): errors.append(f"{folder.name}: invalid permission range")
            if perms.get("enforcement") != "runtime-adapter": errors.append(f"{folder.name}: permission enforcement must be runtime-adapter")
            if manifest.get("contract") != {"agent": "AGENT.md", "skill": "SKILL.md"}: errors.append(f"{folder.name}: contract paths mismatch")
            for schema_name in ("input.schema.json", "output.schema.json"):
                try: json.loads((folder / schema_name).read_text())
                except (OSError, json.JSONDecodeError) as exc: errors.append(f"{folder.name}: invalid {schema_name}: {exc}")
    ids = set(expected_entries)
    if len(ids) != sum(PACKAGES.values()):
        errors.append(f"expected {sum(PACKAGES.values())} unique agent ids, found {len(ids)}")
    listed: set[str] = set()
    for entry in entries:
        key = entry.get("id") if isinstance(entry, dict) else None
        if not isinstance(key, str) or key in listed or expected_entries.get(key) != entry:
            errors.append(f"registry entry does not match a unique canonical role: {key!r}")
        else:
            listed.add(key)
    if listed != ids:
        errors.append(f"registry does not cover {len(ids - listed)} canonical roles")
    errors.extend(validate_collaboration_index(ids))
    if errors:
        print(json.dumps({"valid": False, "errors": errors}, indent=2)); return 1
    print(json.dumps({"valid": True, "agents": len(ids), "packages": PACKAGES}, indent=2)); return 0


if __name__ == "__main__": sys.exit(main())
