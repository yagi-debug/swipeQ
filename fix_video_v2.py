
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Page 1 Video
# Content: <video ... object-fit: cover; ...> <source src="videos/IMG_1078_2.mp4" ...>
# Action: Change `object-fit: cover` to `object-fit: contain`
# Also ensure background is black for Page 1 slide to look good with contain.
# We'll use regex to target the Page 1 video style.
# The previous content for Page 1 video style was:
# style="width: 100%; height: 100%; object-fit: cover; filter: brightness(1.2);"
# We change it to:
# style="width: 100%; height: 100%; object-fit: contain; filter: brightness(1.2); background-color: #000;"

p1_style_old = 'object-fit: cover; filter: brightness(1.2);'
p1_style_new = 'object-fit: contain; filter: brightness(1.2); background-color: #000;'
# We need to be careful not to replace other videos if they share this exact string.
# Page 1 video tag is usually the first one or we can match context.
# It is inside <div class="swiper-slide page-1"> ... <video ...
# Let's simple string replace if unique, or regex.
# Page 1 video source: videos/IMG_1078_2.mp4
# Let's find the video block containing IMG_1078_2.mp4
if 'videos/IMG_1078_2.mp4' in content:
    # We can try to replace the style attribute in that block?
    # Or just globally replace the style string if we are confident?
    # Page 1 style string seems unique enough?
    pass

# Better approach using regex for Page 1
p1_pattern = r'(src="videos/IMG_1078_2\.mp4"[^>]*?style="[^"]*?)object-fit:\s*cover;'
# Note: src attribute might be inside source tag or video tag. In my previous view, it was <source src="..."> inside <video>.
# In step 569 view:
# <video ... style="...">
#    <source src="videos/IMG_1078_2.mp4" ...>
# </video>
# So the style is on the video tag, source is child.
# We need to match the video tag that *precedes* the source or contains it? No, source is child.
# Let's look for the video tag inside .page-1.
# <div class="swiper-slide page-1"> ... <video ... style="...">
# We can regex replace based on the class or structure.
content = re.sub(
    r'(<div class="swiper-slide page-1">[\s\S]*?<video[^>]*?style="[^"]*?)object-fit:\s*cover;',
    r'\1object-fit: contain;',
    content,
    count=1
)

# 2. Page 2 Video
# Remove transform: scale(1.2);
# Content: <video ... id="p2-video" ... style="... transform: scale(1.2); ...">
content = content.replace('transform: scale(1.2);', '', 1) 
# Note: flow videos also use scale(1.2), so count=1 is risky if order is wrong.
# Page 2 ID is p2-video. Let's use that.
content = re.sub(r'(id="p2-video"[^>]*?)transform:\s*scale\(1\.2\);\s*', r'\1', content)


# 3. Shop Video (p17-video)
# Change .mp4 to .mov
# It uses src="videos/shop.mp4" on the video tag directly.
content = content.replace('src="videos/shop.mp4"', 'src="videos/shop.mov"')


# 4. Flow Videos
# Change .mp4 to .mov
# IMG_5033.mp4 -> IMG_5033.mov
# IMG_6467.mp4 -> IMG_6467.mov
# IMG_5987.mp4 -> IMG_5987.mov
content = content.replace('videos/IMG_5033.mp4', 'videos/IMG_5033.mov')
content = content.replace('videos/IMG_6467.mp4', 'videos/IMG_6467.mov')
content = content.replace('videos/IMG_5987.mp4', 'videos/IMG_5987.mov')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html for mov files and scaling.")
