from PIL import Image, ImageDraw, ImageFont
import os
import platform
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
import sys


if getattr(sys, 'frozen', False):
    base_dir = sys._MEIPASS
else:
    base_dir = os.path.dirname(os.path.abspath(__file__))
img = Image.open(base_dir+r"/ph_ca.png")
draw = ImageDraw.Draw(img)

def get_font_path():
    os_name = platform.system()
    
    if os_name == "Darwin":  # Mac
        # Macのヒラギノ角ゴシック (W6)
        path = "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc"
        if not os.path.exists(path):
            path = "/Library/Fonts/Arial Unicode.ttf" # 代替案
            
    elif os_name == "Windows":
        # Windowsのメイリオ
        path = os.path.join(os.environ['WINDIR'], 'Fonts', 'meiryob.ttc')
        
    else:
        path = "fallback.ttf" # Linuxなど
        
    return path
# ここでフォントファイルの種類とサイズを指定！
# 例：Windowsのメイリオボールド（環境に合わせてパスを書き換えてください）
font_path = "C:/Windows/Fonts/meiryo.ttc" 
font = ImageFont.truetype(get_font_path(), 35)
title_font = ImageFont.truetype(get_font_path(), 65)

def moji(a,b,c,d,e,f,g,title):
    draw.text((1090, 140), a, fill="white", font=font)
    draw.text((1090, 220), b, fill="black", font=font)
    draw.text((1090, 300), c, fill="black", font=font)
    draw.text((1090, 385), d, fill="black", font=font)
    draw.text((1090, 470), e, fill="black", font=font)
    draw.text((1090, 560), f, fill="black", font=font)
    draw.text((1090, 650), g, fill="white", font=font)
    draw.text((350, 0), title, fill="white", font=title_font)

def on_submit():
    # 入力された内容を取得して変数に格納
    global stream_content,stc2,stc3,stc4,stc5,stc6,stc7,tit
    stream_content = entry.get()
    stc2 = entry2.get()
    stc3 = entry3.get()
    stc4 = entry4.get()
    stc5 = entry5.get()
    stc6 = entry6.get()
    stc7 = entry7.get()
    titl  = entry8.get()
    if not titl :
        messagebox.showwarning("警告", "せめてタイトルくらいは書きなよ！")
        return
        
    print(f"入力された内容: {stream_content}")
    root.destroy() # 入力し終えたらウィンドウを閉じて次に進む
    moji(stream_content,stc2,stc3,stc4,stc5,stc6,stc7,titl)
    img.show()
    

    # 「名前を付けて保存」ダイアログを表示
    save_path = filedialog.asksaveasfilename(
        title="保存先とファイル名を入力してください",
        initialdir=base_dir,                 # 最初に見るフォルダ
        initialfile="p_schedule.png",   # デフォルトのファイル名
        defaultextension=".png",             # 拡張子を忘れた時に自動付与
        filetypes=[("PNG Image", "*.png"), ("All Files", "*.*")]
    )

    if save_path:
        # ユーザーが「保存」を押した場合のみ実行
        img.save(save_path)
        messagebox.showinfo("完了", f"保存完了\n{save_path}")

    else:
        print("保存がキャンセルされました")


# 小さなウィンドウが表示されるのを防ぐための設定
root = tk.Tk()

root.lift()                      
root.focus_force()
root.title("設定選択")
root.geometry("400x400")

# ラベル

tk.Label(root, text="配信内容を入力してください（例：雑談、owなど）:").pack(pady=10)
mon = tk.Label(root,text="月曜日")
mon.place(x=15,y=45)
tue = tk.Label(root,text="火曜日")
tue.place(x=15,y=75)
wed = tk.Label(root,text="水曜日")
wed.place(x=15,y=105)
thu = tk.Label(root,text="木曜日")
thu.place(x=15,y=133)
fri = tk.Label(root,text="金曜日")
fri.place(x=15,y=160)
sut = tk.Label(root,text="土曜日")
sut.place(x=15,y=190)
sund = tk.Label(root,text="日曜日")
sund.place(x=15,y=220)
titl = tk.Label(root,text="タイトル")
titl.place(x=15,y=250)
# 1行入力ボックス
entry = tk.Entry(root, width=40)
entry.pack(pady=5)
entry.focus_set() # 最初から入力できる状態にする

entry2 = tk.Entry(root, width=40)
entry2.pack(pady=5)
entry2.focus_set() 

entry3 = tk.Entry(root, width=40)
entry3.pack(pady=5)
entry3.focus_set() 

entry4 = tk.Entry(root, width=40)
entry4.pack(pady=5)
entry4.focus_set() 

entry5 = tk.Entry(root, width=40)
entry5.pack(pady=5)
entry5.focus_set() 

entry6 = tk.Entry(root, width=40)
entry6.pack(pady=5)
entry6.focus_set() 

entry7 = tk.Entry(root, width=40)
entry7.pack(pady=5)
entry7.focus_set() 

entry8 = tk.Entry(root, width=40)
entry8.pack(pady=5)
entry8.focus_set()
# 決定ボタン
submit_button = tk.Button(root, text="この内容で作成", command=on_submit)
submit_button.pack(pady=20)
submit_button.place(x=100,y=300)


root.mainloop()


