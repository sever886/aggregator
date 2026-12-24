#!/usr/bin/env python3
"""
Inject PUSH_TOKEN from environment into config.json's storage.token field.
This script is called by GitHub Actions workflow before running process.py.
"""
import json
import os
import sys

def main():
    # Get config path from SUBSCRIBE_CONF env var, default to subscribe/config.json
    conf_path = os.environ.get("SUBSCRIBE_CONF", "subscribe/config.json")
    
    # Get token from PUSH_TOKEN env var
    token = os.environ.get("PUSH_TOKEN", "")
    
    if not token:
        print("WARNING: PUSH_TOKEN secret is empty, push will fail", file=sys.stderr)
    
    # Read config
    try:
        with open(conf_path, "r", encoding="utf-8") as f:
            cfg = json.load(f)
    except FileNotFoundError:
        print(f"ERROR: Config file not found: {conf_path}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON in config: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Inject token
    if "storage" not in cfg:
        cfg["storage"] = {}
    cfg["storage"]["token"] = token
    
    # Write back
    try:
        with open(conf_path, "w", encoding="utf-8") as f:
            json.dump(cfg, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"ERROR: Failed to write config: {e}", file=sys.stderr)
        sys.exit(1)
    
    print(f"Successfully injected push token into {conf_path}")
    print(f"Token length: {len(token)}")

if __name__ == "__main__":
    main()