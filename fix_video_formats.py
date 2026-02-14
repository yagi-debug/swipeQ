
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Shop Video (p17-video)
# Target: videos/shop.mov
# Current: videos/shop.mp4 (from v3 script)
content = content.replace('src="videos/shop.mp4"', 'src="videos/shop.mov"')

# 2. Flow Videos
# Target: videos/IMG_xxxx.mp4
# Current: videos/IMG_xxxx.mp4 (from v3 script)
# Just in case, I will make sure they are .mp4.
# If they are already .mp4, this does nothing. If they were .mov (unlikely given v3), it fixes them.
content = content.replace('videos/IMG_5033.mov', 'videos/IMG_5033.mp4')
content = content.replace('videos/IMG_6467.mov', 'videos/IMG_6467.mp4')
content = content.replace('videos/IMG_5987.mov', 'videos/IMG_5987.mp4')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Shop .mov, Flow .mp4")
