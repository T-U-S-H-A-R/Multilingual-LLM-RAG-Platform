import os
import time
import tkinter as tk
from PIL import Image, ImageTk
from gtts import gTTS

# =========================
# GREED IMAGE
# =========================

GREED_IMAGE = r"C:\Users\ts826\Downloads\GREED.png"


# =========================
# 60 SECOND CHINESE INTRO
# =========================

INTRO = """
我是格里德。

我是一名来自黑暗军团的战士。
沉默是我的力量，战斗是我的道路。

进入战场之前，
我会观察周围的一切。

敌人的位置，
他们的行动，
以及他们的弱点，
我都会仔细判断。

我不会因为敌人强大而退缩。

真正的战士不会因为困难而放弃。
越是危险的战场，
越需要保持冷静。

我的力量不是为了炫耀。
它是为了完成任务。

当命令下达的时候，
我会立刻行动。

如果敌人挡在前方，
我就突破他们的防线。

如果同伴遇到危险，
我就会站在他们身边。

如果战场陷入混乱，
我会保持冷静。

我知道自己的责任。

我会观察敌人的动作，
寻找他们的破绽，
然后抓住最好的机会。

我不害怕失败。
每一次战斗，
都会让我变得更加强大。

黑暗不会让我迷失方向。
孤独也不会让我停止前进。

只要任务还没有结束，
我就不会停下来。

我是格里德。

黑暗军团中的战士。

我不为荣誉而战，
也不会因为恐惧而逃跑。

我只会完成自己的使命。

无论敌人是谁，
无论战场在哪里，
只要命令到来，

我就会拿起武器，
向前迈出一步。

然后继续前进。

我是格里德。

我的道路只有一个方向。

那就是胜利。
"""


# =========================
# CHINESE VOICE
# =========================

def chinese_speak(text):

    filename = "greed_voice.mp3"

    print("GREED:")
    print(text)

    try:

        gTTS(
            text=text,
            lang="zh-CN"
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
# SHOW GREED
# =========================

def show_greed():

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

        image = Image.open(GREED_IMAGE)

        # Screen size
        width = root.winfo_screenwidth()
        height = root.winfo_screenheight()

        # Lightweight resize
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

        # Chinese speech
        chinese_speak(INTRO)

    except FileNotFoundError:

        print("GREED.png nahi mili:")
        print(GREED_IMAGE)

    finally:

        root.destroy()


# =========================
# DIRECT START
# =========================

if __name__ == "__main__":
    show_greed()