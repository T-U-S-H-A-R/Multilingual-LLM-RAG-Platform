import os
import time
import tkinter as tk
from PIL import Image, ImageTk
from gtts import gTTS

# =========================
# BERU IMAGE
# =========================

BERU_IMAGE = r"C:\Users\ts826\Downloads\BERU.png"


# =========================
# 60 SECOND HINDI INTRO
# =========================

INTRO = """
मैं बेरू हूँ।

छाया सेना का एक शक्तिशाली योद्धा।
मेरी पहचान मेरी गति, शक्ति और निष्ठा से है।

मैं युद्ध के मैदान को ध्यान से देखता हूँ।
दुश्मन कहाँ है,
वह किस दिशा में बढ़ रहा है,
और उसका अगला कदम क्या हो सकता है—
मैं हर चीज़ पर नज़र रखता हूँ।

मैं केवल शक्ति के भरोसे युद्ध नहीं करता।
सही समय पर सही कदम उठाना ही असली शक्ति है।

जब आदेश मिलता है,
तो मैं बिना किसी डर के आगे बढ़ता हूँ।

दुश्मन कितना भी मजबूत क्यों न हो,
मैं पीछे नहीं हटता।

अगर मेरे साथियों को सहायता चाहिए,
तो मैं सबसे पहले उनके पास पहुँचता हूँ।

मेरी गति मेरी सबसे बड़ी ताकत है।
मैं तेज़ी से एक स्थान से दूसरे स्थान तक पहुँच सकता हूँ।

लेकिन मैं अपनी शक्ति को बेकार नहीं करता।
मैं हर कदम सोच-समझकर उठाता हूँ।

मैं दुश्मन की कमजोरियों को पहचानता हूँ
और सही समय का इंतज़ार करता हूँ।

जब वह समय आता है,
तो मैं पूरी शक्ति के साथ आगे बढ़ता हूँ।

मुश्किल परिस्थिति मुझे रोक नहीं सकती।
खतरनाक दुश्मन मुझे पीछे नहीं हटा सकता।

क्योंकि मेरी निष्ठा मेरे डर से बड़ी है।

मैं अपने स्वामी के आदेश का सम्मान करता हूँ।
जो जिम्मेदारी मुझे दी जाती है,
उसे पूरा करना मेरा कर्तव्य है।

मैं बेरू हूँ।

छाया सेना का योद्धा।

रास्ता कितना भी कठिन हो,
मैं आगे बढ़ता रहूँगा।

दुश्मन कितने भी हों,
मैं उनका सामना करता रहूँगा।

और जब तक मेरा मिशन पूरा नहीं होता,
मैं रुकूँगा नहीं।

मैं बेरू हूँ।

तेज़, शांत और हमेशा तैयार।

आदेश मिलते ही,
मैं आगे बढ़ने के लिए तैयार हूँ।
"""


# =========================
# HINDI VOICE
# =========================

def hindi_speak(text):

    filename = "beru_voice.mp3"

    print("BERU:")
    print(text)

    gTTS(
        text=text,
        lang="hi"
    ).save(filename)

    # Windows default player
    os.system(f'start /min "" "{filename}"')

    # Around 60 seconds
    time.sleep(62)

    try:
        os.remove(filename)
    except:
        pass


# =========================
# SHOW BERU
# =========================

def show_beru():

    root = tk.Tk()

    root.attributes("-fullscreen", True)
    root.configure(bg="black")
    root.attributes("-topmost", True)

    # ESC = exit
    root.bind("<Escape>", lambda e: root.destroy())

    try:

        image = Image.open(BERU_IMAGE)

        # Lightweight resize
        width = root.winfo_screenwidth()
        height = root.winfo_screenheight()

        image.thumbnail((width, height))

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

        # Then Hindi speech
        hindi_speak(INTRO)

    except FileNotFoundError:

        print("BERU.png nahi mili:")
        print(BERU_IMAGE)

    finally:

        root.destroy()


# =========================
# DIRECT START
# =========================

if __name__ == "__main__":
    show_beru()