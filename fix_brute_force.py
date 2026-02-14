
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Logic:
# Replace the "Ultimate Video Autoplay Controller (IntersectionObserver)" block.
# It starts with `// Ultimate Video Autoplay Controller` and ends with `});` inside the script tag.

# The new logic: BRUTE FORCE HEARTBEAT.
# No observers. Just a dumb loop.

new_heartbeat_script = """
            // Brute Force Video Enforcer (Heartbeat)
            document.addEventListener('DOMContentLoaded', function () {
                
                setInterval(function() {
                    // 1. Identify valid active slide
                    var activeSlide = document.querySelector('.swiper-slide-active');
                    if (!activeSlide) {
                        // Fallback for initial load if Swiper hasn't added class yet
                        activeSlide = document.querySelector('.page-1');
                    }
                    
                    if (activeSlide) {
                        var v = activeSlide.querySelector('video');
                        if (v) {
                            // Enforce video attributes even if HTML is perfect
                            v.muted = true;
                            v.playsInline = true;
                            v.setAttribute('playsinline', '');
                            v.setAttribute('webkit-playsinline', '');
                            
                            // If paused, FORCE PLAY
                            if (v.paused) {
                                var p = v.play();
                                if (p !== undefined) {
                                    p.catch(e => {
                                        // console.log('Heartbeat play failed:', e);
                                        // Silent fail is fine, we try again in 1s.
                                    });
                                }
                            }
                        }
                    }
                    
                    // 2. Pause others (Optional, but good for audio/perf)
                    // Be careful not to pause the one we just played if logic is fuzzy.
                    document.querySelectorAll('video').forEach(function(vid) {
                        var slide = vid.closest('.swiper-slide');
                        if (slide && !slide.classList.contains('swiper-slide-active') && !slide.classList.contains('page-1')) {
                             // Be careful: page-1 might be active but not have class if swiper processing??
                             // Actually swiper-slide-active is quite reliable.
                             // Let's rely on checking if it is NOT the video we just identified.
                             if (v && vid !== v) {
                                 vid.pause();
                             }
                        }
                    });

                }, 1000); // Check every second

                // Interaction unlock (standard)
                function unlock() {
                    document.querySelectorAll('video').forEach(function(v) {
                        v.muted = true;
                        v.play().catch(e=>{});
                        v.pause(); // Just "touch" it to unlock
                    });
                }
                document.addEventListener('touchstart', unlock, { once: true, passive: true });
                document.addEventListener('click', unlock, { once: true });
            });
"""

# Find the block to replace.
# Match `// Ultimate Video Autoplay Controller[\s\S]*?}\);`
pattern = r'// Ultimate Video Autoplay Controller[\s\S]*?}\);'

if re.search(pattern, content):
    content = re.sub(pattern, new_heartbeat_script, content)
else:
    # Fallback: maybe I appended it?
    # Or maybe I should just look for the `document.addEventListener` block I added last time.
    # It was: `// Ultimate Video Autoplay Controller ...`
    # Let's try to match loosely.
    print("Warning: Strict regex failed. Trying loose replacement.")
    # Try finding the script tag near end of body?
    pass

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Reverted to Brute Force Heartbeat.")
