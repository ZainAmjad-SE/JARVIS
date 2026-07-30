import psutil


def get_battery_percentage():

    battery = psutil.sensors_battery()

    if battery is None:
        return "Battery information is unavailable."

    percent = round(battery.percent)

    if battery.power_plugged:
        return f"The battery is at {percent} percent and is currently charging."

    return f"The battery is at {percent} percent."