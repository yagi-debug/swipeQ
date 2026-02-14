
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# The transitionEnd logic pauses ALL videos and then tries to play active.
# The slideChange logic (which runs earlier/simultaneously) tries to play active and pauses previous.
# Having transitionEnd pause ALL is likely killing the video started by slideChange if timing overlaps.
# Strategy: Remove the video logic from transitionEnd, rely ONLY on slideChange (which I just made robust).

# Current transitionEnd block (approximate structure):
# transitionEnd: function () {
#     // 1. Pause ALL videos first
#     document.querySelectorAll('video').forEach(...)
#     ...
#     // 2. Play Active Slide Video
#     ...
#     // 3. Preload Next Slide Video
#     ...
# }

# We want to keep "Preload Next Slide Video" but remove 1 and 2.
# Actually, the preload next logic is useful.
# Let's verify what `slideChange` does. It plays current, pauses previous.
# So `transitionEnd` pausing ALL is definitely aggressive and potentially buggy if it runs after slideChange starts playing.

# Let's replace the entire `transitionEnd` block with a simplified version that ONLY does preloading of next slide.

# Regex to capture the full transitionEnd block is hard because of nested braces.
# However, we know the content inside.

transition_end_content_start = r'transitionEnd: function \(\) \{'
# We'll rely on the specific comments I saw in the file view.
# // 1. Pause ALL videos first
# ...
# // 2. Play Active Slide Video
# ...
# // 3. Preload Next Slide Video

# I will replace the whole body of transitionEnd function.
# Or simpler: Just comment out the Pause ALL and Play Active sections inside it?
# Replacements:

# 1. Remove Pause ALL
content = re.sub(
    r'// 1\. Pause ALL videos first\s*document\.querySelectorAll\(\'video\'\)\.forEach\(function \(v\) \{\s*v\.pause\(\);\s*\}\);',
    '// 1. Pause ALL videos removed to avoid conflict',
    content
)

# 2. Remove Play Active (since slideChange handles it)
# We need to match the block carefully.
# logic: var activeSlide = ... if (video) { ... }
# Regex for that block:
# var activeSlide = this\.slides\[this\.activeIndex\];\s*var video = activeSlide\.querySelector\(\'video\'\);\s*if \(video\) \{[\s\S]*?\}\s*\}
# The closing brace count is tricky.
# Let's simpler approach: Re-write the whole transitionEnd property if possible.

# The TransitionEnd block in the file looks like:
# on: {
#     transitionEnd: function () {
#          ...
#     },
#     slideChange: function () {
#          ...
#     }
# }

# I will define the NEW transitionEnd block which ONLY has the preload next logic.
new_transition_end = """transitionEnd: function () {
                            // Logic moved to slideChange to prevent conflicts.
                            // Only keeping Next Slide Preload here.

                            // 3. Preload Next Slide Video (Lazy Load)
                            if (this.slides[this.activeIndex + 1]) {
                                var nextVideo = this.slides[this.activeIndex + 1].querySelector('video');
                                if (nextVideo && nextVideo.getAttribute('preload') === 'none') {
                                    nextVideo.setAttribute('preload', 'auto');
                                    nextVideo.load();
                                    nextVideo.pause();
                                }
                            }
                        },"""

# Now finding the old one.
# It starts with `transitionEnd: function () {` and ends before `slideChange: function () {`.
# So we can match everything between them.

content = re.sub(
    r'transitionEnd: function \(\) \{[\s\S]*?\},\s*slideChange:',
    new_transition_end + '\n                        slideChange:',
    content
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Removed conflicting transitionEnd video logic.")
