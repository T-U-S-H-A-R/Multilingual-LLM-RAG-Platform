import os
import time
import tkinter as tk
from PIL import Image, ImageTk
from gtts import gTTS

# =========================
# TANK IMAGE
# =========================

TANK_IMAGE = r"C:\Users\ts826\Downloads\TANK.png"


# =========================
# 60 SECOND FRENCH INTRO
# =========================

INTRO = """
Je suis Tank.

Un puissant guerrier de l'armée des ombres.
Ma mission est simple :
protéger mes alliés et avancer sans reculer.

Je n'ai pas besoin de beaucoup de mots.
Lorsque l'ordre est donné,
je suis prêt à combattre.

Je reste en première ligne.
J'observe les ennemis,
je protège mes alliés
et je garde ma position.

Même lorsque le combat devient difficile,
je continue d'avancer.

Pour moi, la véritable force
n'est pas seulement la puissance physique.
C'est la volonté de rester debout
et de continuer malgré les difficultés.

Je ne cherche pas la gloire.
Je cherche à accomplir ma mission.

Mon corps est mon bouclier.
Ma détermination est mon arme.
Ma loyauté est ma force.

Je suis Tank.

Un guerrier de l'ombre.
Un protecteur.
Un combattant toujours prêt.

Peu importe la puissance de l'ennemi,
je resterai debout.

Peu importe la difficulté du chemin,
je continuerai d'avancer.

Tant que ma mission ne sera pas terminée,
je ne reculerai pas.
"""


# =========================
# FRENCH VOICE
# =========================

def french_speak(text):

    filename = "tank_voice.mp3"

    print("TANK:")
    print(text)

    gTTS(
        text=text,
        lang="fr"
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
# SHOW TANK
# =========================

def show_tank():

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

        image = Image.open(TANK_IMAGE)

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

        # French speech
        french_speak(INTRO)

    except FileNotFoundError:

        print("TANK.png nahi mili.")
        print(TANK_IMAGE)

    finally:

        root.destroy()


# =========================
# DIRECT START
# =========================

if __name__ == "__main__":
    show_tank()