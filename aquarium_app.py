import tkinter as tk
from PIL import Image, ImageDraw
import os
from datetime import datetime

# 저장 폴더
SAVE_DIR = "fish_images"
os.makedirs(SAVE_DIR, exist_ok=True)

# 창 생성
root = tk.Tk()
root.title("스케치 아쿠아리움")

WIDTH = 700
HEIGHT = 500

# 캔버스
canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="white"
)
canvas.pack()

# PIL 이미지 (저장용)
image = Image.new("RGB", (WIDTH, HEIGHT), "white")
draw = ImageDraw.Draw(image)

# 이전 좌표
last_x = None
last_y = None

def start_draw(event):
    global last_x, last_y
    last_x = event.x
    last_y = event.y

def draw_line(event):
    global last_x, last_y

    canvas.create_line(
        last_x,
        last_y,
        event.x,
        event.y,
        width=4,
        fill="black",
        capstyle=tk.ROUND,
        smooth=True
    )

    draw.line(
        (last_x, last_y, event.x, event.y),
        fill="black",
        width=4
    )

    last_x = event.x
    last_y = event.y

# 마우스 이벤트 연결
canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw_line)

# 저장 함수
def save_fish():

    filename = (
        f"fish_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    )

    save_path = os.path.join(
        SAVE_DIR,
        filename
    )

    image.save(save_path)

    print(f"{filename} 저장 완료!")

# 저장 버튼
save_btn = tk.Button(
    root,
    text="물고기 등록",
    command=save_fish
)
save_btn.pack(pady=10)

root.mainloop()