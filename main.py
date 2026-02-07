import time
import threading
import json
import os
from datetime import datetime

from win10toast_click import ToastNotifier
from pystray import Icon, MenuItem, Menu
from PIL import Image

toaster = ToastNotifier()

def read_config(config_path):
    with open(config_path, encoding="utf-8") as fp:
        config = json.load(fp)
    return config

def show_notification(config:dict):
    toaster.show_toast(
        title = config["app_name"],
        msg = config["message"],
        icon_path = config["message_icon"],
        duration = config["message_timeout"],
        threaded = True
    )

def notification_loop(config: dict):
    while True:
        time.sleep(config["message_interval"])
        show_notification(config)

def quit_app(icon, item):
    icon.stop()

def create_tray_icon(config:dict):
    menu = Menu(
        MenuItem("Показать уведомление", lambda icon, item: show_notification(config)),
        MenuItem("Выход", quit_app)
    )

    icon = Icon(config["app_name"], Image.open(config["tray_icon"]), config["app_name"], menu)
    return icon

if __name__ == "__main__":
    try:
        config = read_config("config.json")

        threading.Thread(target = lambda: notification_loop(config), daemon=True).start()

        tray_icon = create_tray_icon(config)
        tray_icon.run()
    except Exception as e:
        if os.path.exists("ERR.txt"):
            with open("ERR.txt", "a", encoding="UTF-8") as fp:
                fp.write(f"{datetime.now().strftime("%d/%m/%Y %H:%M:%S")} [ERROR]: {e}\n")
        else:
            with open("ERR.txt", "x", encoding="UTF-8") as fp:
                    fp.write(f"{datetime.now().strftime("%d/%m/%Y %H:%M:%S")} [ERROR]: {e}\n")