
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Logic:
# Replace the mess between `// Brute Force Video Enforcer` and `<!-- Question LP Scripts (Modified) -->`.

start_marker = '// Brute Force Video Enforcer'
end_marker = '<!-- Question LP Scripts (Modified) -->'

start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx != -1 and end_idx != -1:
    # We found the range.
    # The clean script to insert:
    clean_script = """// Brute Force Video Enforcer (Heartbeat)
            document.addEventListener('DOMContentLoaded', function () {
                
                setInterval(function() {
                    // 1. Identify valid active slide
                    var activeSlide = document.querySelector('.swiper-slide-active');
                    if (!activeSlide) {
                        // Fallback for initial load
                        activeSlide = document.querySelector('.page-1');
                    }
                    
                    if (activeSlide) {
                        var v = activeSlide.querySelector('video');
                        if (v) {
                            v.muted = true;
                            v.playsInline = true;
                            v.setAttribute('playsinline', '');
                            v.setAttribute('webkit-playsinline', '');
                            
                            if (v.paused) {
                                var p = v.play();
                                if (p !== undefined) {
                                    p.catch(e => { });
                                }
                            }
                        }
                    }
                    
                    // 2. Pause others 
                    document.querySelectorAll('video').forEach(function(vid) {
                        var slide = vid.closest('.swiper-slide');
                        if (slide && !slide.classList.contains('swiper-slide-active') && !slide.classList.contains('page-1')) {
                             if (v && vid !== v) {
                                 vid.pause();
                             }
                        }
                    });

                }, 1000); // Check every second

                function unlock() {
                    document.querySelectorAll('video').forEach(function(v) {
                        v.muted = true;
                        v.play().catch(e=>{});
                    });
                }
                document.addEventListener('touchstart', unlock, { once: true, passive: true });
                document.addEventListener('click', unlock, { once: true });
            });
            </script>
    </div>

    """
    
    # Perform replacement
    # Note: start_idx points to the comment start.
    # We need to preserve what was before it?
    # Actually, `// Brute Force ...` replaces the start marker itself.
    
    new_content = content[:start_idx] + clean_script + content[end_idx:]
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print("Successfully cleanup patched index.html.")

else:
    print("Error: Could not find markers for cleanup.")
    print(f"Start found: {start_idx != -1}, End found: {end_idx != -1}")
