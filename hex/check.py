"""Compare Hex settings with this profile. Never print the user's settings."""
import json
from pathlib import Path
import subprocess
import sys


def compare(profile, settings):
    for key in ("transcription.model", "transcription.language", "dictation_hotkey",
                "clean_up_what_i_say", "vocabulary_boost"):
        state = "missing" if key not in settings else (
            "match" if settings[key] == profile[key] else "different")
        yield f"{key}: {state}"
    mode = settings["dictation_processing.default_mode"]
    for rule in profile["replacements"]:
        phrase = rule["matched_phrase"]
        outputs = [item["output"] for item in mode["replacements"]
                   if item["matched_phrase"].casefold() == phrase.casefold()]
        state = "missing" if not outputs else (
            "match" if outputs == [rule["output"]] else "review")
        yield f"{phrase}: {state}"


def main():
    profile = json.loads(Path(__file__).with_name("profile.json").read_text(encoding="utf-8"))
    try:
        result = subprocess.run(["hex", "settings", "list", "--json"], check=True,
                                capture_output=True, timeout=10)
        settings = {v["key"]: v["value"] for v in json.loads(result.stdout)["settings"]}
        lines = list(compare(profile, settings))
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError, AttributeError):
        sys.exit("Could not read the expected Hex settings. Check 'hex --version' or compare manually.")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
