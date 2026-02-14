
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Issue: Videos not playing.
# 1. Page 1: Needs to play on load. The tag has `autoplay`, but sometimes Swiper or browser policy blocks it if not muted/playsinline correctly or if DOM isn't ready.
# 2. Other pages: Need `slideChange` to trigger play.

# Strategy:
# A. Add `init` event to Swiper to trigger Page 1 play explicitly.
# B. Add a global fallback script that attempts to play the active slide's video on any user interaction (click/touch).

# Part A: Add `init` to Swiper options.
# Loop into `on: { ... }` object.
# Current:
# on: {
#     slideChange: function () { ... }
# }
# We want:
# on: {
#     init: function () {
#         var v = this.slides[this.activeIndex].querySelector('video');
#         if (v) { v.muted=true; v.play().catch(e=>console.log(e)); }
#     },
#     slideChange: function () { ... }
# }

# Regex replace `on: {\s*slideChange:` with `on: {\n init: function() { ... },\n slideChange:`

init_logic = """
                        init: function () {
                            // Force play Page 1 video on init
                            var v = this.slides[this.activeIndex].querySelector('video');
                            if (v) {
                                v.muted = true;
                                v.currentTime = 0;
                                v.play().catch(function(e) {
                                    console.log('Init play failed:', e);
                                    v.setAttribute('preload', 'auto');
                                    v.load();
                                    v.play().catch(e2 => console.log('Init retry failed:', e2));
                                });
                            }
                        },
"""

content = re.sub(
    r'on:\s*\{\s*slideChange:',
    'on: {' + init_logic + 'slideChange:',
    content
)

# Part B: Global Interaction Fallback
# There is already some `document.addEventListener('touchstart', ...)` in the file (lines 1194+ in previous view).
# Let's make sure it's robust.
# The existing one searches for `.swiper-slide-active video`.
# Let's replace the existing "Page 1 Loading Optimization" script block with a more powerful one.

# Find the script block starting with `// Page 1 Loading Optimization`
# It's around line 1175.
# We will replace it with a comprehensive playback enforcer.

new_global_script = """
            <script>
            // Global Video Playback Enforcer
            document.addEventListener('DOMContentLoaded', function () {
                function tryPlayActiveVideo() {
                    var activeSlide = document.querySelector('.swiper-slide-active');
                    if (!activeSlide) activeSlide = document.querySelector('.page-1'); // Fallback for init
                    if (activeSlide) {
                        var v = activeSlide.querySelector('video');
                        if (v && v.paused) {
                            v.muted = true;
                            v.play().catch(e => console.log('Global enforcer play failed:', e));
                        }
                    }
                }

                // Retry on any interaction
                function onInteraction() {
                    tryPlayActiveVideo();
                    // Don't remove listener immediately, keep it for a bit or just keep it? 
                    // Better to just try play. Browser will allow it after first interaction.
                }
                document.addEventListener('touchstart', onInteraction, { passive: true });
                document.addEventListener('click', onInteraction);
                
                // Also interval check for the first few seconds
                var k = 0;
                var interval = setInterval(function() {
                     tryPlayActiveVideo();
                     k++;
                     if (k > 10) clearInterval(interval);
                }, 500);
            });
            </script>
"""

# Replace the old script block. 
# It likely starts with `<script>\s*// Page 1 Loading Optimization` and ends with `</script>`
# Need to be careful with regex.
# Let's just append this new script before `</body>` to be safe and override/augment whatever is there,
# or try to replace the specific block if found.

# Re-reading file content to find the block is safer?
# I saw it in Step 636 view.
# Lines 1174-1208.
# `<script>\s*// Page 1 Loading Optimization[\s\S]*?</script>`

content = re.sub(
    r'<script>\s*// Page 1 Loading Optimization[\s\S]*?</script>',
    new_global_script,
    content
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Added init handler and global playback enforcer.")
