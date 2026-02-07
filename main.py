import time
import threading
import json

from win10toast_click import ToastNotifier
from pystray import Icon, MenuItem, Menu
from PIL import Image

toaster = ToastNotifier()

def read_config(config_path):
    with open(config_path, encoding="utf-8") as fp:
        config = json.load(fp)
    return config

def show_notification():
    toaster.show_toast(
        title = "Заголовок",
        msg = "Сообщение",
        icon_path = r"imgs\logo.ico",
        duration = 10,
        threaded = True
    )

def notification_loop():
    while True:
        time.sleep(10)
        show_notification() 

def quit_app(icon, item):
    icon.stop()

def create_tray_icon():
    menu = Menu(
        MenuItem("Показать уведомление", lambda icon, item: show_notification()),
        MenuItem("Выход", quit_app)
    )

    icon = Icon("EyeCare", Image.open(r"imgs\notify.ico"), "EyeCare", menu)
    return icon

if __name__ == "__main__":
    config = read_config("config.json")

    threading.Thread(target = lambda: notification_loop(), daemon=True).start()

    tray_icon = create_tray_icon()
    tray_icon.run()