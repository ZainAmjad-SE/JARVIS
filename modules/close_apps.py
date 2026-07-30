
import time
import psutil
import win32gui
import win32con
import win32process
import win32api
import win32com.client


# =========================================================
# FIND WINDOWS BELONGING TO A PROCESS
# =========================================================

def get_process_windows(pid):

    windows = []

    def callback(hwnd, _):

        if not win32gui.IsWindowVisible(hwnd):
            return True

        try:
            _, window_pid = win32process.GetWindowThreadProcessId(hwnd)

            if window_pid == pid:
                title = win32gui.GetWindowText(hwnd)

                if title.strip():
                    windows.append(hwnd)

        except Exception:
            pass

        return True

    win32gui.EnumWindows(callback, None)

    return windows


# =========================================================
# FIND THE APPLICATION USING THE REGISTRY
# =========================================================

def find_application_windows(app_name):

    app_name = app_name.lower().strip()

    windows = []

    # -----------------------------------------------------
    # Read the existing application registry
    # -----------------------------------------------------

    try:

        from modules.apps import APPS

    except Exception as e:

        print(f"⚠️ Could not load application registry: {e}")
        return []

    # -----------------------------------------------------
    # Find registry entries matching what the user said
    # -----------------------------------------------------

    matching_apps = []

    for name, path in APPS.items():

        name_lower = name.lower()

        if (
            app_name == name_lower
            or app_name in name_lower
            or name_lower in app_name
        ):

            matching_apps.append(
                (name_lower, path)
            )

    if not matching_apps:

        print(
            f"⚠️ No application registry entry "
            f"found for {app_name}."
        )

        return []


    # -----------------------------------------------------
    # Get the executable behind each shortcut
    # -----------------------------------------------------

    for name, shortcut_path in matching_apps:

        try:

            # Windows shortcut
            shell = win32com.client.Dispatch(
                "WScript.Shell"
            )

            shortcut = shell.CreateShortCut(
                shortcut_path
            )

            target = shortcut.Targetpath

            if not target:
                continue

            target_name = target.lower().split("\\")[-1]

            print(
                f"🔎 {name} → {target_name}"
            )


            # -------------------------------------------------
            # Find processes whose executable matches target
            # -------------------------------------------------

            for process in psutil.process_iter(
                ["pid", "name", "exe"]
            ):

                try:

                    process_exe = process.info["exe"]

                    process_name = process.info["name"]

                    if not process_exe:
                        continue

                    if (
                        process_exe.lower() == target.lower()
                        or (
                            process_name
                            and process_name.lower()
                            == target_name
                        )
                    ):

                        windows.extend(
                            get_process_windows(
                                process.info["pid"]
                            )
                        )

                except (
                    psutil.NoSuchProcess,
                    psutil.AccessDenied,
                    psutil.ZombieProcess
                ):

                    continue

        except Exception as e:

            print(
                f"⚠️ Could not inspect "
                f"{name}: {e}"
            )


    return list(dict.fromkeys(windows))


# =========================================================
# CLOSE APPLICATION
# =========================================================

def close_application(app_name):

    app_name = app_name.lower().strip()

    if not app_name:

        print("⚠️ No application name supplied.")

        return False


    print(
        f"🔎 Finding the window for {app_name}..."
    )


    windows = find_application_windows(
        app_name
    )


    # -----------------------------------------------------
    # Nothing found
    # -----------------------------------------------------

    if not windows:

        print(
            f"⚠️ {app_name} is not currently open."
        )

        return False


    # -----------------------------------------------------
    # Close each matching application window
    # -----------------------------------------------------

    closed_any = False


    for hwnd in windows:

        try:

            title = win32gui.GetWindowText(hwnd)

            print(
                f"🔴 Closing: {title}"
            )


            # Bring the target window to the front
            try:

                win32gui.ShowWindow(
                    hwnd,
                    win32con.SW_RESTORE
                )

                win32gui.SetForegroundWindow(
                    hwnd
                )

            except Exception:

                pass


            time.sleep(0.15)


            # -------------------------------------------------
            # Send Alt + F4
            # -------------------------------------------------

            win32api.keybd_event(
                win32con.VK_MENU,
                0,
                0,
                0
            )

            win32api.keybd_event(
                win32con.VK_F4,
                0,
                0,
                0
            )

            win32api.keybd_event(
                win32con.VK_F4,
                0,
                win32con.KEYEVENTF_KEYUP,
                0
            )

            win32api.keybd_event(
                win32con.VK_MENU,
                0,
                win32con.KEYEVENTF_KEYUP,
                0
            )


            closed_any = True

            time.sleep(0.7)


        except Exception as e:

            print(
                f"⚠️ Could not close window: {e}"
            )


    # -----------------------------------------------------
    # Verify
    # -----------------------------------------------------

    time.sleep(0.5)


    still_open = []


    for hwnd in windows:

        try:

            if (
                win32gui.IsWindow(hwnd)
                and win32gui.IsWindowVisible(hwnd)
            ):

                still_open.append(hwnd)

        except Exception:

            pass


    if not still_open and closed_any:

        print(
            f"✅ {app_name} successfully closed."
        )

        return True


    print(
        f"❌ {app_name} could not be completely closed."
    )

    return False