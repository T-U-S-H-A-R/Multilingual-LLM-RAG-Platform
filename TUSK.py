import os
import time
import tkinter as tk
from PIL import Image, ImageTk
from gtts import gTTS

# =========================
# TUSK IMAGE
# =========================

TUSK_IMAGE = r"C:\Users\ts826\Downloads\TUSK.png"


# =========================
# 60 SECOND KOREAN INTRO
# =========================

INTRO = """
나는 터스크다.

그림자 군단에 속한 거대한 마법사.
어둠 속에서 힘을 모으고 전장을 지켜본다.

나는 많은 말을 하지 않는다.
전투에서 중요한 것은 말이 아니라 행동이다.

적이 나타나면 먼저 상황을 살핀다.
적의 위치를 확인하고,
동료의 움직임을 파악한다.

그리고 가장 필요한 순간에
나의 힘을 사용한다.

나는 강력한 마력을 가지고 있다.
하지만 힘을 무작정 사용하지 않는다.

정확한 순간을 기다린다.
기회가 찾아오면,
한 번의 마법으로 전장의 흐름을 바꾼다.

동료가 위험하면 지원한다.
적이 길을 막으면 그 길을 열어준다.

전장이 혼란스러워져도
나는 침착함을 유지한다.

강한 적이 나타나도 물러서지 않는다.
더 강한 힘을 준비한다.

방어하라는 명령을 받으면 그 자리를 지킨다.
공격하라는 명령을 받으면 앞으로 나아간다.

나는 힘을 자랑하기 위해 싸우는 것이 아니다.

주어진 임무를 완수하기 위해 싸운다.

어둠은 나에게 익숙하다.
빛이 없는 곳에서도 나는 멈추지 않는다.

긴 전투가 이어져도 집중력을 잃지 않는다.

나는 터스크.

그림자 군단의 마법사.

명령이 내려지는 순간,
나의 마법이 시작된다.

그리고 임무가 끝날 때까지
나는 결코 물러서지 않는다.
"""


# =========================
# KOREAN VOICE
# =========================

def korean_speak(text):

    filename = "tusk_voice.mp3"

    print("TUSK:")
    print(text)

    try:

        gTTS(
            text=text,
            lang="ko"
        ).save(filename)

        # Windows player
        os.system(
            f'start /min "" "{filename}"'
        )

        # Around 60 seconds
        time.sleep(62)

    finally:

        try:
            if os.path.exists(filename):
                os.remove(filename)
        except:
            pass


# =========================
# SHOW TUSK
# =========================

def show_tusk():

    root = tk.Tk()

    root.attributes("-fullscreen", True)
    root.configure(bg="black")
    root.attributes("-topmost", True)

    # ESC to exit
    root.bind(
        "<Escape>",
        lambda e: root.destroy()
    )

    try:

        image = Image.open(TUSK_IMAGE)

        # Screen size
        width = root.winfo_screenwidth()
        height = root.winfo_screenheight()

        # Lightweight image resize
        image.thumbnail(
            (width, height),
            Image.Resampling.LANCZOS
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

        # Korean speech
        korean_speak(INTRO)

    except FileNotFoundError:

        print("TUSK.png nahi mili:")
        print(TUSK_IMAGE)

    finally:

        root.destroy()


# =========================
# DIRECT START
# =========================

if __name__ == "__main__":
    show_tusk()