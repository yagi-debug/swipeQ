
import os
import re

def reconstruct_index():
    # 1. Header
    header = """<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>美容整体ReLUMI - 天王寺の美姿勢×自律神経ケアサロン</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.css" />
    <link rel="stylesheet" href="css/custom_swipe.css?v=Correction04">
    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-709ZJCF1RT"></script>
    <script>
        window.dataLayer = window.dataLayer || [];
        function gtag() { dataLayer.push(arguments); }
        gtag('js', new Date());
        gtag('config', 'G-709ZJCF1RT');
    </script>
</head>
<body>
    <div class="swiper mySwiper">
        <div class="swiper-wrapper">
"""

    # 2. Pages 1-5 (Safe content)
    pages_1_5 = r"""            <!-- Page 1: Main Visual -->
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
"""

    # 3. Pages 6-25 (Standard Evidence, Flow, etc.)
    pages_6_25 = """            <!-- Page 6: Evidence (Shoulder) -->
            <div class="swiper-slide page-6">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="evidence-header">
                        ＼ こんなにも変わる！！ ／<br>ReLUMI に通うお客様の<br>ビフォー / アフター
                    </div>
                    <div class="ba-container">
                        <div class="ba-item">
                            <img src="images/before-after/case1_shoulder.jpg" alt="Shoulder BA" class="main-ba-img">
                            <div class="ba-overlay-text">Before / After</div>
                        </div>
                    </div>
                    <div class="evidence-desc">
                        猫背・巻き肩 が解消し<br>
                        <span class="highlight-pink">見た目 -3kg の印象へ。</span>
                    </div>
                </div>
            </div>

            <!-- Page 7: Evidence (Face) -->
            <div class="swiper-slide page-7">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="evidence-header">
                        ＼ こんなにも変わる！！ ／<br>ReLUMI に通うお客様の<br>ビフォー / アフター
                    </div>
                    <div class="face-ba-container">
                        <img src="images/small-face.jpg" alt="Face BA" class="main-ba-img">
                        <div class="ba-overlay-text">Before / After</div>
                    </div>
                    <div class="evidence-desc">
                        顔の歪み・むくみ を整えて<br>
                        <span class="highlight-pink">スッキリ小顔に！！</span>
                    </div>
                </div>
            </div>

            <!-- Page 8: Education -->
            <div class="swiper-slide page-8">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <h2 class="edu-header">継続施術で<br>もっと整う！！ もう戻らない！！</h2>
                    <div class="edu-sub">継続して施術を行うと・・・</div>
                    <div class="edu-diagram">
                        <div class="brain-memory-box">
                            脳が「正しい姿勢」を記憶！<br>一生モノの美姿勢へ！！
                        </div>
                    </div>
                    <div class="edu-text">
                        長年の<strong>「姿勢の癖」や「骨の歪み」</strong>は、<br>
                        身体が形状を記憶しているため、<br>
                        1度の施術だけでは、徐々に元の状態に戻ってしまいます。
                    </div>
                    <div class="edu-bottom">
                        まずは3ヶ月、<br>
                        脳と身体に<strong>「正しい位置」を定着させることで<br>
                        本当の意味での「マッサージいらずの身体」</strong><br>
                        が手に入ります。
                    </div>
                </div>
            </div>

            <!-- Page 9: Anxiety -->
            <div class="swiper-slide page-9">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="triangle-down-bubble">でも</div>
                    <div class="handwriting-text">本格的な矯正、受けてみたいけど</div>
                    <div class="anxiety-bubble-large">
                        「続けるのって<br>結構ハードル高いかも…。」
                    </div>
                    <div class="black-box-compare">
                        一般的な美容整体やエステの相場は<br>
                        1回 1.5万円〜2万円 と<br>
                        かなり高額… ・ ・
                    </div>
                    <div class="next-pull">
                        ReLUMI（リルミ）は<br>
                        選ばれ続ける理由 があります！
                    </div>
                </div>
            </div>

            <!-- Page 10: Reason 1 (Price) -->
            <div class="swiper-slide page-10">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="reason-header">
                        ＼ リピート率 90%超！！ ／<br>ReLUMI が選ばれ続ける理由
                    </div>
                    <div class="point-badge">POINT 1</div>
                    <h3 class="reason-title">本格的な矯正 が<br>通いやすい価格 で受けられる！！</h3>
                    <div class="compare-title">相場と比べてもこんなにお得！！</div>
                    <div class="compare-chart">
                        <div class="compare-left">
                            美容整体・エステの相場<br>15,000円〜 / 回
                        </div>
                        <div class="compare-right">
                            ReLUMI<br>(回数券利用時)<br>
                            <span style="color:red; font-size:1.5em; font-weight:bold;">8,800</span> 円〜 / 回
                        </div>
                    </div>
                    <div class="reason-desc">
                        ReLUMIでは「本気で改善したい」方を応援するため、<br>
                        お得な回数券・会員制度 をご用意。<br>
                        相場の価格で、本格的な<br>全身美容整体を受け続けられます。
                    </div>
                </div>
            </div>

            <!-- Page 11: Reason 2 (Technique) -->
            <div class="swiper-slide page-11">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="point-badge">POINT 2</div>
                    <h3 class="reason-title">痛みなし！国家資格保有者による<br>ソフトな骨格矯正</h3>
                    <div class="orange-box">
                        解剖学を熟知した<strong>「国家資格保有者」が<br>責任を持って施術を行い、</strong><br>
                        整体にありがちな「ボキボキ」や<br>「痛み」を一掃し、<br>
                        思わず眠ってしまうほど心地よい手技で<br>
                        骨のキワまで深くアプローチし、根本から整えます。
                    </div>
                    <img src="images/concept.jpg" alt="Technique" class="reason-img">
                </div>
            </div>

            <!-- Page 12: Reason 3 (Menu) -->
            <div class="swiper-slide page-12">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="point-badge">POINT 3</div>
                    <h3 class="reason-title">整体 骨盤 小顔を組み合わせた<br>あなただけのオーダーメイド施術</h3>
                    <div class="orange-box">
                        その日の身体の状態に合わせて<br>
                        4つの技術を組み合わせる独自メソッド。<br>
                        ただ身体を整えるだけでなく、<br>
                        <strong>「小顔」「美脚」「くびれ」といった</strong><br>
                        美容効果まで同時にアプローチ。<br>
                        不調を取り除きながら、<br>
                        全身のシルエットを美しくデザインします。
                    </div>
                    <div class="menu-icons-row">
                        <span>整体</span><span>骨盤</span><span>小顔</span>
                    </div>
                </div>
            </div>

            <!-- Page 13: Reason 4 (Immediate) -->
            <div class="swiper-slide page-13">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="point-badge">POINT 4</div>
                    <h3 class="reason-title">短時間 で 全身スッキリ！！<br>忙しいあなたに最適</h3>
                    <div class="catch-on-photo">たった1回でこの変化！！</div>
                    <div class="ba-container">
                        <div class="ba-item"><img src="images/before-after/case1_shoulder.jpg" alt="Before"></div>
                        <div class="green-arrow">Short Time</div>
                        <div class="ba-item"><img src="images/before-after/case1_shoulder.jpg" alt="After" style="filter:brightness(1.1)"></div>
                    </div>
                    <div class="orange-box">
                        仕事や家事で忙しい毎日でも大丈夫。<br>
                        ReLUMIの技術は<strong>「即効性」</strong>が自慢です。<br>
                        ダラダラ時間をかけるのではなく、<br>
                        短時間で骨格の歪みをリセット。<br>
                        施術を受けたその日から、<br>
                        身体の軽さと 見た目の変化 を実感いただけます。
                    </div>
                </div>
            </div>

            <!-- Page 14: Review 1 -->
            <div class="swiper-slide page-14">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="review-laurel">
                        <span>リピート率 90% 超</span>
                        <span>Google評価 4.8 点</span>
                        <span>口コミ数 100 件以上</span>
                    </div>
                    <div class="review-lead">ReLUMI（リルミ）はこれまでに<br>たくさんの感動の声 をいただいています。</div>
                    <div class="review-box">
                        <div class="stars">★★★★★</div>
                        <div class="review-title">「マッサージ卒業できました！！」</div>
                        <div class="review-body">
                            長年マッサージに通っても治らなかった肩こりが、<br>
                            姿勢を整えただけで嘘のように軽くなりました。<br>
                            「もっと早く来ればよかった！」<br>
                            周りからも「痩せた？」と聞かれて大満足です。
                        </div>
                        <div class="review-name">30代女性 / 会社員 様</div>
                    </div>
                </div>
            </div>

            <!-- Page 15: Review 2 -->
            <div class="swiper-slide page-15">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="review-laurel-simple">
                        リピート率 90% 超 / Google評価 4.8 点
                    </div>
                    <div class="review-lead">お試しでも効果歴然！！<br>「写真写りが劇的に変わりました」</div>
                    <div class="review-box">
                        <div class="stars">★★★★★</div>
                        <div class="review-title">「大事な予定の前に駆け込みました！！」</div>
                        <div class="review-body">
                            初めての美容整体でしたが、1回で顔のむくみが取れて<br>
                            フェイスラインがくっきり！！<br>
                            友人の結婚式の写真写りが全然違って感動しました✨<br>
                            痛みもなく、寝てしまうほど気持ちよかったです。
                        </div>
                        <div class="review-name">20代女性 Aさん / イベント前利用</div>
                    </div>
                </div>
            </div>

            <!-- Page 16: Review 3 -->
            <div class="swiper-slide page-16">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="review-laurel-simple">
                        リピート率 90% 超 / Google評価 4.8 点
                    </div>
                    <div class="review-lead">
                        ReLUMI（リルミ）はこれまでに<br>たくさんの感動の声 をいただいています。
                    </div>
                    <div class="review-box">
                        <div class="stars">★★★★★</div>
                        <div class="review-title">
                            「疲れた体が芯から癒やされました」
                        </div>
                        <div class="review-body">
                            デスクワークで首も肩もガチガチでしたが、<br>
                            丁寧な説明と施術で身体が驚くほど軽くなりました。<br>
                            ただ揉むだけでなく、原因をしっかり治してくれるので<br>
                            「ここなら任せられる」と感じました。
                        </div>
                        <div class="review-name">40代女性 Mさん / デスクワーク</div>
                    </div>
                </div>
            </div>

            <!-- Page 17: Atmosphere -->
            <div class="swiper-slide page-17">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="atmosphere-header">
                        「整体院」とは思えない<br>清潔感あふれる 癒やしの空間
                    </div>
                    <div class="gold-bar-simple">
                        心も身体もリラックスしてお過ごしください
                    </div>
                    <div class="atmosphere-photo-container">
                        <img src="images/hero2.jpg" alt="Atmosphere">
                        <div class="overlay-text-centered">
                            周りを気にせず<br>ゆったりくつろげる<br>あなただけの時間
                        </div>
                    </div>
                </div>
            </div>

            <!-- Page 18: Anxiety Release -->
            <div class="swiper-slide page-18">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="triangle-down-bubble">でも！！</div>
                    <div class="anxiety-grid">
                        <div class="jagged-bubble">「ボキボキされそうで怖いかも…。」</div>
                        <div class="jagged-bubble">「本当に1回で効果があるの？？」</div>
                        <div class="jagged-bubble">「着替えとか準備が面倒だな…。」</div>
                    </div>
                    <div class="relief-text-large">
                         という方も<br><span class="text-gold-shadow">ご安心ください！！</span>
                    </div>
                </div>
            </div>

            <!-- Page 19: Offer -->
            <div class="swiper-slide page-19">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="offer-sub">
                        街中のマッサージ店と <span style="color:#d9534f;">同じ価格</span> で、<br>
                        <span style="border-bottom: 2px solid #d9534f;">国家資格保有者監修の本格矯正</span> が受けられます。
                    </div>
                    <div class="feature-3-col">
                        <div>カウンセリング<br>「原因を特定」</div>
                        <div>全身・骨盤矯正<br>「歪みをリセット」</div>
                        <div>美容整体・持続<br>「再発防止ケア」</div>
                    </div>
                    <div class="ticket-box">
                        <div class="ticket-title">初回限定の体験コース</div>
                        <div class="ticket-tags">全身整体 骨盤矯正 姿勢分析</div>
                        <div class="ticket-note">全部受けられて 初回限定価格</div>
                        <div class="ticket-time">所要時間 60分 (目安)</div>
                        <div class="ticket-price">3,300円</div>
                    </div>
                </div>
            </div>

            <!-- Page 20: Flow 1 -->
            <div class="swiper-slide page-20">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="flow-bar">施術の流れ</div>
                    <div class="flow-step-num"><span class="step-circle">01</span>カウンセリング・姿勢分析</div>
                    <img src="images/counseling_new.jpg" alt="Counseling" class="flow-img">
                    <div class="flow-text">
                        ご来店後、シートにご記入いただき、<br>
                        現在のお悩み（痛みや体型の気になる点）を<br>
                        詳しくヒアリングいたします。<br>
                        さらに、鏡の前での姿勢チェック や 可動域検査 で<br>
                        ご自身では気づかない<strong>「歪みの原因」</strong>を特定し、<br>
                        あなただけの改善プランをご説明します。
                    </div>
                    <div class="flow-nav">
                        <span class="active">01 カウンセリング</span> ▶ 02 ▶ 03
                    </div>
                </div>
            </div>

            <!-- Page 21: Flow 2 -->
            <div class="swiper-slide page-21">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="flow-bar">施術の流れ</div>
                    <div class="flow-step-num"><span class="step-circle">02</span>全身整体・骨盤矯正</div>
                    <img src="images/flow_treatment_new.jpg" alt="Treatment" class="flow-img">
                    <div class="flow-text">
                        不調の原因である「骨盤の歪み」や<br>
                        深層の「筋肉の癒着」にアプローチします。<br>
                        ReLUMI独自の<strong>「骨膜リリース」</strong>で深部まで緩め、<br>
                        ボキボキしない 心地よい手技 で<br>
                        全身のバランスを正しい位置へ整えていきます。
                    </div>
                    <div class="flow-nav">
                        01 ▶ <span class="active">02 施術</span> ▶ 03
                    </div>
                </div>
            </div>

            <!-- Page 22: Flow 3 -->
            <div class="swiper-slide page-22">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="flow-bar">施術の流れ</div>
                    <div class="flow-step-num"><span class="step-circle">03</span>効果確認・セルフケア・持続</div>
                    <img src="images/aftercare.jpg" alt="Aftercare" class="flow-img">
                    <div class="flow-text">
                        施術後、鏡や写真でビフォーアフターを確認。<br>
                        「背中が伸びた！」「顔が小さい！」<br>
                        という身体の変化を実感していただきます。<br>
                        さらに、整った状態を長くキープするための<br>
                        簡単なセルフケア（ストレッチ等）を<br>
                        プロが丁寧にアドバイスします。
                    </div>
                    <div class="flow-nav">
                        01 ▶ 02 ▶ <span class="active">03 確認・持続</span>
                    </div>
                </div>
            </div>

            <!-- Page 23: Reservation 1 -->
            <div class="swiper-slide page-23">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="reservation-bar">
                        予約は たったの <span style="background:#ffcc00; color:#333; padding:0 5px;">60秒</span> で完了します
                    </div>
                    <div class="step-box">
                        <div class="step-head">STEP 1</div>
                        <div class="step-desc">
                            ご希望の <strong>日時</strong> を選択<br>
                            <span style="font-size:0.8rem">＼ 空き状況がすぐわかります◎ ／</span>
                        </div>
                    </div>
                    <div class="step-arrow">▼</div>
                    <div class="step-box">
                        <div class="step-head">STEP 2</div>
                        <div class="step-desc">
                            簡単な <strong>お客様情報</strong> をご入力<br>
                            <span style="font-size:0.8rem">＼ お名前・連絡先など ／</span>
                        </div>
                    </div>
                    <div class="step-arrow">▼</div>
                    <div class="step-box">
                        <div class="step-head">STEP 3</div>
                        <div class="step-desc">
                            予約確定！！<br>
                            <span style="font-size:0.8rem">＼ 当日は手ぶらでお越しください ／</span>
                        </div>
                    </div>
                    <div class="urgent-text">
                        初回コースのご予約はこちら<br>
                        <span style="color:#d32f2f; font-weight:bold;">残り枠わずか！お急ぎください</span>
                    </div>
                </div>
            </div>

            <!-- Page 24: Final Offer -->
            <div class="swiper-slide page-24">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <div class="gold-bg-bar">今だけの特別価格で！！</div>
                    <div class="final-sub">
                        ReLUMI（リルミ）の美容整体をおトクに体験<br>
                        <span style="color:#d9534f; font-size:1.2em; font-weight:bold;">当WEBサイト限定特典</span>
                    </div>
                    <div class="final-ticket">
                        <span style="background:#fff; color:#66cc66; padding:2px 5px;">初回限定</span> 全身整体・姿勢矯正コース 等
                    </div>
                    <div class="final-price-area">
                        <div class="price-old">通常価格 15,400円 →</div>
                        <div class="price-new">3,300円</div>
                        <div class="price-tax">(税込)</div>
                    </div>
                    <div class="final-link">
                        <p>▼ ▼ ▼</p>
                        <div class="final-btn-shiny">特別価格で今すぐ予約する</div>
                    </div>
                </div>
            </div>

            <!-- Page 25: FAQ -->
            <div class="swiper-slide page-25">
                <div class="slide-background" style="background: #f5f5f5;"></div>
                <div class="slide-content">
                    <h2 class="qa-header">よくある質問</h2>
                    <div class="qa-item">
                        <div class="q-box">【Q1】施術は痛くないですか？？</div>
                        <div class="a-box">
                            A. 痛みはほとんどありません。<br>
                            ReLUMIの施術は、バキバキ・ボキボキしないソフトな矯正です。<br>
                            筋肉の深層（骨膜）にじっくりアプローチするため、「痛い」というよりは<strong>「イタ気持ちいい」</strong>感覚で、施術中に眠ってしまう方も多いです。
                        </div>
                    </div>
                    <div class="qa-item">
                        <div class="q-box">【Q2】何回くらい通うと効果が出ますか？？</div>
                        <div class="a-box">
                            A. 個人差はありますが、長年の姿勢の癖をリセットするため、最初は「週1回〜週に1回」のペースをお勧めしています。<br>
                            身体が良い状態を記憶してからは、「月1回」のメンテナンスでキープできるようになります。
                        </div>
                    </div>
                    <div class="qa-item">
                        <div class="q-box">【Q3】服装・メイクはそのままで大丈夫ですか？？</div>
                        <div class="a-box">
                            A. はい。そのままでお越しください。<br>
                            無料のお着替えをご用意しています。メイクもそのままでOKですが、小顔矯正でお化粧崩れが気になる場合は、パウダールームがございます。
                        </div>
                    </div>
                    <div class="company-info" style="margin-top: 40px; padding-bottom: 40px; font-size: 0.8rem; color: #666;">
                        <p>美容整体ReLUMI</p>
                        <p>大阪府大阪市阿倍野区阿倍野筋1-5-31 アポロビル7F</p>
                        <p>&copy; ReLUMI All Rights Reserved.</p>
                    </div>
                </div>
            </div>
"""

    # 4. Footer & Scripts
    footer_and_scripts = r"""        </div>
        <div class="swiper-pagination"></div>
    </div>
    
    <!-- Footer Button -->
    <a href="https://l.salons.jp/reservations/create?shopId=9f9d6fe1-f322-4a07-8e58-96545ea62701&menuId=RSV0015" target="_blank" class="fixed-footer-btn">
        <div class="btn-shine"></div>
        <div class="footer-sub-text">スマホで1分！予約完了！</div>
        <div class="footer-main-text">今すぐ予約する <span class="footer-arrow">→</span></div>
        <div class="footer-price-small">初回限定<br>3,300円</div>
    </a>

    <script src="https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.js"></script>
    <script>
        var swiper = new Swiper(".mySwiper", {
            direction: "vertical",
            effect: "slide",
            pagination: { el: ".swiper-pagination", clickable: true },
            mousewheel: true,
            threshold: 10,
        });
    </script>
</body>
</html>
"""

    full_content = header + pages_1_5 + pages_6_25 + footer_and_scripts
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(full_content)
    
    print("Successfully reconstructed index.html using verified content and fixed script.")

if __name__ == '__main__':
    reconstruct_index()
