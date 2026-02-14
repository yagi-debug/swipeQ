
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Strategy: Find video tags that DON'T have autoplay and add it.
# They all have `loop muted playsinline`. 
# We can target `loop muted` and replace with `autoplay loop muted`.

# 1. Shop and Flow videos
# Current pattern: `loop muted playsinline` or `src="..." loop muted`
# Replace `loop muted` with `autoplay loop muted`
# This simple replacement might double it if `autoplay` is already there?
# Page 1 has: `autoplay loop muted`.
# If I replace `loop muted` with `autoplay loop muted`, Page 1 becomes `autoplay autoplay loop muted`.
# Browser handles duplicate attributes fine, but let's be cleaner.

# Better regex:
# Look for `<video` tag that does NOT have `autoplay`.
# Or just brute force replace `loop muted` -> `autoplay loop muted` and then fix double autoplay.

content = content.replace('loop muted', 'autoplay loop muted')
content = content.replace('autoplay autoplay', 'autoplay')

# 2. Safety measures: Ensure we don't have all videos playing in background.
# I need to add a script to pause them. 
# I can append it to the `initSwipeLP` function or the global script I added.

# Let's update the global script I added in `fix_global_playback.py`.
# It looked like:
# <script>
# // Global Video Playback Enforcer
# document.addEventListener('DOMContentLoaded', function () {
# ...

# I'll inject the "Pause others" logic at the top of that function.
pause_logic = """
            // Global Video Playback Enforcer
            document.addEventListener('DOMContentLoaded', function () {
                // 1. Pause all videos except the first one (Page 1) to prevent background playback
                document.querySelectorAll('video').forEach(function(v) {
                    if (!v.closest('.page-1') && !v.closest('.swiper-slide-active')) {
                        v.pause();
                        v.currentTime = 0;
                    }
                });

                function tryPlayActiveVideo() {
"""

content = content.replace(
    '// Global Video Playback Enforcer\n            document.addEventListener(\'DOMContentLoaded\', function () {',
    pause_logic
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Added autoplay attribute and pause-others logic.")
