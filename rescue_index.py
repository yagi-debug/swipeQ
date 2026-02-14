
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove transitionEnd block from "on: { ... }"
# We want to keep slideChange.
# Current structure:
# on: {
#     transitionEnd: function () { ... },
#     slideChange: function () { ... }
# }
# Strategy: Replace "on: { ... transitionEnd ... slideChange:" with "on: { slideChange:"
# We match from `on: {` down to `slideChange:`.

# Regex: `on:\s*\{\s*transitionEnd:[\s\S]*?slideChange:`
# Replace with: `on: {\n                        slideChange:`

content = re.sub(
    r'on:\s*\{\s*transitionEnd:[\s\S]*?slideChange:',
    'on: {\n                        slideChange:',
    content
)

# 2. Reset Page 1 Video Tag to known good state
# It might be messed up.
# Target: The video tag in `.page-1`.
# <video autoplay loop muted playsinline webkit-playsinline preload="auto" fetchpriority="high" ...>
#    <source src="videos/IMG_1078_2.mp4" type="video/mp4">
# </video>

# I will find the block and replace the style/attributes.
p1_video_pattern = r'(<div class="swiper-slide page-1">[\s\S]*?<video)([^>]*?)>'
# We want to force style to object-fit: cover and ensure src is correct.
# Actually, replacing the whole video tag block is safer if I can match it.
# <video ...> ... </video>

# Let's just fix the style attribute if it exists.
# <video ... style="...">
# We want `style="width: 100%; height: 100%; object-fit: cover; filter: brightness(1.2);"`
# And ensure `preload="auto"`

# Find Page 1 video
match = re.search(r'(<div class="swiper-slide page-1">[\s\S]*?)<video([^>]*?)>', content)
if match:
    # We found the video tag start.
    video_attrs = match.group(2)
    
    # 1. Fix Style
    if 'style="' in video_attrs:
        # Replace existing style
        new_attrs = re.sub(r'style="[^"]*?"', 'style="width: 100%; height: 100%; object-fit: cover; filter: brightness(1.2);"', video_attrs)
    else:
        # Add style
        new_attrs = video_attrs + ' style="width: 100%; height: 100%; object-fit: cover; filter: brightness(1.2);"'
    
    # 2. Fix preload (Ensure it is auto)
    if 'preload="' in new_attrs:
         new_attrs = re.sub(r'preload="[^"]*?"', 'preload="auto"', new_attrs)
    else:
         new_attrs = new_attrs + ' preload="auto"'
         
    # Replace the attributes in content
    # We need to construct the regex to replace strictly this instance
    # This is tricky with simple replace if string is not unique.
    # But Page 1 video has `fetchpriority="high"` which others don't?
    # Line 189: `<video autoplay loop muted playsinline webkit-playsinline preload="auto" fetchpriority="high"`
    pass 

# Simpler approach for Page 1:
# Just replace the specific known broken line if it exists, or force the style.
# In Step 636 view: 
# <video autoplay loop muted playsinline webkit-playsinline preload="auto" fetchpriority="high"
# style="width: 100%; height: 100%; object-fit: contain; filter: brightness(1.2);">
# I changed it to `cover` in v3.
# Let's just Force Replace the whole opening tag to be sure.

p1_tag_replacement = '<video autoplay loop muted playsinline webkit-playsinline preload="auto" fetchpriority="high"\n                            style="width: 100%; height: 100%; object-fit: cover; filter: brightness(1.2);">'
    
content = re.sub(
    r'<div class="swiper-slide page-1">[\s\S]*?<video[^>]*?>', 
    '<div class="swiper-slide page-1">\n                    <div class="slide-background" style="background: none !important; background-image: none !important;">\n                        ' + p1_tag_replacement,
    content,
    count=1
)
# Note: The regex above matches `<div ...> ... <video ...>` which includes the container `slide-background` div potentially.
# The `[\s\S]*?` is greedy enough?
# Actually, the file structure is:
# <div class="swiper-slide page-1">
#     <div class="slide-background" ...>
#         <video ...>
# Be careful not to delete the slide-background div if I consume it in regex.
# My replacement string re-adds it. This is robust.

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Removed transitionEnd and restored Page 1.")
