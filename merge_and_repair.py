
import re

# Verified Clean HTML for Pages 1-5
PAGES_1_5 = r'''
            <!-- Page 1: Main Visual -->
            <div class="swiper-slide page-1">
                <div class="slide-background">
                    <video autoplay loop muted playsinline>
                        <source src="videos/IMG_6069.mp4" type="video/mp4">
                        <source src="videos/IMG_6069.MOV" type="video/quicktime">
                    </video>
                </div>
                <div class="slide-content page-1-content">
                    <div class="p1-header">
                        <div class="p1-logo">美容整体ReLUMI</div>
                        <div class="p1-flag">
                            <span>年中無休</span><br>
                            <span class="p1-flag-big">1万人</span><span class="p1-flag-small">が選ぶ</span>
                        </div>
                    </div>
                    <div class="p1-ribbon">
                        <span class="ribbon-text">初回<span style="font-size: 1.5em; font-weight: 800;">78.5</span>%OFF<br>クーポン券</span>
                    </div>
                    <div class="p1-main-visual">
                        <p class="p1-catch-small" style="text-align: center; line-height: 1.4; font-size: 1.3rem;">
                            <span style="font-size: 1.6rem; font-weight: bold; color: #333;">マッサージは卒業</span><br>
                            <span style="font-size: 1.9rem; color: #B08D55;">一生モノの<br>「疲れない体」へ</span>
                        </p>
                    </div>
                    <div class="p1-bottom-wrapper">
                        <div class="p1-bottom-offer">
                            <div class="p1-seal">
                                <div class="seal-inner">
                                    <span>姿勢改善</span><br>
                                    <span>専門院</span>
                                </div>
                            </div>
                            <div class="p1-keywords">
                                <span class="p1-kw-box">姿勢</span><span class="p1-x">×</span>
                                <span class="p1-kw-box">美容</span><span class="p1-x">×</span>
                                <span class="p1-kw-box">自律神経</span><span class="p1-text-small">ケア</span>
                            </div>
                            <div class="p1-price-box">
                                <div class="p1-price-label">
                                    <span class="p1-label-normal">通常 15,400円</span>
                                    <span class="p1-label-menu">根本原因診断＋全身美容整体コース が</span>
                                </div>
                                <div class="p1-price-value">
                                    <span class="p1-price-num">3,300</span><span class="p1-price-unit">円で受けられる！</span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Page 2: Achievements -->
            <div class="swiper-slide page-2">
                <div class="slide-background">
                    <video autoplay loop muted playsinline>
                        <source src="videos/IMG_6069.mp4" type="video/mp4">
                        <source src="videos/IMG_6069.MOV" type="video/quicktime">
                    </video>
                </div>
                <div class="slide-content">
                    <div class="p2-header-container">
                        <div class="p2-top-banner transparent">
                            <div class="p2-kw-wrapper">
                                <span class="p1-kw-box">姿勢</span><span class="p1-x">×</span>
                                <span class="p1-kw-box">美容</span><span class="p1-x">×</span>
                                <span class="p1-kw-box">自律神経</span><span class="p1-text-small">ケア</span>
                            </div>
                        </div>
                        <div class="p2-sub-banner">
                            <span style="color: #B08D55;">根本改善の専門院</span>として話題
                        </div>
                    </div>
                    <div class="p2-circle-container">
                        <div class="p2-circle">
                            <span class="p2-circle-label">累計施術実績</span>
                            <span class="p2-circle-num">1<span class="p2-unit">万人以上</span></span>
                        </div>
                        <div class="p2-circle">
                            <span class="p2-circle-label">Google口コミ</span>
                            <span class="p2-circle-num">4.7<span class="p2-unit">点以上</span></span>
                        </div>
                        <div class="p2-circle">
                            <span class="p2-circle-label">天王寺駅</span>
                            <span class="p2-circle-num"><span class="p2-unit">徒歩</span>3<span class="p2-unit">分</span></span>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Page 3: Closing 1 -->
            <div class="swiper-slide page-3">
                <div class="slide-background">
                    <img src="images/page3_bg.png" alt="Background" style="width: 100%; height: 100%; object-fit: cover;">
                </div>
                <div class="slide-content page-3-content">
                    <div class="p3-ribbon-gold">このページからのご予約</div>
                    <div class="p3-course-box">
                        <div class="p3-course-header">
                            <span class="p3-course-badge">初回限定</span>
                            <span class="p3-course-name">全身整体・姿勢矯正コース 等</span>
                        </div>
                        <div class="p3-photo-grid">
                            <div class="p3-photo-item">
                                <img src="images/counseling.jpg" alt="根本原因診断">
                                <span class="p3-caption">根本原因診断</span>
                            </div>
                            <div class="p3-photo-item">
                                <img src="images/flow_treatment_new.jpg" alt="全身整体">
                                <span class="p3-caption">全身整体</span>
                            </div>
                        </div>
                    </div>
                    <div class="p3-lead-wrapper">
                        <div class="p3-lead-text">マッサージいらずの身体へ</div>
                        <div class="p3-lead-sub">＼ <span class="p3-highlight-red">初回限定</span>の<span class="p3-highlight-red">特別価格</span> ♪ ／</div>
                    </div>
                    <div class="p3-price-box">
                        <div class="p3-price-row-upper">
                            <span class="p3-price-label">通常価格</span>
                            <span class="p3-price-old">15,400円</span>
                            <span class="p3-triangle-down">▼</span>
                        </div>
                        <div class="p3-price-row-main">
                            <div class="p3-discount-badge">初回限定<br><span style="font-size: 1.2em;">78</span>%OFF</div>
                            <div class="p3-price-main">3,300<span class="p3-unit-main">円</span><span class="p3-tax">(税込)</span></div>
                        </div>
                    </div>
                    <div class="p3-bottom-link">
                        <span class="p3-arrow-down" style="color: #B08D55;">▼</span> <span class="p3-link-text">特別価格で今すぐ予約する</span> <span class="p3-arrow-down" style="color: #B08D55;">▼</span>
                    </div>
                </div>
            </div>

            <!-- Page 4: Problem -->
            <div class="swiper-slide page-4">
                <div class="slide-background" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);"></div>
                <div class="slide-content">
                    <h2 class="v-cut-header">こんな <span style="color: #B08D55;">お悩み</span><br>ありませんか？</h2>
                    <div class="problem-bubbles">
                        <div class="bubble b1">顔のむくみや<br>たるみが<br>気になる</div>
                        <div class="bubble b2">眼精疲労が<br>しんどくて<br><span style="color: #B08D55;">目がチカチカ</span>する</div>
                        <div class="bubble b3"><strong>「疲れてる？」</strong>と<br>聞かれることが増えた</div>
                        <div class="bubble b4">写真に写る自分の顔が、<br>昔より大きく・四角く感じる</div>
                        <div class="bubble b5">肌荒れやニキビ<br>がなかなか<br>よくならない</div>
                    </div>
                </div>
            </div>

            <!-- Page 5: Solution -->
            <div class="swiper-slide page-5">
                <div class="slide-background">
                    <img src="images/page3_bg.png" alt="Background" style="width: 100%; height: 100%; object-fit: cover;">
                </div>
                <div class="slide-content">
                    <h2 class="solution-header">姿勢・不調 のお悩み解決は<br>ReLUMI（リルミ）にお任せください。</h2>
                    <div class="photo-grid-4">
                        <div class="p-item">
                            <img src="images/hero.jpg" alt="美容鍼">
                            <span class="p5-label">美容鍼</span>
                        </div>
                        <div class="p-item">
                            <img src="images/kogao_kyosei.jpg" alt="小顔矯正">
                            <span class="p5-label">小顔矯正</span>
                        </div>
                        <div class="p-item">
                            <img src="images/kenkoukotsu.jpg" alt="美容整体">
                            <span class="p5-label">美容整体</span>
                        </div>
                        <div class="p-item">
                            <img src="images/small-face.jpg" alt="鍼治療">
                            <span class="p5-label">鍼治療</span>
                        </div>
                    </div>
                    <div class="solution-arrow">↓</div>
                    <div class="solution-desc">
                        4つの技術を組み合わせて<br>歪み、不調 の根本にアプローチ。
                    </div>
                    <div class="solution-final">
                        「マッサージいらずの身体」<br>へ導きます。
                    </div>
                </div>
            </div>
'''

HEADER = r'''<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>美容整体ReLUMI - 天王寺の美姿勢×自律神経ケアサロン</title>
    <link rel="stylesheet" href="css/style.css?v=5.6">
    <link rel="stylesheet" href="css/custom_swipe.css?v=5.6">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.css" />
</head>
<body>
    <div class="swiper mySwiper">
        <div class="swiper-wrapper">
'''

# Repairs common mojibake
def repair_text(text):
    replacements = [
        ('美容整佁E', '美容整体'),
        ('整佁E', '整体'),
        ('自律神絁E', '自律神経'),
        ('姿勢改喁E', '姿勢改善'),
        ('根本改喁E', '根本改善'),
        ('改善プラめE', '改善プラン'),
        ('治癁E', '治療'),
        ('天王寺駁E', '天王寺駅'),
        ('初回限宁E', '初回限定'),
        ('ご安忁E', 'ご安心'),
        ('完亁E', '完了'),
        ('ご希めE', 'ご希望'),
        ('選抁E', '選択'),
        ('ご記E', 'ご記入'),
        ('E劁E', '入力'),
        ('体騁E', '体験'),
        ('持E', '持続'),
        ('渁E', '清潔'),
        ('意E', '意味'),
        ('EE', '！！'),
        ('冁E', '円'),
        ('刁E', '分'),
        ('晁E', '時'),
        ('年閁E', '年中無休'),
        ('1丁E', '1万'),
        ('E', '！'), 
        ('めE', 'ます'), 
        ('ぁE', 'い'),
        ('ÁE', '×'),
    ]
    for k, v in replacements:
        text = text.replace(k, v)
    return text

def merge_and_repair():
    try:
        with open('index_backup.html', 'r', encoding='utf-8') as f:
            backup_content = f.read()
    except Exception as e:
        print(f"Error reading backup: {e}")
        return

    # Find start of Page 6
    # Look for <!-- Page 6... or <div class="swiper-slide page-6">
    # Backup file had: <!-- Page 6: ！vidence (Body) --> at line 243 in view_file (Step 1049 - WAIT that was index.html)
    # Let's check backup view_file output from Step 1080? No, that was 750-792.
    # Step 1093 view result (Wait, I haven't seen the result of 1093 yet, it is concurrent)
    
    # I will assume "page-6" class exists.
    split_marker = 'class="swiper-slide page-6"'
    parts = backup_content.split(split_marker)
    
    if len(parts) < 2:
        print("Could not find page-6 marker. Trying 'page-6' substring.")
        idx = backup_content.find('page-6')
        if idx == -1:
            print("Could not find Page 6. Aborting merge.")
            return
        # Find the start of that swiper slide div
        # Search backwards for <div class="swiper-slide"
        start_div = backup_content.rfind('<div class="swiper-slide', 0, idx)
        if start_div == -1:
            print("Could not find start of Page 6 div.")
            return
        
        # Everything after start_div is P6+
        p6_plus_content = backup_content[start_div:]
    else:
        # Re-add the marker and the wrapper
        p6_plus_content = '<div ' + split_marker + parts[1]

    # Repair P6+
    p6_repaired = repair_text(p6_plus_content)
    
    # Combine
    full_content = HEADER + PAGES_1_5 + "\n" + p6_repaired
    
    # Write
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(full_content)
    
    print("Successfully merged Clean P1-5 and Repaired P6-25.")

if __name__ == '__main__':
    merge_and_repair()
