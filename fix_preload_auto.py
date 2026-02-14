
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace preload="metadata" with preload="auto"
content = content.replace('preload="metadata"', 'preload="auto"')

# Just in case some are still "none" (though I thought I fixed them)
content = content.replace('preload="none"', 'preload="auto"')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Set all videos to preload='auto'.")
