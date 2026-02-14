
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Page 1 Video
# Revert object-fit: contain -> cover
# Also remove background-color: #000 if I added it.
# Structure: <video ... style="... object-fit: contain; ... background-color: #000;">
# We will use regex to find the Page 1 video style and fix it.
# We look for the video tag inside .page-1 again.
content = re.sub(
    r'(<div class="swiper-slide page-1">[\s\S]*?<video[^>]*?style="[^"]*?)object-fit:\s*contain;[^"]*?background-color:\s*#000;',
    r'\1object-fit: cover;', 
    content, 
    count=1
)
# Fallback regex if background color wasn't exactly that or order differed
content = re.sub(
    r'(<div class="swiper-slide page-1">[\s\S]*?<video[^>]*?style="[^"]*?)object-fit:\s*contain;',
    r'\1object-fit: cover;',
    content,
    count=1
)


# 2. Shop Video (p17-video)
# Actions: 
# a) Switch .mov -> .mp4
# b) Scale: Current is 1.5. Target 1.5 * 0.7 = 1.05.
content = content.replace('src="videos/shop.mov"', 'src="videos/shop.mp4"')
content = content.replace('transform: scale(1.5);', 'transform: scale(1.05);')


# 3. Flow Videos
# Actions:
# a) Switch .mov -> .mp4
# b) Scale: Current is 1.2. Target 1.2 * 0.9 = 1.08.
content = content.replace('videos/IMG_5033.mov', 'videos/IMG_5033.mp4')
content = content.replace('videos/IMG_6467.mov', 'videos/IMG_6467.mp4')
content = content.replace('videos/IMG_5987.mov', 'videos/IMG_5987.mp4')

# Use regex to change scale(1.2) to scale(1.08) ONLY for Flow videos.
# Flow videos have class="flow-img".
# We can find them by class and replace the scale value.
# There are 3 flow videos. We can do Global replace if scale(1.2) is unique to them?
# Page 2 video started with scale(1.2) but I removed it in previous step.
# So effectively, only Flow videos should have `scale(1.2)` now?
# Let's verify: In fix_video_v2.py I removed scale(1.2) from p2-video. 
# So yes, global replace of `transform: scale(1.2);` -> `transform: scale(1.08);` should be safe for Flow videos.
content = content.replace('transform: scale(1.2);', 'transform: scale(1.08);')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: P1 cover, Shop/Flow MP4 & new scale.")
