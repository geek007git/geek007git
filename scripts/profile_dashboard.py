#!/usr/bin/env python3
"""Render a dependency-free dashboard from GitHub's public calendar."""
import argparse
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import json
import math
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

RECORD = re.compile(r"(No|[\d,]+) contributions? on\b")
PUBLIC = "https://github.com/users/{}/contributions"

class Calendar(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.cells, self.values, self.tip, self.text = {}, {}, None, []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "td" and "data-date" in a and "id" in a and "data-level" in a:
            self.cells[a["id"]] = date.fromisoformat(a["data-date"])
        if tag == "tool-tip" and a.get("for", "").startswith("contribution-day-component"):
            self.tip, self.text = a["for"], []

    def handle_data(self, value):
        if self.tip:
            self.text.append(value)

    def handle_endtag(self, tag):
        if tag != "tool-tip" or not self.tip:
            return
        match = RECORD.match(" ".join(self.text).strip())
        if match:
            n = match[1]
            self.values[self.tip] = 0 if n == "No" else int(n.replace(",", ""))
        self.tip = None

    def counts(self):
        return {d:self.values[key] for key,d in self.cells.items() if key in self.values}


def fetch(handle, first, last):
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})", handle):
        raise ValueError("Invalid GitHub account.")
    base = PUBLIC.format(handle)
    query = urlencode({"from": first.isoformat(), "to": last.isoformat()})
    for url in (base + "?" + query, base + "?" + urlencode({"from": last.isoformat(), "to": last.isoformat()}), base):
        req = Request(url, headers={"User-Agent": "README-calendar/1.0", "Accept-Language": "en-US,en;q=0.9"})
        with urlopen(req, timeout=20) as f:
            if f.geturl().split("/")[2] != "github.com":
                raise ValueError("Unexpected calendar host.")
            html = f.read(1_500_001)
        if len(html) > 1_500_000:
            raise ValueError("Unexpected calendar size.")
        yield html.decode("utf-8")


def window(sources, end):
    days = [end - timedelta(days=i) for i in range(364, -1, -1)]
    known = {}
    for html in sources:
        incoming = Calendar(html).counts()
        # Prefer the explicitly requested window; use later sources only to fill holes.
        for k, v in incoming.items():
            known.setdefault(k, v)
        if all(d in known for d in days):
            return days, [known[d] for d in days]
    missing = [d.isoformat() for d in days if d not in known]
    raise ValueError("Calendar incomplete; existing dashboard kept. Missing: " + ", ".join(missing[:8]))


def stats(counts):
    return {
        "annual": sum(counts), "active": sum(x > 0 for x in counts),
        "last_30": sum(counts[-30:]), "mean_7": sum(counts[-7:])/7,
        "rolling_7": [sum(counts[i-6:i+1])/7 for i in range(6,len(counts))],
    }


def chart(dates, counts):
    m = stats(counts)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="880" height="492" viewBox="0 0 880 492" role="img" aria-labelledby="t d">', '<title id="t">GitHub activity dashboard</title>', f'<desc id="d">{m["annual"]} contributions, {m["active"]} active days, {m["last_30"]} contributions in the last 30 days. Public GitHub calendar through {dates[-1]}. Recent daily counts and a seven-day rolling average, plus daily activity over the last year.</desc>']
    I="#f3f0e9"; S="#b0b9c4"; G="#303a46"; A="#93d8d0"; B="#e9b776"; BG="#141920"
    def rect(x,y,w,h,fill,rad=0,stroke="none"):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{fill}" stroke="{stroke}"/>')
    def line(x,y,xx,yy,color):
        svg.append(f'<path d="M{x} {y}L{xx} {yy}" stroke="{color}" fill="none"/>')
    def text(x,y,s,size=14,color=S,anchor="start", weight=500,mono=True):
        font="Consolas,monospace" if mono else "Arial,Helvetica,sans-serif"
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="{font}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')
    rect(0,0,880,492,BG,16)
    text(27,34,"CONTRIBUTION TELEMETRY",18,I,weight=720,mono=False); text(851,34,dates[-1].isoformat()+" / UTC",13,S,anchor="end")
    tiles=[("365D TOTAL",f'{m["annual"]:,}'),("ACTIVE DAYS",f'{m["active"]} / 365'),("30D TOTAL",f'{m["last_30"]:,}'),("7D MEAN / DAY",f'{m["mean_7"]:.2f}')]
    for i,(label,value) in enumerate(tiles):
        x=27+i*210
        rect(x,53,195,67,"#1c242e",7,G)
        text(x+12,75,label,12,A)
        text(x+12,104,value,24,I,weight=700)
    line(27,141,852,141,G)
    text(27,165,"LAST 30 DAYS",15,I,weight=700)
    rect(543,155,11,11,"#536b82",2);text(561,165,"Daily count",12)
    line(673,161,691,161,B);text(700,165,"7-day mean",12)
    last=counts[-30:]
    maxv=math.ceil(max(*last, *m['rolling_7'][-30:]))
    step=1 if maxv<=4 else max(1,math.ceil(maxv/4))
    vmax=step*4
    for k in range(5):
        y=295-k*26
        line(54,y,847,y,G);text(45,y+4,k*step,11,anchor="end")
    points=[]
    for i,n in enumerate(last):
        x=60+i*26.4
        h=round(n/vmax*104,1)
        if n: rect(round(x,1),round(295-h,1),13,h,"#536b82" if i<29 else "#76b4b3",2)
        xx=x+6.5
        mean=m["rolling_7"][-30+i]
        points.append(f'{xx:.1f},{295-(mean/vmax)*104:.1f}')
        if i in (0,7,14,21,29):
            text(round(xx,1),315,dates[-30+i].strftime("%b %d"),11,anchor="middle")
    svg.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{B}" stroke-width="2.5" stroke-linejoin="round"/>')
    line(27,332,852,332,G);text(27,356,"365-DAY HEATMAP",15,I,weight=700)
    for i,(label,col) in enumerate([("0","#29313a"),("1–2","#365959"),("3–7","#487b76"),("8–15","#66aaa1"),("16+","#b0eadc")]):
        xx=548+i*58;rect(xx,345,10,10,col,2);text(xx+14,355,label,10)
    palette=["#29313a","#365959","#487b76","#66aaa1","#b0eadc"]
    offset=(dates[0].weekday()+1)%7
    for i,n in enumerate(counts):
        week,day=divmod(i+offset,7);x=49+week*15;y=385+day*11
        if day == 0 and dates[i].day<=7 and 1<=week<51: text(x,378,dates[i].strftime("%b"),10)
        level=0 if n==0 else 1 if n<=2 else 2 if n<=7 else 3 if n<=15 else 4
        rect(x,y,10,8,palette[level],2)
    for i,label in [(1,"M"),(3,"W"),(5,"F")]: text(30,392+i*11,label,10)
    text(27,479,"S(t) = Σ c(d)     ·     μ₇(t) = [c(t−6) + … + c(t)] / 7",12,S)
    text(850,479,"Current day may be partial",11,S,anchor="end")
    return "\n".join(svg+["</svg>",""])


def profile_summary(dates, counts, handle, compact=False):
    """Draw twelve equal 30-day buckets, without interpolation or invented data."""
    m = stats(counts)
    buckets = [sum(counts[i:i+30]) for i in range(len(counts)-360,len(counts),30)]
    last_dates = dates[-331::30]
    peak = max(buckets)
    step = max(1, math.ceil(peak/4))
    cap = 4*step
    w,h = (438,475) if compact else (880,286)
    x0,x1,y0,y1 = (45,403,417,277) if compact else (411,822,227,103)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',
         '<title id="title">GitHub profile activity summary</title>',
         f'<desc id="desc">{m["annual"]:,} contributions and {m["active"]} active days across the last 365 days. The area chart has twelve equal 30-day buckets through {dates[-1]} UTC.</desc>',
         '<defs><linearGradient id="area" x1="0%" y1="0%" x2="0%" y2="100%"><stop stop-color="#82d8bf" stop-opacity=".83"/><stop offset="1" stop-color="#82d8bf" stop-opacity=".07"/></linearGradient></defs>']
    bg, rule, main, subtle, green = "#101419","#2c363f","#f2f3f5","#b0bac3","#90dfc9"
    def rect(x,y,width,height,fill,rx=0,stroke="none"):
        s.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>')
    def path(d,stroke,fill="none",width=1):
        s.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>')
    def text(x,y,content,size,color=subtle,weight=500,aligned="start",mono=True):
        font="Consolas,monospace" if mono else "Arial,Helvetica,sans-serif"
        s.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="{font}" font-size="{size}" font-weight="{weight}" text-anchor="{aligned}">{escape(str(content))}</text>')
    rect(0,0,w,h,bg,14)
    rect(1,1,w-2,39,"#1c242c",13)
    for i,c in enumerate(["#df8179","#e0ba7d",green]):
        s.append(f'<circle cx="{19+i*13}" cy="20" r="3" fill="{c}"/>')
    text(68,24,f"{handle} $ profile",12,main,650)
    text(w-16,24,dates[-1].isoformat()+" UTC",11,subtle,500,"end")
    name = "Shanmugapriyan S" if handle.lower()=="geek007git" else handle
    text(25,85,name,30,main,700,mono=False)
    text(26,111,"GITHUB ACTIVITY  /  365 DAYS",12,green,700)
    for i,(label,value) in enumerate([("Contributions",f'{m["annual"]:,}'),("Days with activity",str(m["active"])),("Contributions/day · 7d",f'{m["mean_7"]:.2f}')]):
        y=151+i*33
        text(26,y,label,13,subtle)
        text(333 if not compact else 403,y,value,19,main,700,"end")
        path(f"M26 {y+11}H{333 if not compact else 403}",rule)
    if not compact:
        path("M364 65V255",rule)
        text(411,72,"CONTRIBUTION TREND",13,green,700)
        text(822,72,"per 30-day period",11,subtle,500,"end")
    else:
        text(25,255,"CONTRIBUTION TREND",12,green,700)
        text(403,255,"per 30-day period",11,subtle,500,"end")
    for i in range(5):
        y=y0-i*(y0-y1)/4
        path(f"M{x0} {y:.1f}H{x1}",rule)
        text(x1+9,y+4,i*step,10,subtle) if not compact else text(x0-7,y+4,i*step,10,subtle,500,"end")
    xy=[(x0+i*(x1-x0)/11,y0-n/cap*(y0-y1)) for i,n in enumerate(buckets)]
    points=" ".join(f"{x:.2f},{y:.2f}" for x,y in xy)
    path(f"M{x0} {y0} L{points} L{x1} {y0} Z","none","url(#area)")
    path("M"+points,green,"none",2)
    for i in (0,3,6,9,11):
        x,y=xy[i]
        s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3" fill="{green}"/>')
        text(round(x,1),y0+18,last_dates[i].strftime("%b %d"),10,subtle,500,"middle")
    text(x0,h-14,"12 × 30 days · current UTC day may be partial",10,subtle)
    return "\n".join(s+["</svg>",""])


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--handle", required=True)
    cli.add_argument("--end", type=date.fromisoformat, default=datetime.now(timezone.utc).date())
    cli.add_argument("--html", nargs="+", type=Path, help="Use captured calendar HTML instead of the network.")
    cli.add_argument("--out", type=Path, default=Path("assets/dashboard"))
    args=cli.parse_args()
    first=args.end-timedelta(days=364)
    sources=(p.read_text(encoding="utf-8") for p in args.html) if args.html else fetch(args.handle,first,args.end)
    dates, counts=window(sources,args.end)
    data={"source":PUBLIC.format(args.handle),"through_utc":str(args.end),"daily":dict(zip(map(str,dates),counts))}
    canonical=json.dumps(data,sort_keys=True,separators=(",",":")).encode()
    data["sha256"]=sha256(canonical).hexdigest()
    generated=chart(dates,counts)
    args.out.mkdir(parents=True,exist_ok=True)
    (args.out/"activity.svg").write_text(generated,encoding="utf-8")
    for filename, compact in (("summary.svg", False), ("summary-compact.svg", True)):
        (args.out/filename).write_text(profile_summary(dates, counts, args.handle, compact),encoding="utf-8")
    (args.out/"activity.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print(f'{len(counts)} days; {sum(counts)} contributions; through {args.end} UTC')


if __name__=="__main__":
    main()
