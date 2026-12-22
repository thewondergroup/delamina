import subprocess, os, sys
A="/mnt/user-data/uploads/Assets"; OUT="/home/claude/delamina/video"
SRC={"v1":f"{A}/Marylebone/marylebone vibe 1.mov","v2":f"{A}/Marylebone/marylebone vibe 2.mov","ev":f"{A}/EAST/east vibe.mp4",
     "eb":f"{A}/EAST/Dela_3_3_Brunch_no DJ_V1.mp4","t9":f"{A}/Townhouse/V9 townhouse -_1.mp4","t7":f"{A}/Townhouse/V7 short tour  -_1.mp4","eg":f"{A}/EAST/Good montage.mp4"}
def build(name, segs, mode, crf, pad=0.04):
    """segs: (src, start, end[, yfrac]); mode 'p' = 540x960 portrait, 'l' = 1280x720 band crop"""
    used=[]; fc=[]; 
    for s in segs:
        if s[0] not in used: used.append(s[0])
    for i,s in enumerate(segs):
        k=used.index(s[0]); a=s[1]+pad; b=s[2]-pad
        if mode=="p": f=f"scale=540:960:flags=lanczos"
        else:
            y=s[3] if len(s)>3 else 0.34
            f=f"crop=1080:608:0:{int(1920*y)},scale=1280:720:flags=lanczos"
        fc.append(f"[{k}:v]trim=start={a:.3f}:end={b:.3f},setpts=PTS-STARTPTS,fps=25,{f},setsar=1[s{i}]")
    fc.append("".join(f"[s{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=1:a=0,format=yuv420p[o]")
    cmd=["ffmpeg","-v","error","-y"]
    for u in used: cmd+=["-i",SRC[u]]
    out=f"{OUT}/{name}.mp4"
    cmd+=["-filter_complex",";".join(fc),"-map","[o]","-an","-c:v","libx264","-preset","slow","-crf",str(crf),"-profile:v","high","-movflags","+faststart",out]
    subprocess.run(cmd,check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",out,"-frames:v","1","-q:v","4",f"{OUT}/{name}.jpg"],check=True)
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out],capture_output=True,text=True).stdout)
    print(f"{name:26s} {d:5.2f}s {os.path.getsize(out)//1024:5d} KB")
HERO=[("v1",12.92,13.96,0.30),("v1",8.40,10.48,0.40),("v1",11.16,12.92,0.30),("v1",2.88,4.52,0.36),("v1",20.32,21.64,0.12),("v1",21.64,23.12,0.16),("v1",5.24,6.28,0.30),("v1",23.12,25.08,0.20)]
REELS={
 "mary-cocktail":[("v1",15.0,19.56)],
 "mary-table":[("v2",4.36,5.6),("v2",15.12,16.04),("v2",18.48,19.08),("v1",13.96,15.0),("v2",9.0,9.6)],
 "mary-room":[("v2",11.44,12.08),("v2",10.24,10.84),("v2",3.72,4.36),("v2",16.68,17.28),("v2",12.08,12.68),("v2",20.88,22.08)],
 "mary-bar":[("v2",16.04,16.68),("v1",7.0,8.4),("v2",17.28,17.96),("v2",5.92,6.52),("v2",7.12,7.76),("v2",6.52,7.12)],
 "east-evening":[("eg",1.84,3.12),("eg",7.0,8.44),("eg",9.92,11.72)],
 "east-kitchen":[("eg",0.98,1.8),("eg",8.42,9.25),("eg",0.0,0.62),("eg",5.76,6.25),("eg",4.0,4.6)],
 "east-brunch":[("eb",3.16,4.52),("eb",6.8,8.2),("eb",12.68,14.56)],
 "east-eggs":[("eb",0.0,0.8),("eb",15.16,18.04),("eb",4.52,5.8)],
 "town-grill":[("t9",8.92,10.28),("t9",1.48,1.92),("t9",7.04,7.72),("t9",2.28,3.32)],
 "town-table":[("t9",10.28,12.92),("t9",5.24,5.76),("t9",5.76,6.52),("t9",1.08,1.48)],
 "town-room":[("t9",0.0,1.08),("t9",3.32,4.72),("t9",7.72,8.56),("t7",54.2,56.2)],
 "town-snug":[("t7",13.2,15.9),("t7",17.1,19.0)],
}
which=sys.argv[1:] 
if not which or "hero" in which:
    build("hero-marylebone",HERO,"l",27); build("hero-marylebone-mobile",HERO,"p",28)
for n,s in REELS.items():
    if not which or n in which: build("reel-"+n,s,"p",27)
