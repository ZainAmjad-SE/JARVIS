import os
import json
from pathlib import Path

REGISTRY_FILE = Path("app_registry.json")


def scan_applications():

    print("🔎 Scanning installed applications...")

    applications = {}

    # -------------------------------------------------
    # Start Menu shortcuts
    # -------------------------------------------------

    start_menu_paths = [
        os.path.expandvars(
            r"%APPDATA%\Microsoft\Windows\Start Menu\Programs"
        ),
        os.path.expandvars(
            r"%PROGRAMDATA%\Microsoft\Windows\Start Menu\Programs"
        ),
    ]

    for folder in start_menu_paths:

        if not os.path.exists(folder):
            continue

        for root, dirs, files in os.walk(folder):

            for file in files:

                if file.lower().endswith(".lnk"):

                    name = Path(file).stem.lower()

                    path = os.path.join(root, file)

                    applications[name] = path

    # -------------------------------------------------
    # Save registry
    # -------------------------------------------------

    with open(REGISTRY_FILE, "w", encoding="utf-8") as file:
        json.dump(
            applications,
            file,
            indent=4
        )

    print(
        f"✅ Found {len(applications)} applications."
    )

    print(
        f"💾 Registry saved to {REGISTRY_FILE}"
    )


def load_applications():

    if not REGISTRY_FILE.exists():

        scan_applications()

    with open(REGISTRY_FILE, "r", encoding="utf-8") as file:

        return json.load(file)


if __name__ == "__main__":

    scan_applications()