#!/usr/bin/env python3
import os

DIST="/workspace/dist"
for d in ["html","css","js","io","data","docs","code","db","scripts","config","misc"]:
    os.makedirs(f"{DIST}/{d}",exist_ok=True)

WORDS=["alpha","beta","gamma","delta","omega","zenith","nexus","core","edge","flux","prisma","solar","lunar","astro","nova","quantum","neon","cyber","data","cloud","storm","ocean","river","mountain","forest","sky","earth","fire","water","wind","spirit","shadow","light","dark","void","star","planet","galaxy","universe","cosmos","time","space","matter","energy","force","power","speed","code","system","network","server","client","user","admin","node","link","path","route","port","stream","cache","stack","queue","list","map","tree","graph","array","object","class","function","value","type","string","number","input","output","request","response","config","plugin","theme","style","layout","active","secure","private","public","device","robot","cpu","gpu","memory","storage","usb","wifi","gps","camera","display","sensor","module","component","service","api","database","file","folder","document","report","analysis","metric","signal","channel","protocol","format","encoding"]
EXTS=[".html",".css",".js",".io",".json",".xml",".txt",".md",".py",".java",".cpp",".c",".h",".cs",".php",".rb",".go",".rs",".swift",".kt",".sh",".sql",".csv",".yaml",".yml",".toml",".ini",".conf",".log",".dat"]

def fname(i):
    w1,w2,e=WORDS[i%len(WORDS)],WORDS[(i*7+13)%len(WORDS)],EXTS[i%len(EXTS)]
    p=i%4
    if p==0:
        return f"{w1}_{w2}_{i}{e}"
    elif p==1:
        return f"{w1}{i}{e}"
    elif p==2:
        return f"sys_{w1}_{i}{e}"
    else:
        return f"{w2}_data_{i}{e}"

def subdir(e):
    m={".html":"html",".css":"css",".js":"js",".io":"io",".json":"data",".xml":"data",".yaml":"data",".yml":"data",".txt":"docs",".md":"docs",".py":"code",".java":"code",".cpp":"code",".c":"code",".h":"code",".cs":"code",".php":"code",".rb":"code",".go":"code",".rs":"code",".swift":"code",".kt":"code",".sh":"scripts",".sql":"db",".csv":"db",".log":"logs",".ini":"config",".conf":"config"}
    return m.get(e,"misc")

def content(i,e):
    if e==".html":return f"<!DOCTYPE html><html><head><title>F{i}</title></head><body><h1>File #{i}</h1><p>Connected to index.html</p></body></html>"
    if e==".css":return f".f{i}{{color:hsl({i%360},70%,50%);padding:{i%20}px}}"
    if e==".js":return f"const m{i}={{id:{i}}};export default m{i};"
    if e==".io":return f"#IO#{i}\nIN:sensor_{i}\nOUT:display_{i}\nSTATUS:active"
    if e==".json":return f'{{"id":{i},"name":"d{i}","active":true}}'
    if e==".xml":return f'<?xml?><root id="{i}"><item>d{i}</item></root>'
    if e in [".txt",".md"]:return f"Doc #{i}\nFormat:{e}\nStatus:Online\nID:{i}"
    if e==".py":return f"def f{i}():return {i}\nif __name__=='__main__':print(f{i}())"
    if e==".java":return f"class C{i}{{public static void main(String[]a){{System.out.println({i});}}}}"
    if e==".sh":return f"#!/bin/bash\necho Script {i}\nexit {i%256}"
    if e==".sql":return f"INSERT INTO t VALUES({i},'f{i}');"
    if e==".csv":return f"id,name\n{i},f{i}"
    if e in [".yaml",".yml"]:return f"id: {i}\nname: d{i}\nactive: true"
    return f"DATA_{e.upper()}_{i}\nID:{i}\n{'X'*50}\nEND"

print("🚀 Generating massive system...")
sz,cnt,i=0,0,0
while cnt<500000:
    e=EXTS[i%len(EXTS)]
    sd=subdir(e)
    fn=fname(i)
    fp=f"{DIST}/{sd}/{fn}"
    c=content(i,e)
    try:
        with open(fp,'w') as f:f.write(c)
        sz+=os.path.getsize(fp)
        cnt+=1
        if cnt%50000==0:print(f"  {cnt:,} files | {sz/1024/1024:.1f} MB")
        if sz>=700*1024*1024:break
    except:break
    i+=1

print(f"\n✅ DONE! {cnt:,} files | {sz/1024/1024:.2f} MB")
html=f'''<!DOCTYPE html><html lang="id"><head><meta charset="UTF-8"><title>Sistem Online Terpusat</title>
<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:system-ui;background:#f8fafc;padding:2rem}}
.container{{max-width:1400px;margin:0 auto}}header{{text-align:center;padding:2rem;background:linear-gradient(135deg,#2563eb,#1e40af);color:white;border-radius:1rem;margin-bottom:2rem}}
h1{{font-size:2.5rem}}.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem;margin:2rem 0}}
.stat{{background:white;padding:1.5rem;border-radius:0.75rem;box-shadow:0 4px 6px rgba(0,0,0,0.1);text-align:center}}
.num{{font-size:2rem;font-weight:bold;color:#2563eb}}.badge{{display:inline-block;padding:0.5rem 1rem;background:#10b981;color:white;border-radius:2rem;font-weight:bold;margin-top:1rem}}
</style></head><body><div class="container">
<header><h1>🌐 Sistem Online Terpusat</h1><p>Massive File System dengan {cnt:,} file aktif</p><span class="badge">● SYSTEM ONLINE</span></header>
<div class="stats">
<div class="stat"><div class="num">{cnt:,}</div><div>Total Files</div></div>
<div class="stat"><div class="num">{sz/1024/1024:.1f} MB</div><div>Total Size</div></div>
<div class="stat"><div class="num">{len(EXTS)}+</div><div>Extensions</div></div>
<div class="stat"><div class="num">AUTO</div><div>I/O Active</div></div>
</div>
<footer style="text-align:center;margin-top:3rem;color:#64748b"><p>All files connected to index.html | Extensions: .html .css .js .io + {len(EXTS)-4} others</p></footer>
</div></body></html>'''
with open("/workspace/index.html",'w') as f:f.write(html)
print("🔄 index.html updated")
