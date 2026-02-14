import re
import os

html_path = 'c:/Users/user/Desktop/relumi_lp/relumi_lp_swipe/index.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove global video-background
# It looks like: <div class="video-background"> ... </div>
# Using a pattern that captures the div and its content. allowing for multiline.
# Note: video-background is at the top.
content = re.sub(r'<div class="video-background">[\s\S]*?</div>', '', content, count=1)

# 2. Define video blocks
# Note: Including both mp4 and MOV for robustness.
video_main = '''
            <div class="slide-background">
                <video autoplay loop muted playsinline>
                    <source src="videos/IMG_6069.mp4" type="video/mp4">
                    <source src="videos/IMG_6069.MOV" type="video/quicktime">
                </video>
            </div>'''

video_page2 = '''
            <div class="slide-background">
                <video autoplay loop muted playsinline>
                    <source src="videos/testmov.mp4" type="video/mp4">
                    <source src="videos/testmov.MOV" type="video/quicktime">
                </video>
            </div>'''

# 3. Insert video into slides
# Target: <div class="swiper-slide page-X">\n [whitespace] <div class="slide-content">
# We insert the video block between them.

def replace_func(match):
    opening_tag = match.group(1) # <div class="swiper-slide page-X">
    next_tag = match.group(2)    # <div class="slide-content">
    
    # Check if it is page-2
    # The class string usually looks like "swiper-slide page-2"
    if 'page-2"' in opening_tag or 'page-2 ' in opening_tag:
        return opening_tag + '\n' + video_page2 + next_tag
    else:
        return opening_tag + '\n' + video_main + next_tag

pattern = r'(<div class="swiper-slide [^"]+">)(\s*<div class="slide-content">)'

content = re.sub(pattern, replace_func, content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated index.html with per-slide video backgrounds.")
