import os
import time
import tkinter as tk
from PIL import Image, ImageTk
from gtts import gTTS

# ================================
# IGRIS IMAGE
# ================================

IGRIS_IMAGE = r"C:\Users\ts826\Downloads\IGRIS.png"


# ================================
# 60 SECOND JAPANESE INTRO
# ================================

INTRO = """
私はイグリス。

影の軍勢に仕える騎士。
静かに立ち、主君の命令を待つ剣士だ。

私は多くを語らない。
戦場で必要なのは、
冷静な判断と揺るがない意志。

私は敵の動きを観察する。
足の動き、呼吸、視線、剣の軌道。
そのすべてを見極める。

強い敵を恐れない。
敵が多くても退かない。
巨大な敵が目の前に現れても、
私は剣を下ろさない。

なぜなら、
私の背後には守るべき存在がいるからだ。

主君の命令は絶対だ。
守れと言われれば守る。
進めと言われれば進む。
戦えと言われれば、最後まで戦う。

私は勝利だけを求めているのではない。
与えられた使命を果たす。

道が閉ざされれば、
自ら道を切り開く。

敵が現れれば剣を抜く。
攻撃されれば受け止める。
隙があれば、瞬時に反撃する。

私の剣は怒りのためではない。
守るためにある。

私の鎧は恐怖を隠すためではない。
決意を示すためにある。

私はイグリス。
影の軍勢の騎士。
静かなる剣士。

どれほど暗い場所でも、
私は前へ進む。

どれほど長い戦いでも、
最後まで使命を守る。

主君よ。
あなたの命令を待っている。

戦場がどこであろうと、
私は準備ができている。

静かに剣を抜く。

そして、前へ進む。

私はイグリス。

あなたの命令がある限り、
私は最後まで戦い続ける。
"""


# ================================
# JAPANESE VOICE
# ================================

def japanese_speak(text):

    filename = f"igris_{int(time.time() * 1000)}.mp3"

    print("\n================================")
    print("           IGRIS")
    print("================================")
    print(text)

    try:

        tts = gTTS(
            text=text,
            lang="ja",
            slow=False
        )

        tts.save(filename)

        # Windows default player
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


# ================================
# FULLSCREEN IGRIS
# ================================

def show_igris():

    root = tk.Tk()

    root.title("IGRIS")

    root.attributes("-fullscreen", True)
    root.configure(bg="black")
    root.attributes("-topmost", True)

    # ESC se close
    root.bind(
        "<Escape>",
        lambda event: root.destroy()
    )

    try:

        image = Image.open(IGRIS_IMAGE)

        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()

        # Image ko screen ke andar fit karo
        image.thumbnail(
            (screen_width, screen_height),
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

        # Image pehle show hogi
        time.sleep(1)

        # Phir IGRIS bolega
        japanese_speak(INTRO)

    except FileNotFoundError:

        print("ERROR:")
        print("IGRIS.png nahi mili.")
        print()
        print("Expected location:")
        print(IGRIS_IMAGE)

    finally:

        root.destroy()


# ================================
# DIRECT START
# ================================

if __name__ == "__main__":
    show_igris()
