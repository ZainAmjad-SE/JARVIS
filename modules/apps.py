import json
import subprocess

REGISTRY_PATH = "app_registry.json"

with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
    APPS = json.load(f)


# Microsoft Store / Windows built-in apps
UWP_APPS = {
    "calculator": "calc.exe",
    "calc": "calc.exe",
    "photos": "start ms-photos:",
    "camera": "start microsoft.windows.camera:",
    "clock": "start ms-clock:",
    "paint": "mspaint.exe",
    "terminal": "wt.exe",
}


def open_application(app_name):

    app_name = app_name.lower().strip()

    # ----------------------------------------
    # 1. Exact registry match
    # ----------------------------------------

    if app_name in APPS:

        subprocess.Popen(APPS[app_name], shell=True)
        return True

    # ----------------------------------------
    # 2. Partial registry match
    # ----------------------------------------

    for name, path in APPS.items():

        if app_name in name or name in app_name:

            subprocess.Popen(path, shell=True)
            return True

    # ----------------------------------------
    # 3. Built-in Windows apps
    # ----------------------------------------

    if app_name in UWP_APPS:

        subprocess.Popen(UWP_APPS[app_name], shell=True)
        return True

    # ----------------------------------------
    # 4. Ask Windows Start Menu database
    # ----------------------------------------

    try:

        ps = f"""
$app = Get-StartApps |
Where-Object {{ $_.Name -like "*{app_name}*" }} |
Select-Object -First 1

if ($app) {{
    Start-Process explorer.exe "shell:AppsFolder\\$($app.AppID)"
    Write-Output "FOUND"
}}
else {{
    Write-Output "NOTFOUND"
}}
"""

        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps],
            capture_output=True,
            text=True
        )

        return result.stdout.strip() == "FOUND"

    except Exception:

        return False