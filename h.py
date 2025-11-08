import time
from pynput import  mouse,keyboard
time.sleep(5)
m_mouse=mouse.Controller()
m_Keyboard=keyboard.Controller()
m_mouse.click(mouse.Button.left)
while(True):
    m_Keyboard.type('啥')
    m_Keyboard.press(keyboard.Key.enter)
    m_Keyboard.release(keyboard.Key.enter)
    time.sleep(0.1)











































