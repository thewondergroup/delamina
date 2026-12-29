import subprocess, os, sys
A="/mnt/user-data/uploads/Assets"; OUT="/home/claude/delamina/video"
SRC={"v1":f"{A}/Marylebone/marylebone vibe 1.mov","v2":f"{A}/Marylebone/marylebone vibe 2.mov","ev":f"{A}/EAST/east vibe.mp4",
     "eb":f"{A}/EAST/Dela_3_3_Brunch_no DJ_V1.mp4","t9":f"{A}/Townhouse/V9 townhouse -_1.mp4","t7":f"{A}/Townhouse/V7 short tour  -_1.mp4","eg":f"{A}/EAST/Good montage.mp4",
     # unsorted films, used shot by shot where the room identifies the restaurant (see README, round 4)
     "ny":f"{A}/new years_1.mp4","maya":"/tmp/sort/mid/maya.mp4","mayb":"/tmp/sort/mid/mayb.mp4",   # two shots of the 4K 16 May film, pre-cut at 1.2s and 19.4s (the full file is too heavy to trim in one pass)
     "vf":f"{A}/v1 montage food.mp4",
     # sent by Amir on 29 Dec (loose in the Assets folder). Charles confirmed: n1, n3, n6 and Vixer-2024-08-18 are Marylebone; n2 is EAST
     "n1":f"{A}/_86A9894.mov","n2":f"{A}/Video 30-06-2024, 20 33 11.mov","n3":f"{A}/Video 30-06-2024, 21 08 38.mov","n4":f"{A}/Vixer-2024-05-21-21-12-51-GMT+1.mov",
     "n6":"/tmp/sort/mid/v6.mp4",   # Vixer-2024-09-03 (4K), scaled to 1080x1920 first
     "n7":f"{A}/Vixer-2024-11-10-19-49-07-GMT.mov"}
def build(name, segs, mode, crf, pad=0.04):
    """segs: (src, start, end[, yfrac]); mode 'p' = 540x960 portrait, 'l' = 1280x720 band crop"""
    used=[]; fc=[]; 
    for s in segs:
        if s[0] not in used: used.append(s[0])
    for i,s in enumerate(segs):
        k=used.index(s[0]); a=s[1]+pad; b=s[2]-pad
        if mode=="p": f="crop='min(iw,ih*9/16)':'min(ih,iw*16/9)',scale=540:960:flags=lanczos"
        else:
            y=s[3] if len(s)>3 else 0.34
            f=f"crop=iw:iw*9/16:0:ih*{y},scale=1280:720:flags=lanczos"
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
HERO_EAST=[("eg",9.92,10.84,0.30),("eg",1.08,1.84,0.34),("eg",4.6,5.2,0.28),("eg",5.2,5.8,0.28),("eg",7.0,7.72,0.34),("eg",7.72,8.44,0.34),("eg",2.44,3.12,0.18),("eg",6.44,7.0,0.30),("eg",8.44,9.2,0.34),("eg",9.2,9.92,0.26),("eg",1.84,2.44,0.34),("eg",3.88,4.6,0.26),("eg",0.0,0.56,0.25),("eg",10.84,11.7,0.26)]
HERO_MARY=[("v1",12.92,13.96,0.30),("v2",4.36,5.6,0.40),("v1",20.32,21.64,0.12),("v2",15.12,16.04,0.38),("v1",11.16,12.92,0.30),("v1",2.88,4.52,0.36),("v1",13.96,15.0,0.40),("v1",8.40,10.48,0.40),("v1",23.12,25.08,0.20)]
HERO_TOWN=[("maya",0.24,1.36,0.22),("t9",0.0,1.08,0.34),("t9",2.28,3.32,0.34),("ny",2.0,3.76,0.18),("t9",8.92,10.28,0.34),("ny",7.76,8.44,0.22),("t9",10.28,12.92,0.34),("ny",9.68,10.2,0.18),("mayb",0.2,1.6,0.36),("ny",12.44,13.32,0.28)]
REELS.update({
 "mary-guests":[("v1",20.32,21.64),("v1",5.24,6.28),("v1",23.12,25.08),("v1",21.64,23.12)],
 "town-evening":[("ny",2.0,3.76),("ny",7.76,8.44),("ny",5.2,6.52),("ny",9.68,10.2),("ny",12.44,13.32)],
 "grill":[("vf",0.0,1.36),("vf",1.96,2.48),("vf",5.52,6.28),("vf",6.28,6.96),("vf",2.48,3.16)],
 "gift":[("ny",0.04,3.76),("ny",5.2,6.52),("ny",10.2,10.76),("ny",11.36,12.44),("t9",10.28,12.92)],
})
which=sys.argv[1:] 
REELS.update({
 "mary-brunch":[("n4",0.03,1.13),("n4",2.67,4.1),("n4",5.37,6.83),("n4",6.83,8.17),("n4",1.13,2.67)],
 "kitchen-grill":[("n6",2.92,4.96),("n6",5.2,7.2),("n6",9.56,11.0),("n6",21.32,23.0)],
 "town-feast":[("n7",0.5,2.5),("n7",15.77,17.6),("n7",19.93,21.6),("n7",22.17,23.9)],
 "cocktail-shake":[("n3",1.2,2.6),("n3",9.07,10.4),("n3",6.7,9.07),("n3",12.0,14.0)],
 "cocktail-garnish":[("n1",0.3,4.5)],
 "east-grill":[("n2",1.3,2.7),("n2",7.7,9.4),("n2",5.8,7.2),("n2",10.5,11.8),("n2",18.3,19.4)],
})
for nm,segs in (("east",HERO_EAST),("marylebone",HERO_MARY),("townhouse",HERO_TOWN)):
    if not which or "hero" in which or "hero-"+nm in which:
        build("hero-"+nm,segs,"l",29 if nm=="east" else 27); build("hero-"+nm+"-mobile",segs,"p",29 if nm=="east" else 28)
for n,s in REELS.items():
    if not which or n in which: build("reel-"+n,s,"p",27)
