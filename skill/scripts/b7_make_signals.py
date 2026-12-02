"""Tạo chuông 딩동댕 (3,8 s) và nhạc mở đầu (24 s) bằng tổng hợp âm thanh.
Dùng: python3 b7_make_signals.py [thư_mục_xuất]  (mặc định: thư mục hiện tại)
Xuất MP3 44,1 kHz stereo 128 kbps. Thông số: standard/media-standard.md mục 1.7.
"""
import numpy as np, subprocess, sys, os
SR=44100
def note(f,dur,decay,amp=1.0,harm=((1,1.0),(2,0.35),(3,0.2),(4,0.12),(5,0.08))):
    t=np.arange(int(dur*SR))/SR
    y=sum(a*np.sin(2*np.pi*f*h*t)*np.exp(-t*decay*h**0.5) for h,a in harm)
    a=np.minimum(1,t/0.004)  # attack
    return amp*y*a
def place(buf,y,t0):
    i=int(t0*SR); buf[i:i+len(y)]+=y[:len(buf)-i]
def chime():
    # ding-dong-dang: G4 -> E4 -> C4 (đo từ chuông thật: 392, 329, 262 Hz; mỗi nốt ~0,8 s; nốt cuối ngân)
    buf=np.zeros(int(3.8*SR))
    place(buf,note(392,1.6,3.0),0.0)
    place(buf,note(330,1.6,3.0),0.8)
    place(buf,note(262,3.0,1.6),1.6)
    return buf
def music(total=24.0):
    # 8 ô nhịp 80 bpm (3 s/ô): C - Am - F - G - C - Am - F - C ; rải hợp âm kiểu đàn piano nhẹ
    buf=np.zeros(int((total+1)*SR))
    ch=[("C",[261.63,329.63,392.0,523.25]),("Am",[220.0,261.63,329.63,440.0]),
        ("F",[174.61,220.0,261.63,349.23]),("G",[196.0,246.94,293.66,392.0]),
        ("C",[261.63,329.63,392.0,523.25]),("Am",[220.0,261.63,329.63,440.0]),
        ("F",[174.61,220.0,261.63,349.23]),("C",[261.63,329.63,392.0,523.25])]
    beat=0.75
    for b,(n,fs) in enumerate(ch):
        t0=b*3.0
        place(buf,note(fs[0]/2,3.0,0.8,0.6),t0)             # bass
        for k in range(4):                                   # arpeggio lên
            place(buf,note(fs[k],1.8,2.2,0.45),t0+k*beat)
    buf=buf[:int(total*SR)]
    fade=int(3*SR); buf[-fade:]*=np.linspace(1,0,fade)**1.5   # nhỏ dần 3 s cuối
    return buf
OUT=sys.argv[1] if len(sys.argv)>1 else "."
os.makedirs(OUT,exist_ok=True)
def save(name,y):
    name=os.path.join(OUT,name)
    y=y/np.abs(y).max()*0.7
    pcm=(y*32767).astype('<i2')
    st=np.repeat(pcm[:,None],2,axis=1)
    open(name+".raw","wb").write(st.tobytes())
    subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(SR),"-ac","2","-i",name+".raw","-b:a","128k",name+".mp3"],check=True)
    os.remove(name+".raw")
save("chuong_dingdongdang",chime())
save("nhac_mo_dau_24s",music())
