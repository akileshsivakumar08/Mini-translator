import webview
import screeninfo
import os
import pystray
from PIL import Image, ImageDraw
from pystray import MenuItem as item
import multiprocessing as mp

def webview_process():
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

def create_image():
    image = Image.new('RGB', (64, 64), color='black')
    dc = ImageDraw.Draw(image)
    dc.rectangle((16, 16, 48, 48), fill='white')
    return image

def setup_tray():
    menu = pystray.Menu(
        item('Open Mini-Browse', lambda: mp.Process(target=webview_process, daemon=True).start(), default=True, visible=False),
        item('Exit', lambda icon: icon.stop())
    )
    icon = pystray.Icon('Mini-Browse', create_image(), menu=menu)
    icon.run()

if __name__ == '__main__':
    mp.freeze_support()
    setup_tray()
