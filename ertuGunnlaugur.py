from tkinter import messagebox

from PIL import Image, ImageTk
import tkinter as tk
from tkinter import simpledialog
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DEAG_DIR = BASE_DIR / "deags"


nDeag = random.randint(1, 12)
imageDir = DEAG_DIR / f'{nDeag}.png'

#imageDir = 'assets/endings/bus.png'
question = 'Einn upp í Gunnlaugur, hversu mikill Gunnlaugur ert þú í dag?'

ROOT = tk.Tk()
ROOT.withdraw()
# the input dialog
USER_INP = simpledialog.askstring(title="Gunnlaugur?",
                                  prompt=question)

cx = (USER_INP or "").strip().lower()

if cx in ['gunnlaugur', 'deag', 'seag', 'smeag',
          'sígúl', 'deagúl', 'draslið',
          'svanglaugur', 'brundlaugur', 'seagúl', 'gunni', 'gunniernir']:
    popup = tk.Toplevel(ROOT)
    popup.title("Gunnlaugur")
    popup.geometry("600x500")  

    image = ImageTk.PhotoImage(Image.open(imageDir).resize((550, 400))) 

    tk.Label(popup, text="Þú ert Gunnlaugur í dag!").pack()
    tk.Label(popup, image=image).pack()
    tk.Button(popup, text="OK", command=popup.destroy).pack()

    ROOT.wait_window(popup)

else:
    messagebox.showinfo(title="Ekki Gunnlaugur", message="Þú ert ekki Gunnlaugur í dag, reyndu aftur seinna!")


ROOT.destroy()
