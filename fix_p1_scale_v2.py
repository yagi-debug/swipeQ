
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Current P1 style (from previous step):
# object-fit: contain; background: #000; filter: brightness(1.2);

# New target:
# object-fit: contain; background: #000; filter: brightness(1.2); transform: scale(1.3);

# Search for the specific string I wrote last time.
# `object-fit: contain; background: #000;`

content = content.replace(
    'object-fit: contain; background: #000;',
    'object-fit: contain; background: #000; transform: scale(1.3);'
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Page 1 video scaled up (1.3x).")
