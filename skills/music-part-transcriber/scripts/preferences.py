"""Read or save user-selected MuseScore output policy outside the skill installation."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile

POLICIES = ("always", "ask", "on-demand")


def default_path():
    if sys.platform == "win32":
        base = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return base / "MusicPartTranscriber" / "preferences.json"


def load(path):
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Preferences must be a JSON object")
    if "musescore_policy" in data and data["musescore_policy"] not in POLICIES:
        raise ValueError("Unknown MuseScore policy; retain this file and resolve the value")
    return data


def save(path, policy):
    if policy not in POLICIES:
        raise ValueError("Unknown MuseScore policy")
    data = load(path)
    data["musescore_policy"] = policy
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=".preferences-", delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(json.dumps(data, indent=2) + "\n")
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, help="Explicit project or test preference file")
    parser.add_argument("--set", choices=POLICIES, dest="policy")
    args = parser.parse_args()
    path = (args.file or default_path()).expanduser().resolve()
    data = save(path, args.policy) if args.policy else load(path)
    print(json.dumps({"path": str(path), "musescore_policy": data.get("musescore_policy"),
                      "configured": "musescore_policy" in data}, indent=2))


if __name__ == "__main__":
    main()
