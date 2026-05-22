"""
桌宠程序 - Desktop Pet
基于 tkinter 的桌面宠物，支持9种动画状态切换
背景使用绿色 colorkey (#00FF00) 实现透明
"""
import tkinter as tk
from PIL import Image, ImageTk
import os
import random

import sys
if getattr(sys, 'frozen', False):
    PET_DIR = sys._MEIPASS
    
else:
    PET_DIR = os.path.dirname(os.path.abspath(__file__))
FRAMES_DIR = os.path.join(PET_DIR, "frames")

ACTIONS = {
    "idle_blink":   {"frames": 9, "interval": 120, "name": "待机眨眼"},
    "coding":       {"frames": 9, "interval": 80, "name": "敲代码"},
    "bug_fix":      {"frames": 9, "interval": 110, "name": "修Bug"},
    "error_shrug":  {"frames": 9, "interval": 110, "name": "报错摊手"},
    "loading":      {"frames": 9, "interval": 150, "name": "加载等待"},
    "celebrate":    {"frames": 9, "interval": 80, "name": "完成庆祝"},
    "peek":         {"frames": 9, "interval": 120, "name": "偷看屏幕"},
    "sleep":        {"frames": 9, "interval": 300, "name": "困倦睡觉"},
    "supervise":    {"frames": 9, "interval": 110, "name": "监督工作"},
}

# 绿色 colorkey（帧已预处理：背景白→纯绿）
COLORKEY_COLOR = "#00FF00"

def load_action_frames(action_name):
    """加载帧（已预处理绿色背景），统一尺寸居中"""
    cfg = ACTIONS[action_name]
    frame_dir = os.path.join(FRAMES_DIR, action_name)
    raw_frames = []
    
    for i in range(cfg["frames"]):
        fpath = os.path.join(frame_dir, f"frame_{i:02d}.png")
        img = Image.open(fpath).convert("RGBA")
        raw_frames.append(img)
    
    max_w = max(f.width for f in raw_frames)
    max_h = max(f.height for f in raw_frames)
    
    tk_frames = []
    for img in raw_frames:
        canvas = Image.new("RGBA", (max_w, max_h), (0, 255, 0, 255))
        ox = (max_w - img.width) // 2
        oy = (max_h - img.height) // 2
        canvas.paste(img, (ox, oy), img)
        tk_img = ImageTk.PhotoImage(canvas)
        tk_frames.append(tk_img)
    
    return tk_frames, max_w, max_h


class DesktopPet:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("桌宠")
        self.root.configure(bg=COLORKEY_COLOR)
        self.root.overrideredirect(True)
        self.root.wm_attributes("-topmost", True)
        self.root.wm_attributes("-transparentcolor", COLORKEY_COLOR)
        
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        self.x = screen_w - 400
        self.y = screen_h - 250
        self.root.geometry(f"+{self.x}+{self.y}")
        
        print("Loading frames...")
        self.all_frames = {}
        for name in ACTIONS:
            self.all_frames[name] = load_action_frames(name)
            _, w, h = self.all_frames[name]
            print(f"  {ACTIONS[name]['name']}: {ACTIONS[name]['frames']}f, {w}x{h}")
        print("Ready!")
        
        self.current_action = "idle_blink"
        self.current_frame = 0
        self.loop_count = 0
        self.max_loops = random.randint(3, 7)
        
        self.label = tk.Label(
            self.root, bg=COLORKEY_COLOR,
            borderwidth=0, highlightthickness=0, cursor="hand2",
        )
        self.label.pack()
        self.label.bind("<ButtonPress-1>", self._drag_start)
        self.label.bind("<B1-Motion>", self._drag_move)
        self.label.bind("<ButtonPress-3>", self._right_click)
        
        self._show_frame(0)
        self._tick()
    
    def _drag_start(self, event):
        self._dx = event.x
        self._dy = event.y
    
    def _drag_move(self, event):
        self.x = self.root.winfo_x() + event.x - self._dx
        self.y = self.root.winfo_y() + event.y - self._dy
        self.root.geometry(f"+{self.x}+{self.y}")
    
    def _right_click(self, event):
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label="待机眨眼", command=lambda: self.switch_to("idle_blink"))
        menu.add_separator()
        menu.add_command(label="敲代码", command=lambda: self.switch_to("coding"))
        menu.add_command(label="修Bug", command=lambda: self.switch_to("bug_fix"))
        menu.add_command(label="加载等待", command=lambda: self.switch_to("loading"))
        menu.add_command(label="监督工作", command=lambda: self.switch_to("supervise"))
        menu.add_separator()
        menu.add_command(label="报错摊手", command=lambda: self.switch_to("error_shrug"))
        menu.add_command(label="完成庆祝", command=lambda: self.switch_to("celebrate"))
        menu.add_command(label="偷看屏幕", command=lambda: self.switch_to("peek"))
        menu.add_command(label="困倦睡觉", command=lambda: self.switch_to("sleep"))
        menu.add_separator()
        menu.add_command(label="退出", command=self.root.destroy)
        menu.post(event.x_root, event.y_root)
    
    def switch_to(self, action_name):
        if action_name == self.current_action:
            return
        self.current_action = action_name
        self.current_frame = 0
        self.loop_count = 0
        self.max_loops = random.randint(3, 7)
        self._show_frame(0)
    
    def _random_action(self):
        r = random.random()
        if r < 0.55:
            return "idle_blink"
        elif r < 0.70:
            return random.choice(["peek", "peek", "supervise"])
        elif r < 0.85:
            return random.choice(["coding", "bug_fix", "loading"])
        else:
            return random.choice(["error_shrug", "celebrate", "sleep"])
    
    def _show_frame(self, idx):
        frames, w, h = self.all_frames[self.current_action]
        frame = frames[idx]
        self.label.configure(image=frame)
        self.label.image = frame
        self.root.geometry(f"{w}x{h}+{self.x}+{self.y}")
    
    def _tick(self):
        frames, _, _ = self.all_frames[self.current_action]
        total = len(frames)
        cfg = ACTIONS[self.current_action]
        
        self.current_frame += 1
        if self.current_frame >= total:
            self.current_frame = 0
            self.loop_count += 1
            if self.loop_count >= self.max_loops:
                next_action = self._random_action()
                if next_action != self.current_action:
                    self.current_action = next_action
                self.current_frame = 0
                self.loop_count = 0
                self.max_loops = random.randint(3, 7)
        
        self._show_frame(self.current_frame)
        self.root.after(cfg["interval"], self._tick)
    
    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    pet = DesktopPet()
    pet.run()
