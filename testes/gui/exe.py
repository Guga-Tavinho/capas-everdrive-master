
import subprocess,sys,time,ctypes
from ctypes import wintypes as w
from PIL import ImageGrab
u=ctypes.windll.user32; ctypes.windll.shcore.SetProcessDpiAwareness(1)
p=subprocess.Popen([sys.argv[1],sys.argv[2]]); h=0
for _ in range(100):
    time.sleep(.2); h=u.FindWindowW(None,'EDMS Pause')
    if h: break
time.sleep(3); print('janela',bool(h),'rodando',p.poll() is None)
ImageGrab.grab(window=h).save(sys.argv[3]); u.PostMessageW(h,0x10,0,0); print('fechou, codigo',p.wait(15))
