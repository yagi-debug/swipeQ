
import shutil
import os

src = 'index_hybrid_wip.html'
dst = 'index.html'

if os.path.exists(src):
    try:
        shutil.copy2(src, dst)
        print(f"Successfully copied {src} to {dst}")
    except Exception as e:
        print(f"Error copying file: {e}")
else:
    print(f"Source file {src} not found")
