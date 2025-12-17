import webview
import screeninfo
import os

# Screen positioning
screen = screeninfo.get_monitors()[0]
win_width, win_height = 400, 1000
x = screen.width - win_width
y = screen.height - win_height

window = webview.create_window(
    "Mini-Browse",
    "https://www.deepl.com",
    width=win_width,
    height=win_height,
    x=x,
    y=y
)

webview.start(private_mode=False, storage_path="./webview_storage")
