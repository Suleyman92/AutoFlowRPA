import pyautogui
import time

from pyexpat.errors import messages

print("🤖 AutoFlowRPA başlatılıyor...")
time.sleep(2)

print("📝 Not defteri açılıyor...")
time.sleep(2.5)

print("⌨️ Yazı işlemi başladı...")

pyautogui.hotkey("win", "r")
time.sleep(1.2)
pyautogui.typewrite("notepad", interval=0.1)
pyautogui.press("enter")
time.sleep(2)

messages = [
    "RPA (Robotic Process Automation),",
    "allows software robots to handle repetitive tasks instead of humans.",
    "It saves time, reduces human errors, and increases efficiency.",
    "This demo shows a simple example of automation in action."
]

for text in messages:
    pyautogui.typewrite(text, interval=0.1)
    pyautogui.press("enter")
    time.sleep(1)

print("✅ Görev tamamlandı.")