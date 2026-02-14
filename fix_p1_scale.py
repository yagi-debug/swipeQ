
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Find Page 1 video and change style.
# Existing: style="width: 100%; height: 100%; object-fit: cover; filter: brightness(1.2);"
# New: style="width: 100%; height: 100%; object-fit: contain; filter: brightness(1.2); background-color: #000;"

# Also need to ensure the parent container has black background?

# Regex to find Page 1 video line.
# It usually looks like:
# <video autoplay loop muted playsinline webkit-playsinline preload="auto" fetchpriority="high"
#      style="width: 100%; height: 100%; object-fit: cover; filter: brightness(1.2);">

# I will replace `object-fit: cover` with `object-fit: contain; background: #000` specifically for Page 1.
# I need to be careful not to change others if they match the style string exactly (unlikely others have brightness 1.2 AND cover? Check P1).
# Page 1 is `IMG_1078_2.mp4`

# Let's target by src or context if possible.
# But regex replacement on the match is easier.

# Match the style attribute specifically for the video that has `fetchpriority="high"` (Page 1 unique attr).
pattern = r'(fetchpriority="high"[\s\S]*?style="[^"]*?)object-fit: cover;'

# Replace with `... object-fit: contain; background: #000; ...`
# Wait, if I change to `contain`, I might want to scale it down slightly?
# User said "Shrink a little". `contain` shrinks it to FIT. That's usually what "too zoomed" implies (cropping).
# If `contain` makes it too small (lots of black bars), that's another issue.
# But `cover` -> `contain` is the standard fix for "too zoomed/cropped".

if 'fetchpriority="high"' in content:
    content = re.sub(
        r'(fetchpriority="high"[\s\S]*?style="[^"]*?)object-fit: cover;',
        r'\1object-fit: contain; background: #000;',
        content
    )
else:
    # If fetchpriority missing, look for the video source or specific class?
    # Let's try matching the surrounding block.
    # <div class="swiper-slide page-1"> ... <video ... style="...">
    pass

# Also ensuring .page-1 background is black.
# <div class="swiper-slide page-1">
# It might have a background image or color in CSS.
# Let's add inline style to the div if needed, or rely on video background.
# Video background is safest.

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Page 1 video set to contain.")
