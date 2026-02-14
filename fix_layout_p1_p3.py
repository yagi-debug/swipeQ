
import re

def fix_layout():
    file_path = 'index.html'
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    # ---------------------------------------------------------
    # Page 1 Correct HTML (Based on custom_swipe.css analysis)
    # ---------------------------------------------------------
    page_1_html = """            <!-- Page 1: Main Visual -->
            <div class="swiper-slide page-1">
                <div class="slide-background">
                    <video autoplay loop muted playsinline>
                        <source src="videos/IMG_6069.mp4" type="video/mp4">
                        <source src="videos/IMG_6069.MOV" type="video/quicktime">
                    </video>
                </div>
                
                <div class="page-1-content">
                    <!-- Header -->
                    <div class="p1-header">
                        <div class="p1-logo">美容整体 ReLUMI</div>
                        <div class="p1-ribbon">初回限定キャンペーン</div>
                    </div>

                    <!-- Main Visual Text (Right aligned) -->
                    <div class="p1-main-visual">
                        <div class="p1-catch-small">天王寺駅徒歩3分</div>
                        <div class="p1-impact-copy">
                            根本改善<br>
                            ×<br>
                            美容整体
                        </div>
                        <div class="p1-keywords">
                            <div class="p1-kw-box"><span>骨格矯正</span></div>
                            <div class="p1-x">×</div>
                            <div class="p1-kw-box"><span>自律神経</span></div>
                        </div>
                    </div>

                    <!-- Bottom Offer -->
                    <div class="p1-bottom-offer">
                        <div class="p1-seal">
                            <div class="seal-inner">
                                <span>残り</span>
                                <span style="font-size:1.8rem; color:red;">3</span>
                                <span>名様</span>
                            </div>
                        </div>
                        <div class="p1-price-box">
                            <div class="p1-price-label">
                                <span class="p1-label-normal">通常 15,400円</span>
                                <span class="p1-label-menu">全身整体・姿勢矯正コース</span>
                            </div>
                            <div class="p1-price-value">
                                <span class="p1-price-num">3,300</span>
                                <span class="p1-price-unit">円</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>"""

    # ---------------------------------------------------------
    # Page 2 Correct HTML (Based on custom_swipe.css analysis)
    # ---------------------------------------------------------
    page_2_html = """            <!-- Page 2: Achievements -->
            <div class="swiper-slide page-2">
                <div class="slide-background">
                     <video autoplay loop muted playsinline>
                        <source src="videos/IMG_6069.mp4" type="video/mp4">
                        <source src="videos/IMG_6069.MOV" type="video/quicktime">
                    </video>
                </div>
                <!-- Note: CSS uses absolute positioning for P2, so no main wrapper needed primarily -->
                <div class="p2-header-container">
                     <div class="p2-sub-banner">医師も推薦する実力派サロン</div>
                </div>

                <div class="p2-circle-container">
                    <div class="p2-circle">
                        <span class="p2-circle-label">Google</span>
                        <span class="p2-circle-num">4.8</span>
                    </div>
                    <div class="p2-circle">
                        <span class="p2-circle-label">リピート</span>
                        <span class="p2-circle-num">90<span class="p2-unit">%</span></span>
                    </div>
                    <div class="p2-circle">
                        <span class="p2-circle-label">実績</span>
                        <span class="p2-circle-num">2<span class="p2-unit">万</span></span>
                    </div>
                </div>
            </div>"""

    # ---------------------------------------------------------
    # Page 3 Correct HTML (Based on custom_swipe.css analysis)
    # ---------------------------------------------------------
    page_3_html = """            <!-- Page 3: New Design (Ribbon & Course Box) with Static BG -->
            <div class="swiper-slide page-3">
                <div class="slide-background" style="background: url('images/page3_bg.png') no-repeat center center/cover;"></div>
                
                <div class="page-3-content">
                    <!-- Gold Ribbon Header -->
                    <div class="p3-ribbon-gold">
                        医師・専門家も絶賛
                    </div>

                    <!-- Course Box -->
                    <div class="p3-course-box">
                        <div class="p3-course-header">
                            <span class="p3-course-badge">初回限定</span>
                            <span class="p3-course-name">全身整体・姿勢矯正コース 等</span>
                        </div>
                        <div class="p3-photo-grid">
                            <div class="p3-photo-item">
                                <img src="images/min_pro.jpg" alt="全身整体">
                                <div class="p3-caption">全身整体</div>
                            </div>
                            <div class="p3-photo-item">
                                <img src="images/counseling_new.jpg" alt="根本原因診断">
                                <div class="p3-caption">根本原因診断</div>
                            </div>
                        </div>
                        
                        <div class="p3-lead-wrapper">
                            <div class="p3-lead-text">
                                通常価格 15,400円が<br>
                                <span class="p3-highlight-red">初回 3,300円</span><br>
                                で受けられます
                            </div>
                        </div>

                        <div class="p3-price-box">
                            <div class="p3-price-row-upper">
                                <span class="p3-price-label">通常</span>
                                <span class="p3-price-old">15,400</span>
                            </div>
                            <div>
                                <span style="font-size:2.5rem; color:#e53935; font-weight:bold;">3,300</span>
                                <span style="font-size:1rem;">円(税込)</span>
                            </div>
                        </div>
                    </div>

                    <!-- Bottom Link / Arrow -->
                    <div class="p3-arrow-down" style="margin-top:20px; color:#B08D55;">▼</div>
                </div>
            </div>"""

    # Regex replacements
    # 1. Replace Page 1
    content = re.sub(r'<!-- Page 1: Main Visual -->.*?</div>\s*</div>', page_1_html, content, flags=re.DOTALL)
    
    # 2. Replace Page 2
    content = re.sub(r'<!-- Page 2: Achievements -->.*?</div>\s*</div>', page_2_html, content, flags=re.DOTALL)
    
    # 3. Replace Page 3
    content = re.sub(r'<!-- Page 3: New Design .*?</div>\s*</div>', page_3_html, content, flags=re.DOTALL)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("Fixed layout for Pages 1-3.")

if __name__ == '__main__':
    fix_layout()
