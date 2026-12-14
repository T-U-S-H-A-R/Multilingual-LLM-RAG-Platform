import os
import time
import tkinter as tk
from PIL import Image, ImageTk
from gtts import gTTS

# =========================
# KAISEL IMAGE
# =========================

KAISEL_IMAGE = r"C:\Users\ts826\Downloads\KAISEL.png"


# =========================
# 60 SECOND GERMAN INTRO
# =========================

INTRO = """
Ich bin Kaisel.

Ein treues Wesen der Schattenarmee.
Meine Stärke liegt in meiner Geschwindigkeit,
meiner Ausdauer und meiner Beweglichkeit.

Ich brauche keine langen Worte.

Wenn ein Auftrag erteilt wird,
bin ich bereit.

Ich beobachte meine Umgebung,
erkenne Gefahren
und bewege mich schnell über das Schlachtfeld.

Meine Geschwindigkeit ist meine größte Stärke.
Doch Geschwindigkeit allein reicht nicht aus.

Ein guter Kämpfer muss wissen,
wann er angreifen und wann er warten muss.

Deshalb bleibe ich aufmerksam.
Ich beobachte den Gegner
und warte auf den richtigen Moment.

Ich fürchte keine schwierigen Wege.

Berge, Wälder und dunkle Schlachtfelder
können mich nicht aufhalten.

Wenn meine Verbündeten Hilfe brauchen,
werde ich kommen.

Wenn ein Gegner den Weg blockiert,
werde ich ihn überwinden.

Meine Aufgabe ist einfach:
bereit zu sein.

Bereit für den nächsten Auftrag.
Bereit für die nächste Herausforderung.

Ich brauche keinen Ruhm.
Meine Loyalität ist genug.

Ich werde meinem Auftrag folgen,
egal wie weit der Weg ist.

Ich werde weitergehen.
Schneller.
Stärker.
Entschlossener.

Ich bin Kaisel.

Ein Wesen aus den Schatten.

Wenn der Befehl kommt,
werde ich losreiten.

Und solange die Mission nicht beendet ist,
werde ich nicht anhalten.
"""


# =========================
# GERMAN VOICE
# =========================

def german_speak(text):

    filename = "kaisel_voice.mp3"

    print("KAISEL:")
    print(text)

    gTTS(
        text=text,
        lang="de"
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
# SHOW KAISEL
# =========================

def show_kaisel():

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

        image = Image.open(KAISEL_IMAGE)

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

        # German speech
        german_speak(INTRO)

    except FileNotFoundError:

        print("KAISEL.png nahi mili.")
        print(KAISEL_IMAGE)

    finally:

        root.destroy()


# =========================
# DIRECT START
# =========================

if __name__ == "__main__":
    show_kaisel()