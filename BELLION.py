import os
import time
import tkinter as tk
from PIL import Image, ImageTk
from gtts import gTTS

# =========================
# BELLION IMAGE
# =========================

BELLION_IMAGE = r"C:\Users\ts826\Downloads\BELLION.png"


# =========================
# 60 SECOND ITALIAN INTRO
# =========================

INTRO = """
Io sono Bellion.

Un guerriero dell'esercito delle ombre.
La mia forza nasce dalla disciplina,
dalla velocità e dalla determinazione.

Non ho bisogno di molte parole.

Quando arriva un ordine,
sono pronto ad agire.

Osservo il campo di battaglia,
studio i movimenti dei nemici
e aspetto il momento giusto.

Per me, una battaglia non è solo forza.
È anche una prova di volontà.

Rimango calmo quando la battaglia diventa difficile.

Se il nemico è forte,
divento ancora più determinato.

Se i miei compagni hanno bisogno di aiuto,
rimango al loro fianco.

Ogni movimento deve avere uno scopo.
Ogni decisione deve essere precisa.

Non combatto per la gloria.
Combatto per completare la mia missione.

Io sono Bellion.

Un guerriero delle ombre.
Un combattente sempre pronto.

La mia lealtà è la mia forza.
La mia disciplina è la mia protezione.
La mia volontà è la mia arma.

Il campo di battaglia può cambiare.
I nemici possono cambiare.
Ma la mia determinazione non cambierà.

Quando arriverà il comando,
farò un passo avanti.

Poi un altro.

E continuerò ad avanzare.

Io sono Bellion.

Finché la mia missione non sarà completata,
non mi fermerò.
"""


# =========================
# ITALIAN VOICE
# =========================

def italian_speak(text):

    filename = "bellion_voice.mp3"

    print("BELLION:")
    print(text)

    gTTS(
        text=text,
        lang="it"
    ).save(filename)

    os.system(
        f'start /min "" "{filename}"'
    )

    # Around 60 seconds
    time.sleep(62)

    try:
        os.remove(filename)
    except:
        pass


# =========================
# SHOW BELLION
# =========================

def show_bellion():

    root = tk.Tk()

    root.attributes("-fullscreen", True)
    root.configure(bg="black")
    root.attributes("-topmost", True)

    # ESC = exit
    root.bind(
        "<Escape>",
        lambda e: root.destroy()
    )

    try:

        image = Image.open(BELLION_IMAGE)

        # Screen size
        width = root.winfo_screenwidth()
        height = root.winfo_screenheight()

        # Lightweight resize
        image.thumbnail(
            (width, height)
        )

        photo = ImageTk.PhotoImage(image)

        label = tk.Label(
            root,
            image=photo,
            bg="black"
        )

        label.image = photo
        label.pack(expand=True)

        root.update()

        # Image first
        time.sleep(1)

        # Italian speech
        italian_speak(INTRO)

    except FileNotFoundError:

        print("BELLION.png nahi mili.")
        print(BELLION_IMAGE)

    finally:

        root.destroy()


# =========================
# DIRECT START
# =========================

if __name__ == "__main__":
    show_bellion()