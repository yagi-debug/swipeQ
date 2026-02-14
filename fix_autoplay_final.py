
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Logic:
# 1. Provide a `transitionEnd` handler that plays the video.
# 2. Keep `slideChange` handler but maybe make it less aggressive about playing or just let it try?
#    - If `slideChange` plays, good.
#    - If `slideChange` fails (promise rejected), `transitionEnd` will try again when fully visible.
#    - Redundancy is fine as long as we don't restart a playing video.

# Current `on` block:
# on: {
#    init: ...,
#    slideChange: ...
# }

# We want:
# on: {
#    init: ...,
#    transitionEnd: function() {
#         var activeSlide = this.slides[this.activeIndex];
#         var v = activeSlide.querySelector('video');
#         if (v) {
#             if (v.paused) {
#                 v.muted = true;
#                 v.play().catch(e => console.log('transitionEnd play failed:', e));
#             }
#         }
#    },
#    slideChange: ...
# }

# Regex to insert `transitionEnd` before `slideChange`.
# Match `slideChange: function` and prepend `transitionEnd: function ... ,`

transition_end_logic = """
                        transitionEnd: function () {
                            // Ensure video plays when slide is fully visible (critical for mobile)
                            var activeSlide = this.slides[this.activeIndex];
                            var v = activeSlide.querySelector('video');
                            if (v) {
                                if (v.paused) {
                                    v.muted = true;
                                    v.play().catch(function(e) {
                                        console.log('transitionEnd play failed:', e);
                                        // Final desperate attempt
                                        v.setAttribute('preload', 'auto');
                                        v.load();
                                        v.play().catch(e2 => console.log('transitionEnd retry failed:', e2));
                                    });
                                }
                            }
                        },
"""

content = re.sub(
    r'slideChange: function',
    transition_end_logic + 'slideChange: function',
    content
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Added transitionEnd playback logic.")
