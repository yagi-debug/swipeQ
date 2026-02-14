
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Logic:
# Replace the previous "Global Video Playback Enforcer" or just append this new logic.
# The "Global Video Playback Enforcer" I added in `fix_global_playback.py` and modified in `fix_add_autoplay.py`
# starts with `// Global Video Playback Enforcer`.

# I will replace that entire block with the Ultimate IntersectionObserver version.

new_observer_script = """
            // Ultimate Video Autoplay Controller (IntersectionObserver)
            document.addEventListener('DOMContentLoaded', function () {
                
                // 1. Setup Observer
                var observerOptions = {
                    root: null, // viewport
                    rootMargin: '0px',
                    threshold: 0.5 // 50% visible
                };

                var observer = new IntersectionObserver(function(entries) {
                    entries.forEach(function(entry) {
                        var v = entry.target;
                        if (entry.isIntersecting) {
                            // Video is visible
                            if (v.paused) {
                                v.muted = true;
                                v.playsInline = true;
                                var p = v.play();
                                if (p !== undefined) {
                                    p.catch(function(e) {
                                        console.log('Observer play failed:', e);
                                        // Retry once
                                        v.muted = true;
                                        v.play().catch(e2 => {});
                                    });
                                }
                            }
                        } else {
                            // Video is hidden
                            if (!v.paused) {
                                v.pause();
                            }
                        }
                    });
                }, observerOptions);

                // 2. Observe all videos
                var videos = document.querySelectorAll('video');
                videos.forEach(function(v) {
                    observer.observe(v);
                    // Also enable playsinline manually just in case
                    v.setAttribute('playsinline', '');
                    v.setAttribute('webkit-playsinline', '');
                    v.muted = true;
                });

                // 3. MutationObserver to handle dynamically added videos (if any, though Swiper usually has them in DOM)
                // or just re-run on slideChange? 
                // Swiper `init` or `slideChange` can trigger a re-scan if needed, but usually videos are static in DOM.
                
                // 4. Interaction Fallback (Keep this, it's good)
                function onInteraction() {
                    // Try to play visible videos if they are stuck
                    document.querySelectorAll('video').forEach(function(v) {
                        // Check visibility via simple check if needed, or just trust observer handles it.
                        // But if observer failed due to policy, interaction unlocks it.
                        if (!v.paused) return;
                        
                        // Check if visible (roughly)
                        var rect = v.getBoundingClientRect();
                        var isVisible = (
                            rect.top >= 0 &&
                            rect.left >= 0 &&
                            rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
                            rect.right <= (window.innerWidth || document.documentElement.clientWidth)
                        );
                        if (isVisible) {
                            v.muted = true;
                            v.play().catch(e => {});
                        }
                    });
                    
                    // Unbind after success? No, keep it.
                }
                document.addEventListener('touchstart', onInteraction, { passive: true });
                document.addEventListener('click', onInteraction);
            });
"""

# Find the block to replace.
# It starts with `// Global Video Playback Enforcer` and ends before `</script>` or just ends the function.
# The previous block was inside `<script> ... </script>`.
# I'll rely on the comment string `// Global Video Playback Enforcer`.

if '// Global Video Playback Enforcer' in content:
    # Replace from there to the closing `});` of that event listener?
    # It's risky to regex match exactly. 
    # Let's just append the new logic at the END of the body (before </body>) and leave the old one?
    # No, conflict.
    # The old one pauses videos on load. The new one handles pause via observer (if not intersecting).
    # I should try to replace it.
    
    # Regex for the block:
    # `// Global Video Playback Enforcer[\s\S]*?}\);` matches until the end of the EventListener.
    content = re.sub(
        r'// Global Video Playback Enforcer[\s\S]*?}\);',
        new_observer_script,
        content
    )
else:
    # If I can't find it (maybe I messed up the previous write?), I will just append it.
    print("Warning: Could not find previous Global block. Appending new one.")
    content = content.replace('</body>', '<script>' + new_observer_script + '</script></body>')


with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully patched index.html: Added IntersectionObserver logic.")
