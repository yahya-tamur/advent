# better than a .sh file?
import os

copier = ""
if os.getenv("WAYLAND_DISPLAY"):
    copier = "wl-paste"
elif os.getenv("DISPLAY"):
    copier = "xsel -b"
else:
    print("Not sure what command to use to copy the clipboard in your operating system")
    print("Edit the write_input.py file to accomodate")
    exit()


if os.system(f'{copier} > input') == 0:
    print("wrote clipboard to file ./input")
