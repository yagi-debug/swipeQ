
import re

file_path = 'c:\\Users\\user\\Desktop\\swipeQ\\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Logic:
# Remove the section:
# // 2. Pause others 
# ...
# });

# Regex to match:
# // 2. Pause others[\s\S]*?}\);
# Note: the `});` closes the forEach.
# I need to be careful not to consume the outer closing braces.

# The block looks like:
#                     // 2. Pause others 
#                     document.querySelectorAll('video').forEach(function(vid) {
#                         var slide = vid.closest('.swiper-slide');
#                         if (slide && !slide.classList.contains('swiper-slide-active') && !slide.classList.contains('page-1')) {
#                              if (v && vid !== v) {
#                                  vid.pause();
#                              }
#                         }
#                     });

# I will replace it with empty string or comment.

pattern = r'// 2\. Pause others[\s\S]*?}\);'

if re.search(pattern, content):
    content = re.sub(pattern, '// 2. Pause others (Disabled for stability)', content)
    print("Successfully removed 'Pause others' logic.")
else:
    print("Warning: Could not find 'Pause others' block. Content might have changed.")

# Also, let's inject a CSS fix ensuring videos are visible.
# Find </head> and insert style.
css_fix = """
<style>
/* Emergency Visibility Fix */
video {
    display: block !important;
    opacity: 1 !important;
    visibility: visible !important;
}
</style>
"""
if '</head>' in content and 'Emergency Visibility Fix' not in content:
    content = content.replace('</head>', css_fix + '</head>')
    print("Added CSS visibility fix.")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
