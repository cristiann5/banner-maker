import pyfiglet
import time

FONTS = ["slant", "big", "block", "doom"]

def make_banner(text: str, font: str = "slant") -> str:
    return pyfiglet.figlet_format(text, font=font)

if  __name__ == "__main__":
    title = input("Choose what text you want, to Exit type 'exit': ").strip()
if title == 'exit':
    exit()
if title in FONTS:
     print(f"Fonts: {FONTS}")

font = input(f"Choose the font ({'; '.join(f.title() for f in FONTS)}): ").strip().lower()

if font == "exit":
    exit()
else:
    print(make_banner(title, font))
    time.sleep(1)
    print("Here's your banner!")
