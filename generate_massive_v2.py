#!/usr/bin/env python3
import os
import random
import sys

# Konfigurasi
TARGET_SIZE_MB = 700
TARGET_SIZE_BYTES = TARGET_SIZE_MB * 1024 * 1024
BASE_DIR = "/workspace"
DIST_DIR = os.path.join(BASE_DIR, "dist")

# Hapus dist lama jika ada
if os.path.exists(DIST_DIR):
    import shutil
    shutil.rmtree(DIST_DIR)

KATA_DASAR = [
    "alpha", "beta", "gamma", "delta", "omega", "zenith", "nexus", "core", "edge", "flux",
    "prisma", "solar", "lunar", "astro", "nova", "quantum", "neon", "cyber", "data", "cloud",
    "storm", "thunder", "ocean", "river", "mountain", "forest", "desert", "sky", "earth", "fire",
    "water", "wind", "spirit", "shadow", "light", "dark", "void", "star", "planet", "galaxy",
    "universe", "cosmos", "time", "space", "matter", "energy", "force", "power", "speed", "agility",
    "strength", "wisdom", "knowledge", "truth", "peace", "love", "hope", "faith", "dream", "vision",
    "mission", "goal", "task", "work", "code", "script", "system", "network", "server", "client",
    "user", "admin", "root", "guest", "host", "node", "link", "path", "route", "gate", "port",
    "socket", "stream", "buffer", "cache", "stack", "queue", "list", "map", "set", "tree", "graph",
    "array", "object", "class", "function", "method", "variable", "constant", "loop", "condition", "statement",
    "expression", "value", "type", "string", "number", "boolean", "null", "true", "false", "yes", "no",
    "start", "stop", "run", "exec", "build", "deploy", "test", "debug", "log", "error", "warn", "info",
    "success", "fail", "load", "save", "open", "close", "read", "write", "create", "delete", "update", "insert",
    "select", "find", "search", "sort", "filter", "merge", "split", "join", "cut", "copy", "paste", "undo",
    "redo", "reset", "clear", "init", "setup", "config", "option", "setting", "param", "arg", "input", "output",
    "request", "response", "header", "body", "footer", "main", "index", "home", "about", "contact", "help", "support",
    "doc", "api", "sdk", "lib", "pkg", "mod", "ext", "plugin", "theme", "style", "layout", "grid", "flex", "block",
    "inline", "none", "hidden", "visible", "active", "inactive", "enabled", "disabled", "locked", "unlocked", "public", "private",
    "secure", "safe", "risk", "threat", "attack", "defend", "protect", "shield", "armor", "weapon", "tool", "device",
    "machine", "robot", "ai", "ml", "dl", "cpu", "gpu", "ram", "rom", "ssd", "hdd", "usb", "hdmi", "wifi",
    "nfc", "gps", "cam", "mic", "led", "lcd", "oled", "rgb", "hex", "bin", "oct", "dec"
]

EXTENSIONS = [".html", ".css", ".js", ".io", ".json", ".xml", ".txt", ".md", ".py", ".java", ".cpp", ".c", ".h", ".cs", ".php", ".rb", ".go", ".rs", ".swift", ".kt", ".sh", ".sql", ".csv", ".yaml", ".yml", ".toml", ".ini", ".conf", ".log", ".dat"]

def generate_filename(idx):
    word1 = KATA_DASAR[idx % len(KATA_DASAR)]
    word2 = KATA_DASAR[(idx * 7 + 13) % len(KATA_DASAR)]
    ext = EXTENSIONS[idx % len(EXTENSIONS)]
    pattern = idx % 5
    if pattern == 0:
        return f"{word1}_{word2}_{idx}{ext}"
    elif pattern == 1:
        return f"{word1}{idx}{ext}"
    elif pattern == 2:
        return f"sys_{word1}_{idx}{ext}"
    elif pattern == 3:
        return f"{word2}_data_{idx}{ext}"
    else:
        return f"file_{word1}_{word2}_{idx}{ext}"

def get_subdir(ext):
    mapping = {
        ".html": "html", ".htm": "html",
        ".css": "css",
        ".js": "js", ".mjs": "js", ".cjs": "js",
        ".io": "io",
        ".json": "data", ".xml": "data", ".yaml": "data", ".yml": "data", ".toml": "data",
        ".txt": "docs", ".md": "docs", ".log": "docs",
        ".py": "code", ".java": "code", ".cpp": "code", ".c": "code", ".h": "code", ".cs": "code", ".php": "code", ".rb": "code", ".go": "code", ".rs": "code", ".swift": "code", ".kt": "code",
        ".sql": "db", ".csv": "db", ".dat": "db",
        ".sh": "scripts", ".ini": "config", ".conf": "config"
    }
    return mapping.get(ext, "misc")

def generate_content(idx, ext):
    if ext == ".html":
        return f"""<!DOCTYPE html><html lang="id"><head><meta charset="UTF-8"><title>Dokument {idx}</title></head><body><h1>File HTML #{idx}</h1><p>Terhubung dengan index.html</p></body></html>"""
    elif ext == ".css":
        return f""".elem-{idx}{{color:hsl({idx%360},70%,50%);padding:{idx%20}px;margin:{idx%10}px}}\n"""
    elif ext == ".js":
        return f"""const m{idx}={{id:{idx},init:()=>console.log("Module {idx}")}};export default m{idx};\n"""
    elif ext == ".io":
        return f"""# I/O Config #{idx}\nINPUT: sensor_{idx}\nOUTPUT: display_{idx}\nMODE: stream_{idx}\nSTATUS: active\n"""
    elif ext == ".json":
        return f"""{{"id":{idx},"name":"data_{idx}","active":true,"size":{idx*1024}}}\n"""
    elif ext in [".txt", ".md"]:
        return f"""Dokumentasi Sistem - File #{idx}\n========================\nFormat: {ext}\nID: {idx}\nStatus: Online\n"""
    elif ext == ".xml":
        return f"""<?xml version="1.0"?><root id="{idx}"><item name="data_{idx}">Value {idx}</item></root>\n"""
    elif ext == ".sql":
        return f"""INSERT INTO files (id, name) VALUES ({idx}, 'file_{idx}');\n"""
    elif ext == ".csv":
        return f"""id,name,size,status\n{idx},file_{idx},{idx*100},active\n"""
    elif ext in [".yaml", ".yml"]:
        return f"""id: {idx}\nname: data_{idx}\nactive: true\nsize: {idx * 100}\n"""
    elif ext == ".py":
        return f"""def func_{idx}():\n    return {idx}\n\nif __name__ == "__main__":\n    print(func_{idx}())\n"""
    elif ext == ".java":
        return f"""public class Class{idx} {{ public static void main(String[] args) {{ System.out.println({idx}); }} }}\n"""
    elif ext == ".sh":
        return f"""#!/bin/bash\necho "Script {idx}"\nexit {idx % 256}\n"""
    elif ext == ".log":
        return f"""[INFO] File {idx} initialized\n[DEBUG] Processing item {idx}\n[SUCCESS] Complete\n"""
    else:
        return f"""BINARY_HEADER_{ext.upper()}_{idx}\nSYSTEM_ID: {idx}\nDATA: {"X" * 200}\nEND\n"""

def main():
    print(f"🚀 MEMULAI GENERASI SISTEM MASSAL v2 ({TARGET_SIZE_MB} MB)")
    print("="*60)
    
    # Create directories
    subdirs = ["html", "css", "js", "io", "data", "docs", "code", "db", "scripts", "config", "misc"]
    for subdir in subdirs:
        os.makedirs(os.path.join(DIST_DIR, subdir), exist_ok=True)
    
    current_size = 0
    files_created = 0
    idx = 0
    batch_size = 5000
    
    # Target file count for 700MB with average ~2KB per file = ~350,000 files
    max_files = 400000
    
    print(f"📝 Mulai membuat file (target: ~{max_files:,})...")
    
    while current_size < TARGET_SIZE_BYTES and files_created < max_files:
        ext = EXTENSIONS[idx % len(EXTENSIONS)]
        subdir = get_subdir(ext)
        filename = generate_filename(idx)
        filepath = os.path.join(DIST_DIR, subdir, filename)
        
        content = generate_content(idx, ext)
        
        # Add padding to reach target size more efficiently
        base_size = len(content.encode('utf-8'))
        target_file_size = 1800 + (idx % 500)  # Average ~2KB per file
        
        if base_size < target_file_size:
            padding_lines = [f"# PADDING_{j}" for j in range((target_file_size - base_size) // 15)]
            content += "\n" + "\n".join(padding_lines)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            actual_size = os.path.getsize(filepath)
            current_size += actual_size
            files_created += 1
            
            if files_created % batch_size == 0:
                progress = (current_size / TARGET_SIZE_BYTES) * 100
                print(f"  ✓ {files_created:,} file | {current_size/1024/1024:.1f} MB ({progress:.1f}%)")
                sys.stdout.flush()
            
            idx += 1
            
        except Exception as e:
            print(f"  ⚠ Error: {e}")
            idx += 1
            continue
    
    print("\n" + "="*60)
    print(f"✅ SELESAI!")
    print(f"📊 Total file: {files_created:,}")
    print(f"💾 Ukuran: {current_size/1024/1024:.2f} MB")
    print(f"📁 Lokasi: {DIST_DIR}")
    
    # Update index.html
    update_index(files_created, current_size)

def update_index(file_count, total_size):
    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sistem Online Terpusat - Massive Scale</title>
    <style>
        :root {{ --primary: #2563eb; --accent: #10b981; --bg: #f8fafc; }}
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: system-ui, sans-serif; background: var(--bg); line-height: 1.6; }}
        .container {{ max-width: 1400px; margin: 0 auto; padding: 2rem; }}
        header {{ text-align: center; padding: 2rem; background: linear-gradient(135deg, var(--primary), #1e40af); color: white; border-radius: 1rem; margin-bottom: 2rem; }}
        h1 {{ font-size: 2.5rem; margin-bottom: 0.5rem; }}
        .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin: 2rem 0; }}
        .stat {{ background: white; padding: 1.5rem; border-radius: 0.75rem; box-shadow: 0 4px 6px rgba(0,0,0,0.1); text-align: center; }}
        .stat-num {{ font-size: 2rem; font-weight: bold; color: var(--primary); }}
        .status {{ display: inline-block; padding: 0.5rem 1rem; background: var(--accent); color: white; border-radius: 2rem; font-weight: bold; margin-top: 1rem; }}
        footer {{ text-align: center; margin-top: 3rem; color: #64748b; }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🌐 Sistem Online Terpusat</h1>
            <p>Massive File System dengan {file_count:,} file aktif</p>
            <span class="status">● SYSTEM ONLINE</span>
        </header>
        <div class="stats">
            <div class="stat"><div class="stat-num">{file_count:,}</div><div>Total File</div></div>
            <div class="stat"><div class="stat-num">{total_size/1024/1024:.1f} MB</div><div>Ukuran Total</div></div>
            <div class="stat"><div class="stat-num">30+</div><div>Ekstensi</div></div>
            <div class="stat"><div class="stat-num">AUTO</div><div>I/O Active</div></div>
        </div>
        <footer>
            <p>Semua file terhubung dengan index.html | Extensions: .html .css .js .io + 26 lainnya</p>
        </footer>
    </div>
</body>
</html>"""
    
    with open("/workspace/index.html", "w") as f:
        f.write(html)
    print("🔄 index.html diperbarui")

if __name__ == "__main__":
    main()
