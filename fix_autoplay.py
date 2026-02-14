
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update all preload="none" to preload="metadata"
# This covers Shop video and any others.
content = content.replace('preload="none"', 'preload="metadata"')

# 2. Update slideChange logic to be more robust
# Current logic:
# slideChange: function () {
#     var swiper = this;
#     var activeIndex = swiper.activeIndex;
#
#     // AUTO PLAY VIDEO in current slide
#     var activeSlide = swiper.slides[activeIndex];
#     var v = activeSlide.querySelector('video');
#     if (v) {
#         if (v.paused) {
#             v.muted = true; // Ensure muted for autoplay
#             v.play().catch(e => console.log('Slide autoplay failed:', e));
#         }
#     }
#     // ... pause previous ...
# }

# New Logic:
# Check preload, set to auto if needed, load(), play() with retry.
# We will match the simplified slideChange block and replace it.

old_slide_change_start = r'slideChange: function \(\) \{'
old_slide_change_logic = r'var swiper = this;\s*var activeIndex = swiper\.activeIndex;\s*// AUTO PLAY VIDEO in current slide\s*var activeSlide = swiper\.slides\[activeIndex\];\s*var v = activeSlide\.querySelector\(\'video\'\);\s*if \(v\) \{\s*if \(v\.paused\) \{\s*v\.muted = true; // Ensure muted for autoplay\s*v\.play\(\)\.catch\(e => console\.log\(\'Slide autoplay failed:\', e\)\);\s*\}\s*\}'

# New logic string
new_slide_change_logic = """
                            var swiper = this;
                            var activeIndex = swiper.activeIndex;

                            // AUTO PLAY VIDEO in current slide
                            var activeSlide = swiper.slides[activeIndex];
                            var v = activeSlide.querySelector('video');
                            if (v) {
                                // Ensure preload is auto for active video
                                if (v.getAttribute('preload') === 'none' || v.getAttribute('preload') === 'metadata') {
                                    v.setAttribute('preload', 'auto');
                                }
                                if (v.paused) {
                                    v.muted = true;
                                    v.currentTime = 0; // Restart video
                                    var playPromise = v.play();
                                    if (playPromise !== undefined) {
                                        playPromise.catch(function(e) {
                                            console.log('Slide autoplay failed, retrying load:', e);
                                            v.load();
                                            v.play().catch(function(e2) {
                                                console.log('Retry failed:', e2);
                                            });
                                        });
                                    }
                                }
                            }
"""

# We need to be careful with regex matching of multi-line code.
# The original code has specific indentation.
# Let's try to find the start and end of the block or just the inner part if unique.
# The string "v.play().catch(e => console.log('Slide autoplay failed:', e));" is quite unique.
# Let's target the whole `if (v) { ... }` block inside slideChange.

target_block_regex = r'if \(v\) \{\s*if \(v\.paused\) \{\s*v\.muted = true; // Ensure muted for autoplay\s*v\.play\(\)\.catch\(e => console\.log\(\'Slide autoplay failed:\', e\)\);\s*\}\s*\}'

replacement_block = """
                            if (v) {
                                // Force preload auto
                                if (v.getAttribute('preload') !== 'auto') {
                                    v.setAttribute('preload', 'auto');
                                }
                                v.muted = true;
                                // Try to play
                                var p = v.play();
                                if (p !== undefined) {
                                    p.catch(function(e) {
                                        console.log('Autoplay failed, trying load():', e);
                                        v.load();
                                        v.play().catch(function(e2) {
                                            console.log('Final autoplay attempt failed:', e2);
                                        });
                                    });
                                }
                            }
"""

# Apply regex substitution
content = re.sub(target_block_regex, replacement_block, content)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Updated preload and slideChange logic.")
