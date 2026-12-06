#!/usr/bin/env python3
"""Focus reader: plain text (or a PDF via pdftotext) -> one self-contained reader.html for ADHD-friendly reading.

usage: build_reader.py <book.txt|book.pdf> <out.html> [--title T] [--chapter-regex REGEX]
Features in the page: Bionic bold (start of each word) or off, line focus (current line enlarged, rest dimmed),
pace mode (auto-advance at N wpm), 4-colour highlights + notes saved in localStorage, export highlights as .md.
Keys: j/k or arrows = line, b = bold mode, f = focus, p = pace, n = notes, c = chapters. No network, no CDN.
Default chapter rule: a line like "(12)" or "Chapter 12" starts a chapter; pass --chapter-regex for other books.
"""
import html
import json
import re
import subprocess
import sys


def text_of(p):
    if p.lower().endswith(".pdf"):
        return subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True, check=True).stdout
    return open(p, encoding="utf-8", errors="replace").read()


def chapters(t, rx):
    out, cur = [], {"title": "Start", "lines": []}
    for line in t.split("\n"):
        s = line.strip()
        if not s:
            continue
        if re.match(rx, s):
            if cur["lines"]:
                out.append(cur)
            cur = {"title": s[:80], "lines": []}
        else:
            cur["lines"].append(s)
    if cur["lines"]:
        out.append(cur)
    return out


PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title><style>
body{margin:0;background:#faf8f3;color:#222;font:20px/1.7 Georgia,serif}main{max-width:760px;margin:0 auto;padding:40px 20px 50vh}
.l{transition:all .15s;opacity:.35;padding:2px 6px;border-radius:4px}.nofocus .l{opacity:1}.l.cur{opacity:1;font-size:1.25em;background:#fff6d6}
h2{font:600 15px system-ui;letter-spacing:2px;text-transform:uppercase;color:#a33;margin-top:2.5em}
.hl1{background:#fff176}.hl2{background:#a5d6a7}.hl3{background:#90caf9}.hl4{background:#f48fb1}
#bar{position:fixed;top:0;left:0;right:0;background:#222;color:#eee;font:13px system-ui;padding:8px 12px;display:flex;gap:10px;z-index:2}
#bar button{background:#444;color:#eee;border:0;border-radius:4px;padding:4px 8px;cursor:pointer}
</style></head><body><div id="bar"><b>__TITLE__</b><button id="bb">Bold: bionic</button><button id="bf">Focus: on</button>
<button id="bp">Pace: off</button><input id="wpm" type="number" value="220" style="width:60px"> wpm<button id="be">Export highlights</button></div>
<main id="m"></main><script>
const BOOK=__BOOK__;let cur=0,bold=1,focus=1,pace=null;const key="reader:"+document.title;
const store=JSON.parse(localStorage.getItem(key)||'{"hl":{},"notes":{}}');
const bion=w=>{const n=Math.ceil(w.length*0.45);return "<b>"+w.slice(0,n)+"</b>"+w.slice(n)};
function render(){const m=document.getElementById("m");let h="",i=0;BOOK.forEach(c=>{h+="<h2>"+c.title+"</h2>";c.lines.forEach(l=>{
 const t=bold?l.replace(/[A-Za-zÀ-ɏ']+/g,bion):l;h+='<div class="l '+(store.hl[i]?"hl"+store.hl[i]:"")+'" data-i="'+i+'">'+t+"</div>";i++})});
 m.innerHTML=h;m.classList.toggle("nofocus",!focus);go(cur)}
function lines(){return document.querySelectorAll(".l")}
function go(i){const L=lines();if(!L.length)return;cur=Math.max(0,Math.min(L.length-1,i));L.forEach(x=>x.classList.remove("cur"));
 L[cur].classList.add("cur");L[cur].scrollIntoView({block:"center",behavior:"smooth"})}
document.addEventListener("keydown",e=>{if(e.target.tagName==="INPUT")return;
 if(["j","ArrowDown"," "].includes(e.key)){e.preventDefault();go(cur+1)}if(["k","ArrowUp"].includes(e.key)){e.preventDefault();go(cur-1)}
 if(e.key==="b"){bold=1-bold;render()}if(e.key==="f"){focus=1-focus;render()}if(e.key==="p")togglePace();
 if("1234".includes(e.key)){store.hl[cur]=store.hl[cur]==+e.key?0:+e.key;save();render()}
 if(e.key==="n"){const t=prompt("Note for this line",store.notes[cur]||"");if(t!==null){store.notes[cur]=t;save()}}});
function save(){localStorage.setItem(key,JSON.stringify(store))}
function togglePace(){if(pace){clearInterval(pace);pace=null}else{const L=lines();const step=()=>{const w=(L[cur]?.innerText||"").split(/\\s+/).length;
 clearInterval(pace);pace=setInterval(()=>{go(cur+1);step()},Math.max(400,w/(+document.getElementById("wpm").value||220)*60000))};step()}
 document.getElementById("bp").textContent="Pace: "+(pace?"on":"off")}
document.getElementById("bb").onclick=()=>{bold=1-bold;render();bb.textContent="Bold: "+(bold?"bionic":"off")};
document.getElementById("bf").onclick=()=>{focus=1-focus;render();bf.textContent="Focus: "+(focus?"on":"off")};
document.getElementById("bp").onclick=togglePace;
document.getElementById("be").onclick=()=>{const L=lines();let md="# Highlights: "+document.title+"\\n\\n";
 Object.keys(store.hl).forEach(i=>{if(store.hl[i])md+="- "+L[i].innerText+(store.notes[i]?"\\n  - note: "+store.notes[i]:"")+"\\n"});
 const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([md],{type:"text/markdown"}));a.download="highlights.md";a.click()};
document.addEventListener("click",e=>{const l=e.target.closest(".l");if(l)go(+l.dataset.i)});render();
</script></body></html>"""


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    title = a[a.index("--title") + 1] if "--title" in a else "Reader"
    rx = a[a.index("--chapter-regex") + 1] if "--chapter-regex" in a else r"^(\(\d+\)|chapter\s+\d+)(?=\s|$)"
    book = chapters(text_of(a[0]), re.compile(rx, re.I))
    for c in book:
        c["title"] = html.escape(c["title"])
        c["lines"] = [html.escape(x) for x in c["lines"]]
    page = PAGE.replace("__TITLE__", html.escape(title)).replace("__BOOK__", json.dumps(book).replace("</", "<\\/"))
    open(a[1], "w", encoding="utf-8").write(page)
    print("reader: %s (%d chapters, %d lines)" % (a[1], len(book), sum(len(c["lines"]) for c in book)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
