import math, os, sys
from lib import *
D="2026-11-15"; OUT=f"/home/user/trener-AI/{D}-logo-fuse-system/etap-1-koncepcje"; TMP=f"{W}/tmp"
os.makedirs(OUT,exist_ok=True); os.makedirs(TMP,exist_ok=True)
f=lambda v:f"{v:.2f}".rstrip('0').rstrip('.')

# ---------- SYGNETY (pole 100x100, p = wypełnienie) ----------
def m1(p,uid=""):  # wiazka F
    s=f'fill="none" stroke="{p}" stroke-width="10"'
    return (f'<path {s} d="M13,94V37A24,24 0 0 1 37,13H93"/>'
            f'<path {s} d="M28,94V37A9,9 0 0 1 37,28H93"/>'
            f'<path {s} d="M43,94V67A9,9 0 0 1 52,58H80"/>')
def m2(p,uid=""):  # szyna FSI
    u=100/9; y0=(100-7*u)/2; R=lambda c,r,w,h:f'<rect x="{f(c*u)}" y="{f(y0+r*u)}" width="{f(w*u)}" height="{f(h*u)}"/>'
    return f'<g fill="{p}">'+R(0,3,7,1)+R(0,0,1,7)+R(0,0,3,1)+R(4,0,3,1)+R(4,0,1,4)+R(6,3,1,4)+R(4,6,3,1)+R(8,0,1,7)+'</g>'
def m3(p,uid=""):  # spoina S
    return (f'<mask id="k{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100"><rect width="100" height="100" fill="#fff"/>'
            f'<path d="M101,24H37L22,39V41L31,50H69L78,59V61L63,76H-1" fill="none" stroke="#000" stroke-width="8" stroke-linejoin="miter"/></mask>'
            f'<path mask="url(#k{uid})" fill="{p}" d="M16,2H84L98,16V84L84,98H16L2,84V16Z"/>')
def m4(p,uid=""):  # rozeta 5-zyl
    n=5; ro=32.5; ri=13.5; h=3.4; sk=3.4; out=f'<circle cx="50" cy="50" r="43.5" fill="none" stroke="{p}" stroke-width="7"/><g fill="{p}" stroke="{p}" stroke-width="2.4" stroke-linejoin="round">'
    for i in range(n):
        a=math.radians(-90+i*360/n-36); b=a+math.radians(360/n)
        def pt(t,r,sg): 
            o=sg*h+sk; tt=math.sqrt(r*r-o*o); return 50+tt*math.cos(t)-o*math.sin(t), 50+tt*math.sin(t)+o*math.cos(t)
        P1=pt(a,ri,1);P2=pt(a,ro,1);P3=pt(b,ro,-1);P4=pt(b,ri,-1)
        out+=f'<path d="M{f(P1[0])},{f(P1[1])}L{f(P2[0])},{f(P2[1])}A{ro},{ro} 0 0 1 {f(P3[0])},{f(P3[1])}L{f(P4[0])},{f(P4[1])}A{ri},{ri} 0 0 0 {f(P1[0])},{f(P1[1])}Z"/>'
    return out+'</g>'
def m5(p,uid=""):  # wezel 3->1
    s=f'fill="none" stroke="{p}" stroke-width="9.5" stroke-linejoin="round"'
    return (f'<path {s} d="M14,17H34L64,50M14,83H34L64,50M14,50H72"/>'
            f'<g fill="{p}"><circle cx="13" cy="17" r="10"/><circle cx="13" cy="50" r="10"/><circle cx="13" cy="83" r="10"/></g>'
            f'<circle cx="84" cy="50" r="11.5" fill="none" stroke="{p}" stroke-width="8"/>')
def m6(p,uid=""):  # skala
    cx,cy=90,90; out=f'<g stroke="{p}" fill="none">'
    for i in range(13):
        a=math.radians(180+i*90/12); maj=i%3==0; r1=56 if maj else 67; r2=86
        out+=f'<line x1="{f(cx+r1*math.cos(a))}" y1="{f(cy+r1*math.sin(a))}" x2="{f(cx+r2*math.cos(a))}" y2="{f(cy+r2*math.sin(a))}" stroke-width="{5.6 if maj else 3.2}"/>'
    a=math.radians(180+52.5)
    out+=f'<line x1="{cx}" y1="{cy}" x2="{f(cx+52*math.cos(a))}" y2="{f(cy+52*math.sin(a))}" stroke-width="6.5"/></g><circle cx="{cx}" cy="{cy}" r="9.5" fill="{p}"/>'
    return out
C=[ dict(n="Wiązka F",m=m1,f=("saira",700,500),tr1=.06,mh=1.0,
         d="Trzy równoległe tory L1–L2–L3 biegną jedną wiązką i rozchodzą się na ramiona litery F."),
    dict(n="Szyna FSI",m=m2,f=("chakra-petch",700,500),tr1=.08,mh=.86,
         d="Monogram FSI na siatce modułowej – F i S spięte wspólną szyną zbiorczą, I jako osobny tor."),
    dict(n="Spoina S",m=m3,f=("barlow",700,500),tr1=.07,mh=.94,
         d="Dwa lite bloki zazębione trasą 45°/90° – szczelina rysuje S, a całość to dosłowne „to fuse”."),
    dict(n="Rozeta",m=m4,f=("montserrat",700,500),tr1=.06,mh=1.0,
         d="Przekrój kabla 5-żyłowego ze skręconymi żyłami sektorowymi sprowadzony do geometrycznej rozety."),
    dict(n="Węzeł 3→1",m=m5,f=("sora",700,400),tr1=.04,mh=.9,
         d="Trzy węzły schematu jednokreskowego zrastają się w jeden tor – z elementów powstaje system."),
    dict(n="Skala",m=m6,f=("archivo",800,500),tr1=.05,mh=.92,
         d="Ćwiartka skali miernika z precyzyjną podziałką i wskazówką – pomiar jako znak jakości.")]
FONTS={}; TR2=.95
def F(fam,wt):
    if (fam,wt) not in FONTS: FONTS[(fam,wt)]=Font(fam,wt)
    return FONTS[(fam,wt)]

GOLD=[(0,"#8A6A1F"),(.22,"#D4AF37"),(.45,"#F6E27A"),(.55,"#FBF0A8"),(.72,"#D4AF37"),(1,"#B8860B")]
BLUV=[(0,"#7FE3FF"),(.16,"#38BDF8"),(.42,"#2F7BF2"),(.5,"#5AA2FF"),(.62,"#4B5FEA"),(.82,"#7C4DF0"),(1,"#B26BFF")]
PAL=os.environ.get("PAL","gold"); LAY=os.environ.get("LAY",""); SUF=("" if PAL=="gold" else "-blekit-fiolet")+("-uklad-fuse" if LAY else "")
ACC,ACC2,PXC=("#D4AF37","#F1E3A6","#E3C25A") if PAL=="gold" else ("#5AA2FF","#CFE0FF","#5B8CF5")
SILV=[(0,"#6E7378"),(.22,"#B9BEC4"),(.45,"#F2F4F6"),(.55,"#FFFFFF"),(.72,"#B4B9BF"),(1,"#7C8187")]
def grads(uid,stops=None):
    stops=stops or (GOLD if PAL=="gold" else BLUV)
    st="".join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)
    return (f'<linearGradient id="gm{uid}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="100" y2="100">{st}</linearGradient>'
            f'<linearGradient id="gt{uid}" x1="0" y1="0" x2="1" y2="{1 if PAL=="gold" else .25}">{st}</linearGradient>')

def lockup(c,layout,pm,pt,uid=""):
    """zwraca (svg, w, h). pm = paint sygnetu, pt = paint tekstu"""
    f1=F(c["f"][0],c["f"][1]); f2=F(c["f"][0],c["f"][2]); adj=c.get("adj")
    if layout=="mark": return f'<g>{c["m"](pm,uid)}</g>',100,100
    cap=100.0
    if LAY=="fuse":
        d1,w1=f1.path("FUSE",cap,0,0,c["tr1"]+.04); T2="SYSTEM INSTALLATION"; tr2=.34
        cap2=w1/(f2.width(T2,1.0)+tr2*(len(T2)-1)); d2,w2=f2.path(T2,cap2,0,0,tr2); g2=cap*.24
        if layout=="v":
            M=w1*.82*c["mh"]; gap=cap*.5; y1=M+gap+cap; y2=y1+g2+cap2
            return (f'<g transform="translate({f((w1-M)/2)},0) scale({f(M/100)})">{c["m"](pm,uid)}</g>'
                    f'<path fill="{pt}" transform="translate(0,{f(y1)})" d="{d1}"/><path fill="{pt}" transform="translate({f((w1-w2)/2)},{f(y2)})" d="{d2}"/>'),w1,y2
        th=cap+g2+cap2; M=th*1.12*c["mh"]; gap=cap*.42; H=max(M,th); y1=(H-th)/2+cap; y2=y1+g2+cap2
        return (f'<g transform="translate(0,{f((H-M)/2)}) scale({f(M/100)})">{c["m"](pm,uid)}</g>'
                f'<path fill="{pt}" transform="translate({f(M+gap)},{f(y1)})" d="{d1}"/><path fill="{pt}" transform="translate({f(M+gap+(w1-w2)/2)},{f(y2)})" d="{d2}"/>'),M+gap+w1,H
    d1,w1=f1.path("FUSE SYSTEM",cap,0,0,c["tr1"],adj)
    cap2=cap*.30
    if layout=="v":
        M=w1*.36*c["mh"]; gap=cap*.62; tot=M+gap+cap+cap*.5+cap2
        d2,w2=f2.path("INSTALLATION",cap2,0,0,TR2); rl=(w1-w2)/2-cap2*1.5; ry=cap2*.5; rw=cap*.035
        y1=M+gap+cap; y2=y1+cap*.5+cap2
        s=(f'<g transform="translate({f((w1-M)/2)},0) scale({f(M/100)})">{c["m"](pm,uid)}</g>'
           f'<path fill="{pt}" transform="translate(0,{f(y1)})" d="{d1}"/>'
           f'<path fill="{pt}" transform="translate({f((w1-w2)/2)},{f(y2)})" d="{d2}"/>'
           f'<path fill="{pt}" transform="translate(0,{f(y2-ry-rw/2)})" d="M0,0H{f(rl)}V{f(rw)}H0ZM{f(w1-rl)},0H{f(w1)}V{f(rw)}H{f(w1-rl)}Z"/>')
        return s,w1,tot
    if layout=="h":
        th=cap+cap*.42+cap2; M=th*1.42*c["mh"]; gap=cap*.6
        d2,w2=f2.path("INSTALLATION",cap2,0,0,TR2); rl=w1-w2-cap2*1.5; rw=cap*.035
        H=max(M,th); y1=(H-th)/2+cap; y2=y1+cap*.42+cap2
        s=(f'<g transform="translate(0,{f((H-M)/2)}) scale({f(M/100)})">{c["m"](pm,uid)}</g>'
           f'<path fill="{pt}" transform="translate({f(M+gap)},{f(y1)})" d="{d1}"/>'
           f'<path fill="{pt}" transform="translate({f(M+gap)},{f(y2)})" d="{d2}"/>'
           f'<path fill="{pt}" transform="translate({f(M+gap+w1-rl)},{f(y2-cap2*.5-rw/2)})" d="M0,0H{f(rl)}V{f(rw)}H0Z"/>')
        return s,M+gap+w1,H
def place(s,w,h,bx,by,bw,bh):
    k=min(bw/w,bh/h); return f'<g transform="translate({f(bx+(bw-w*k)/2)},{f(by+(bh-h*k)/2)}) scale({f(k)})">{s}</g>'

# ---------- TLA PREMIUM ----------
def bg(kind,uid,w,h,seed=3):
    o=_bg(kind,uid,w,h,seed)
    if PAL!="gold":
        for a,b in (("#1b1b1e","#141a2c"),("#060607","#04050b"),("#17191c","#111522"),("#2b2e33","#232a42"),("#1c1e21","#151a2a"),("#0c0d0f","#070912"),("#0b0b0d","#080a14"),("#1d1c1f","#1a1d36"),("#070708","#05060d"),("0 0 0 0 .92  0 0 0 0 .88  0 0 0 0 .78","0 0 0 0 .7  0 0 0 0 .8  0 0 0 0 1")): o=o.replace(a,b)
    return o
def _bg(kind,uid,w,h,seed=3):
    r=f'x="0" y="0" width="{w}" height="{h}"'
    fr=f'filterUnits="userSpaceOnUse" {r} color-interpolation-filters="sRGB"'
    vig=(f'<radialGradient id="v{uid}" cx=".5" cy=".42" r=".8"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".78"/></radialGradient>')
    if kind=="marble":
        return (f'<defs>{vig}<radialGradient id="b{uid}" cx=".5" cy=".4" r=".9"><stop offset="0" stop-color="#1b1b1e"/><stop offset="1" stop-color="#060607"/></radialGradient>'
          f'<filter id="f{uid}" {fr}><feTurbulence type="turbulence" baseFrequency="0.0016 0.0034" numOctaves="6" seed="{seed}"/>'
          f'<feColorMatrix type="matrix" values="0 0 0 0 .92  0 0 0 0 .88  0 0 0 0 .78  -11 0 0 0 1.02"/><feGaussianBlur stdDeviation="0.7"/></filter>'
          f'<filter id="c{uid}" {fr}><feTurbulence type="fractalNoise" baseFrequency="0.003 0.005" numOctaves="4" seed="{seed+9}"/>'
          f'<feColorMatrix type="matrix" values="0 0 0 0 .75  0 0 0 0 .75  0 0 0 0 .8  1.6 0 0 0 -.62"/></filter></defs>'
          f'<rect {r} fill="url(#b{uid})"/><rect {r} filter="url(#c{uid})" opacity=".22"/><rect {r} filter="url(#f{uid})" opacity=".8"/><rect {r} fill="url(#v{uid})"/>')
    if kind=="steel":
        return (f'<defs>{vig}<linearGradient id="b{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#17191c"/><stop offset=".45" stop-color="#2b2e33"/><stop offset=".6" stop-color="#1c1e21"/><stop offset="1" stop-color="#0c0d0f"/></linearGradient>'
          f'<filter id="f{uid}" {fr}><feTurbulence type="fractalNoise" baseFrequency="0.0015 0.55" numOctaves="3" seed="{seed}"/>'
          f'<feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  2.2 0 0 0 -.8"/></filter></defs>'
          f'<rect {r} fill="url(#b{uid})"/><rect {r} filter="url(#f{uid})" opacity=".16"/><rect {r} fill="url(#v{uid})"/>')
    if kind=="satin":
        return (f'<defs>{vig}<linearGradient id="b{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b0b0d"/><stop offset=".5" stop-color="#1d1c1f"/><stop offset="1" stop-color="#070708"/></linearGradient>'
          f'<filter id="f{uid}" {fr}><feTurbulence type="fractalNoise" baseFrequency="0.0011 0.0032" numOctaves="2" seed="{seed}"/>'
          f'<feColorMatrix type="matrix" values="0 0 0 0 .95  0 0 0 0 .93  0 0 0 0 1  3.4 0 0 0 -1.35"/><feGaussianBlur stdDeviation="6"/></filter>'
          f'<filter id="n{uid}" {fr}><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  1.2 0 0 0 -.5"/></filter></defs>'
          f'<rect {r} fill="url(#b{uid})"/><rect {r} filter="url(#f{uid})" opacity=".3"/><rect {r} filter="url(#n{uid})" opacity=".05"/><rect {r} fill="url(#v{uid})"/>')
BG=["marble","steel","satin","satin","marble","steel"]
SVGH=lambda w,h,body:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'

def wrap(t,n):
    L=[""]; 
    for wd in t.split():
        if len(L[-1])+len(wd)+1>n: L.append("")
        L[-1]=(L[-1]+" "+wd).strip()
    return L
TW,TH=1300,1210
def tile(i,c):
    uid=f"t{i}"
    # sygnet do 32/16
    for px in (32,16):
        open(f"{TMP}/s{i}.svg","w").write(SVGH(100,100,f'<rect width="100" height="100" fill="#0d0d0e"/><g transform="translate(6,6) scale(.88)">{c["m"](PXC,"px")}</g>'))
        render(f"{TMP}/s{i}.svg",f"{TMP}/s{i}-{px}.png",px)
    body=f'<defs>{grads(uid)}<filter id="sh{uid}" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="5" stdDeviation="7" flood-color="#000" flood-opacity=".7"/></filter></defs>'
    body+=bg(BG[i],uid,TW,800,seed=3+i*4)
    s,w,h=lockup(c,"v",f"url(#gm{uid})",f"url(#gt{uid})",uid)
    body+=f'<g filter="url(#sh{uid})">'+(place(s,w,h,250,95,800,610) if not LAY else place(s,w,h,400,90,500,620))+'</g>'
    body+=f'<text x="44" y="70" font-family="Inter" font-weight="600" font-size="30" fill="{ACC}" letter-spacing="4">0{i+1}</text>'
    # pasek mono
    body+=f'<rect x="0" y="800" width="520" height="230" fill="#000"/><rect x="520" y="800" width="520" height="230" fill="#fff"/><rect x="1040" y="800" width="260" height="230" fill="#0d0d0e"/>'
    s,w,h=lockup(c,"h","#fff","#fff",uid+"w"); body+=place(s,w,h,50,845,420,140)
    s,w,h=lockup(c,"h","#000","#000",uid+"k"); body+=place(s,w,h,570,845,420,140)
    body+=(f'<image x="1068" y="852" width="128" height="128" style="image-rendering:pixelated" image-rendering="optimizeSpeed" href="data:image/png;base64,{b64(f"{TMP}/s{i}-32.png")}"/>'
           f'<image x="1212" y="916" width="64" height="64" style="image-rendering:pixelated" image-rendering="optimizeSpeed" href="data:image/png;base64,{b64(f"{TMP}/s{i}-16.png")}"/>'
           f'<g font-family="Inter" font-size="17" fill="#8d8d92"><text x="1068" y="1008">32 px ×4</text><text x="1212" y="1008">16 px ×4</text></g>')
    body+=f'<rect x="0" y="1030" width="{TW}" height="180" fill="#121214"/>'
    body+=f'<text x="44" y="1090" font-family="Inter" font-weight="700" font-size="34" fill="{ACC2}">{i+1}. {c["n"]}</text>'
    for j,l in enumerate(wrap(c["d"],78)):
        body+=f'<text x="44" y="{1134+j*34}" font-family="Inter" font-size="25" fill="#c9c9ce">{l}</text>'
    return body
only=[int(a) for a in sys.argv[1:]] or range(6)
tiles={}
for i,c in enumerate(C):
    t=tile(i,c); tiles[i]=t
    if i in only:
        p=f"{OUT}/{D}-koncepcja-{i+1}{SUF}"
        open(p+".svg","w").write(SVGH(TW,TH,t)); render(p+".svg",p+".png",1300)
# plansza
PW,PH=3*TW+4*40, 2*TH+3*40+170
b=f'<rect width="{PW}" height="{PH}" fill="#08080a"/><text x="40" y="92" font-family="Inter" font-weight="700" font-size="56" fill="{ACC2}" letter-spacing="2">FUSE SYSTEM INSTALLATION — etap 1: sześć koncepcji znaku{" · błękit → niebieski → fiolet" if PAL!="gold" else ""}{" · układ „FUSE” + podpis" if LAY else ""}</text><text x="40" y="142" font-family="Inter" font-size="28" fill="#9a9aa0">u góry: {"złoto" if PAL=="gold" else "gradient"} na tle premium (układ pionowy) · pasek: mono biały / mono czarny (układ poziomy) · sygnet 32 px i 16 px w powiększeniu</text>'
for i in range(6):
    x=40+(i%3)*(TW+40); y=170+(i//3)*(TH+40)
    b+=f'<svg x="{x}" y="{y}" width="{TW}" height="{TH}" viewBox="0 0 {TW} {TH}">{tiles[i]}</svg>'
if not sys.argv[1:] or "board" in os.environ.get("B",""):
    open(f"{OUT}/{D}-plansza-zbiorcza{SUF}.svg","w").write(SVGH(PW,PH,b)); render(f"{OUT}/{D}-plansza-zbiorcza{SUF}.svg",f"{OUT}/{D}-plansza-zbiorcza{SUF}.png",PW)

# arkusz kerningu
b='<rect width="1600" height="1500" fill="#000"/>'
for i,c in enumerate(C):
    t,w,h=lockup(c,"h","#fff","#fff",f"q{i}"); b+=place(t,w,h,40,20+i*245,1520,215)
open(f"{TMP}/kern.svg","w").write(SVGH(1600,1500,b)); render(f"{TMP}/kern.svg",f"{TMP}/kern.png",1600)
# HTML
cards="".join(f'''<figure><a href="{D}-koncepcja-{i+1}{SUF}.svg"><img src="{D}-koncepcja-{i+1}{SUF}.png" alt="Koncepcja {i+1}: {c["n"]}"></a>
<figcaption><b>{i+1}. {c["n"]}</b> {c["d"]} <span>Font: {c["f"][0].replace("-"," ").title()} (SIL OFL), tekst zamieniony na krzywe.</span></figcaption></figure>''' for i,c in enumerate(C))
open(f"{OUT}/{D}-plansza-zbiorcza{SUF}.html","w").write(f'''<!doctype html><html lang="pl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>FUSE SYSTEM INSTALLATION – etap 1: koncepcje znaku</title>
<style>body{{margin:0;background:#08080a;color:#c9c9ce;font:16px/1.5 Inter,system-ui,sans-serif;padding:32px 20px}}
h1{{color:{ACC2};font-size:26px;letter-spacing:.04em;margin:0 0 6px}}p{{margin:0 0 28px;color:#9a9aa0;max-width:900px}}
main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:24px;max-width:1800px;margin:auto}}header{{max-width:1800px;margin:auto}}
figure{{margin:0;background:#121214;border:1px solid #232326}}img{{display:block;width:100%;height:auto}}
figcaption{{padding:14px 18px 18px}}figcaption b{{display:block;color:{ACC2};font-size:18px}}figcaption span{{display:block;color:#77777d;font-size:13px;margin-top:6px}}</style>
<header><h1>FUSE SYSTEM INSTALLATION — etap 1: sześć koncepcji znaku</h1>
<p>Każda karta: {"złoto" if PAL=="gold" else "gradient błękit–niebieski–fiolet"} na tle premium (układ pionowy), pasek mono biały / mono czarny (układ poziomy) oraz sygnet w 32 px i 16 px w powiększeniu ×4. Kliknięcie otwiera wersję wektorową SVG.</p></header>
<main>{cards}</main></html>''')
