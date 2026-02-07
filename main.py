from win10toast_click import ToastNotifier
from pystray import Icon, MenuItem, Menu
from PIL import Image

toaster = ToastNotifier()

def show_notification():
    toaster.show_toast(
        title = "Заголовок",
        msg = "Сообщение",
        icon_path = r"imgs\logo.ico",
        duration = 10,
    )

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
    tray_icon = create_tray_icon()
    tray_icon.run()