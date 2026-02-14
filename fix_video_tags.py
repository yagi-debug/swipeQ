
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Page 2 Video (p2-video)
# Target: preload="auto" (it was auto in my view, but let's make sure) and style upgrade
# Current in view: preload="auto" ... style="... object-fit: cover; filter: brightness(1.2);"
# New: style="... object-fit: cover; transform: scale(1.2); transform-origin: center; filter: brightness(1.2);"

p2_pattern = r'(id="p2-video"[^>]*?style="[^"]*?)object-fit:\s*cover;\s*filter:\s*brightness\(1\.2\);'
p2_replacement = r'\1object-fit: cover; transform: scale(1.2); transform-origin: center; filter: brightness(1.2);'
content = re.sub(p2_pattern, p2_replacement, content)

# 2. Shop Video (p17-video)
# Target: preload="metadata", transform: scale(1.5)
# Current: preload="none" ... style="... object-fit: cover;"
content = content.replace('id="p17-video" style="width: 100%; height: 100%; object-fit: cover;"', 
                          'id="p17-video" style="width: 100%; height: 100%; object-fit: cover; transform: scale(1.5); transform-origin: center;"')
content = re.sub(r'(id="p17-video"[^>]*?)preload="none"', r'\1preload="metadata"', content)


# 3. Flow Videos (class="flow-img")
# Target: preload="metadata", transform: scale(1.2)
# Current: preload="none" ... style="... object-fit: cover; ... filter: brightness(...);"

# Replace preload="none" for flow videos (we can match by class or just the line structure)
# The lines look like: <video src="videos/IMG_..." ... preload="none"
# We can just do a global replace for these specific files if we want, or use regex.
# Let's use regex for the style attribute to add scale.
# Pattern: style="... object-fit: cover; margin: ..."
# We want to insert "transform: scale(1.2);" after "object-fit: cover;"

flow_style_pattern = r'(class="flow-img"[^>]*?style="[^"]*?object-fit:\s*cover;)'
flow_style_replacement = r'\1 transform: scale(1.2);'
content = re.sub(flow_style_pattern, flow_style_replacement, content)

# Also update their preload
# They all have src="videos/IMG_..." and class="flow-img". 
# Let's replace preload="none" with preload="metadata" where class="flow-img" is present nearby? 
# Simpler: replace the specific strings unique to those lines.
content = content.replace('video src="videos/IMG_5033.mp4" loop muted playsinline webkit-playsinline preload="none"', 
                          'video src="videos/IMG_5033.mp4" loop muted playsinline webkit-playsinline preload="metadata"')
content = content.replace('video src="videos/IMG_6467.mp4" loop muted playsinline webkit-playsinline preload="none"', 
                          'video src="videos/IMG_6467.mp4" loop muted playsinline webkit-playsinline preload="metadata"')
content = content.replace('video src="videos/IMG_5987.mp4" loop muted playsinline webkit-playsinline preload="none"', 
                          'video src="videos/IMG_5987.mp4" loop muted playsinline webkit-playsinline preload="metadata"')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html")
