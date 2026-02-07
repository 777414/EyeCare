from win10toast_click import ToastNotifier

toaster = ToastNotifier()

toaster.show_toast(
    title = "Заголовок",
    msg = "Сообщение",
    icon_path = r"imgs\logo.ico",
    duration = 10,
)