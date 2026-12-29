#!/usr/bin/env python3
"""Build a reel: 1080x1920 H.264/AAC MP4 plus a cover JPEG.

    python3 reels/build.py r01 [out_dir]      one reel
    python3 reels/build.py --all [out_dir]
    python3 reels/build.py --next             print the next unposted id

Words come from reels/scripts.json. *asterisks* mark the accent words.
Background: the draft's cover illustration, drifting slowly. If the script's
"photo" names a file in reels/photos/, that photo is used instead, full
screen and darkened. Music is generated here, so nothing is licensed.
Key text stays between y=250 and y=1480, clear of Instagram's own buttons.
"""
import base64, datetime, zoneinfo, html, json, pathlib, re, subprocess, sys, tempfile, wave
import numpy as np
ROOT=pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/"covers"))
import cover as C, make_covers as M
from playwright.sync_api import sync_playwright
FPS=30
def load(): return json.loads((ROOT/"reels/scripts.json").read_text())
def secs(t,first,kind):
    w=len(t.replace("*","").split())
    return round(max(2.4 if first else 2.0, w/2.9+(1.0 if first else .7))+(1.4 if kind in("short",) or False else 0),1)
def rich(t,acc): return re.sub(r"\*(.+?)\*",rf'<b style="color:{acc}">\1</b>',html.escape(t,quote=False))
def music(path,dur,seed):
    sr=44100;n=int(sr*dur);t=np.arange(n)/sr;out=np.zeros(n)
    prog=[[(0,4,7,11),(-3,0,4,7),(-7,-3,0,4),(-5,-1,2,7)],[(0,3,7,10),(-4,0,3,7),(5,8,12,15),(-2,2,5,9)],[(0,4,7,14),(5,9,12,16),(-3,0,4,7),(7,11,14,17)]][seed%3]
    root=[196.0,220.0,174.6][seed%3];bar=2.4;k=0
    while k*bar<dur:
        ch=prog[k%4];s=int(k*bar*sr);m=min(n-s,int(bar*1.35*sr));tt=np.arange(m)/sr
        env=np.minimum(tt/.5,1)*np.exp(-tt/2.6)
        for c in ch: f=root*2**(c/12);out[s:s+m]+=env*(np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt))*.10
        for i in range(8):
            a=s+int(i*bar/8*sr);q=min(n-a,int(.5*sr))
            if q>0: x=np.arange(q)/sr;f=root*2*2**(ch[(i*3+seed)%4]/12);out[a:a+q]+=np.exp(-x*9)*np.sin(2*np.pi*f*x)*.075
            if i%4==0 and q>0: x=np.arange(q)/sr;out[a:a+q]+=np.exp(-x*14)*np.sin(2*np.pi*(52+60*np.exp(-x*30))*x)*.28
        k+=1
    f=int(.6*sr);out[-f:]*=np.linspace(1,0,f);out*=.55/max(1e-6,abs(out).max())
    with wave.open(str(path),"wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype("<i2").tobytes())
def build(s,out,pg):
    out=pathlib.Path(out);out.mkdir(parents=True,exist_ok=True)
    a,far,near,warm,acc,el,_=M.COVERS[s["art"]];pal=C.expand(far,near,warm,acc);ink=C.band_ink(pal)
    while C.lum(acc)<150: acc=C.shade(acc,1.12)
    kick={"13":"Explained like you're 13","pain":"","short":""}[s["kind"]] or ("For mortgage brokers" if s["audience"]=="Broker" else "NZ rental property tax")
    def head(acc): return f'''<div style="position:absolute;left:72px;right:72px;top:{(620 if s.get("photo") else C.ART_H+120)-72}px;display:flex;justify-content:space-between;font:500 30px 'IBM Plex Mono';color:{acc}"><span>{html.escape(kick,quote=False)}</span><span style="font:700 30px 'Bricolage Grotesque';color:#F4F7F3">The Property Accountant</span></div>'''
    tmp=pathlib.Path(tempfile.mkdtemp());B=s["beats"];D=[secs(t,i==0,s["kind"]) for i,t in enumerate(B)]
    D[-1]+=1.0
    photo=s.get("photo") and ROOT/"reels/photos"/s["photo"]
    if photo: bg=f'<img src="data:image/jpeg;base64,{base64.b64encode(photo.read_bytes()).decode()}" style="width:1080px;height:1920px;object-fit:cover;filter:brightness(.42) saturate(.85)">'
    else:
        art=C.ARCHETYPES[a](pal,C.Rnd(C.seed_of(s["slug"])),el)
        bg=f'<div style="width:1080px;height:1920px;background:{ink}"><svg width="1080" height="{C.ART_H}" viewBox="0 0 {C.W} {C.ART_H}" preserveAspectRatio="xMidYMin slice" style="display:block">{art}</svg></div>'
    pg.set_viewport_size(dict(width=1080,height=1920));pg.set_content(f'<body style="margin:0">{bg}</body>' if photo else f'<body style="margin:0">{bg}{head(acc)}</body>');pg.wait_for_timeout(150)
    pg.screenshot(path=str(tmp/"bg.png"))
    ty=620 if photo else C.ART_H+120;top=f"{ty}px"
    def layer(t,i,k=1.0,cover=False):
        n=len(t.replace("*",""));z=128 if n<34 else 110 if n<62 else 94 if n<92 else 80
        dots="".join(f'<i style="width:34px;height:8px;border-radius:4px;background:{acc if j<=i else "#ffffff40"}"></i>' for j in range(len(B)))
        return f'''<body style="margin:0;width:1080px;height:1920px;background:transparent;color:#F4F7F3;font-family:'Bricolage Grotesque';overflow:hidden">
<div id="t" style="position:absolute;left:72px;top:{top};width:900px">
<div style="font-weight:700;font-size:{z*k:.0f}px;line-height:1.04;letter-spacing:-.03em;text-wrap:balance">{rich(t,acc)}</div></div>
<div style="position:absolute;left:72px;top:1476px;display:{"none" if cover else "flex"};gap:10px">{dots}</div>{head(acc) if photo else ""}</body>'''
    for i,t in enumerate(B):
        for k in (1,.93,.86,.8,.74,.68):          # shrink to fit, never clip
            pg.set_content(layer(t,i,k));pg.wait_for_timeout(100)
            b=pg.evaluate("(()=>{const e=document.getElementById('t'),r=e.getBoundingClientRect();return [r.bottom,e.scrollWidth]})()")
            if b[0]<=1455 and b[1]<=900: break
        else: raise SystemExit(f"{s['id']} beat {i+1} is too long for the screen")
        pg.screenshot(path=str(tmp/f"t{i}.png"),omit_background=True)
    dur=sum(D);music(tmp/"m.wav",dur,int(s["id"][1:]))
    cmd=["ffmpeg","-y","-loglevel","error","-loop","1","-framerate",str(FPS),"-t",f"{dur:.2f}","-i",str(tmp/"bg.png")]
    for i in range(len(B)): cmd+=["-loop","1","-framerate",str(FPS),"-t",f"{D[i]:.2f}","-i",str(tmp/f"t{i}.png")]
    cmd+=["-i",str(tmp/"m.wav")]
    if photo: f=[f"[0:v]scale=2160:3840,zoompan=z='1+0.10*on/{dur*FPS:.0f}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps={FPS}[v0]"]
    else: f=[f"[0:v]split[a][b];[a]crop=1080:{C.ART_H}:0:0,scale=3240:-2,zoompan=z='1+0.12*on/{dur*FPS:.0f}':x='iw/2-iw/zoom/2':y='ih-ih/zoom':d=1:s=1080x{C.ART_H}:fps={FPS}[z];[b][z]overlay=0:0[v0]"]
    at=0
    for i in range(len(B)):
        fin="" if i==0 else "fade=t=in:st=0:d=0.22:alpha=1,"
        fo="" if i==len(B)-1 else f"fade=t=out:st={D[i]-.16:.2f}:d=0.16:alpha=1,"
        f.append(f"[{i+1}:v]format=rgba,{fin}{fo}setpts=PTS+{at:.2f}/TB[l{i}]")
        f.append(f"[v{i}][l{i}]overlay=0:{0 if i==0 else f'''24*max(0\\,1-(t-{at:.2f})/0.22)'''}:eof_action=pass[v{i+1}]");at+=D[i]
    mp4=out/f"{s['id']}-{s['slug']}.mp4"
    cmd+=["-filter_complex",";".join(f),"-map",f"[v{len(B)}]","-map",f"{len(B)+1}:a","-c:v","libx264","-profile:v","high","-pix_fmt","yuv420p","-crf","21","-preset","medium","-r",str(FPS),"-c:a","aac","-b:a","128k","-ar","44100","-movflags","+faststart","-t",f"{dur:.2f}",str(mp4)]
    subprocess.run(cmd,check=True)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss","0.8","-i",str(mp4),"-frames:v","1","-q:v","3",str(mp4.with_suffix(".jpg"))],check=True)
    print(s["id"],f"{dur:.1f}s",f"{mp4.stat().st_size/1e6:.1f}MB",mp4.name,flush=True)
def main():
    a=sys.argv[1:];S=load()
    if a and a[0]=="--next":
        d=datetime.datetime.now(zoneinfo.ZoneInfo("Pacific/Auckland")).date().isoformat()
        n=next((s for s in S if not s["posted_at"] and s.get("from","0")<=d<=s.get("until","9")),None);print(n["id"] if n else "none");return
    out=a[1] if len(a)>1 else ROOT/"reels/out"
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--font-render-hinting=none"]);pg=b.new_page()
        for s in S:
            if a[0]=="--all" or a[0]==s["id"]: build(s,out,pg)
        b.close()
if __name__=="__main__": main()
