#!/usr/bin/env python3
import os
import sys

# Configuration
BASE_DIR = "/workspace/dist"
FILES_PER_TYPE = 2500  # Total 10,000 files
MAX_SIZE_MB = 1024  # 1 GB limit

file_types = {
    'html': {
        'content': '''<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>File {num} - HTML</title>
    <link rel="stylesheet" href="../styles/main.css">
</head>
<body>
    <div class="container">
        <h1>📄 File HTML #{num}</h1>
        <p>Ini adalah file HTML ke-{num} dari sistem terpusat.</p>
        <p><a href="../index.html">← Kembali ke Index</a></p>
    </div>
</body>
</html>''',
        'dir': 'html'
    },
    'css': {
        'content': '''/* File CSS #{num} */
.css-file-{num} {{
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 20px;
    border-radius: 10px;
    color: white;
    font-family: 'Segoe UI', sans-serif;
}}

.css-file-{num} h2 {{
    font-size: 2em;
    margin-bottom: 15px;
}}
''',
        'dir': 'css'
    },
    'js': {
        'content': '''// File JS #{num}
(function() {{
    'use strict';
    
    const FileInfo_{num} = {{
        id: {num},
        type: 'js',
        name: 'js_{num}.js',
        createdAt: new Date().toISOString(),
        size: '{size}'
    }};
    
    console.log('File JS #{num} loaded:', FileInfo_{num});
    
    window.FileInfo_{num} = FileInfo_{num};
}})();
''',
        'dir': 'js'
    },
    'io': {
        'content': '''{{
    "id": {num},
    "type": "io",
    "name": "io_{num}.io",
    "timestamp": "{timestamp}",
    "data": {{
        "input": "sample_input_{num}",
        "output": "sample_output_{num}",
        "status": "active",
        "connected": true
    }},
    "metadata": {{
        "version": "1.0",
        "system": "online",
        "autoImport": true
    }}
}}''',
        'dir': 'io'
    }
}

def generate_files():
    total_files = 0
    total_size = 0
    
    print("🚀 Memulai pembuatan file sistem...")
    print(f"📁 Target: {FILES_PER_TYPE} file per tipe ({len(file_types)} tipe)")
    print(f"💾 Maksimum ukuran: {MAX_SIZE_MB} MB\n")
    
    for file_type, config in file_types.items():
        dir_path = os.path.join(BASE_DIR, config['dir'])
        os.makedirs(dir_path, exist_ok=True)
        
        print(f"📄 Membuat {FILES_PER_TYPE} file {file_type.upper()}...")
        
        for i in range(1, FILES_PER_TYPE + 1):
            if file_type == 'io':
                from datetime import datetime
                timestamp = datetime.now().isoformat()
                content = config['content'].format(num=i, timestamp=timestamp)
            else:
                content = config['content'].format(num=i, size=f"{i}KB")
            
            file_path = os.path.join(dir_path, f"{file_type}_{i}.{file_type}")
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            total_files += 1
            total_size += len(content.encode('utf-8'))
            
            if i % 500 == 0:
                print(f"   ✓ {i}/{FILES_PER_TYPE} file {file_type.upper()} selesai")
        
        print(f"   ✅ Selesai: {config['dir']}/\n")
    
    size_mb = total_size / (1024 * 1024)
    print("=" * 50)
    print(f"✅ SELESAI!")
    print(f"📊 Total file: {total_files:,} file")
    print(f"💾 Total ukuran: {size_mb:.2f} MB")
    print(f"📁 Lokasi: {BASE_DIR}/")
    print("=" * 50)
    
    return total_files, size_mb

if __name__ == "__main__":
    generate_files()
