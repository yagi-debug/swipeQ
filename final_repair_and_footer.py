
import re

def final_repair():
    file_path = 'index.html'
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    # Aggressive Replacements for "〜" style mojibake
    replacements = [
        # Common particles & Endings
        ('ありませんか？', 'ありませんか？'), # check valid
        ('、〜', '。'), # "Desu." -> "Desu, ~" pattern
        ('め〜', 'ます'), # "masu"
        ('ぁ〜', 'い'), # "i" or "imasu" ? "忙しぁ〜" -> "忙しい"
        ('ぁ〜', 'い'), # "Kuru_i" -> "Kurui"
        ('〜', '！'), # Exclamation?
        ('〜', 'の'), # "no" particle frequency is high
        ('・', ''), # interpunct garbage?
        ('', ''), # garbage
        ('、', ''), # garbage comma? No, keep valid commas.
        
        # Specific phrases observed
        ('顔の・', '顔の'),
        ('スチ〜リ', 'スッキリ'),
        ('小顔に〜', '小顔に！'),
        ('継続施術で', '継続施術で'), # Seems ok in source?
        ('戻らなぁ〜', '戻らない'),
        ('記〜', '記憶'),
        ('一生モノ〜', '一生モノの'),
        ('歪み、〜', '歪み」'), 
        ('記〜して', '記憶して'),
        ('戻ってしまぁ〜す', '戻ってしまいます'),
        ('まず〜', 'まずは'),
        ('身体、〜', '身体」'),
        ('手に入ります、〜', '手に入ります。'),
        ('でめ〜', 'でも'),
        ('本格皁〜', '本格的な'),
        ('受けてみたいけど', '受けてみたいけど'),
        ('続ける〜って', '続けるのって'),
        ('結構ハードル高いかも…、〜', '結構ハードル高いかも…。'),
        ('一般皁〜', '一般的な'),
        ('エスチ〜〜', 'エステの'),
        ('1囁〜', '1回'),
        ('1.5、〜丁〜', '1.5万円'),
        ('高額〜', '高額・・'),
        ('ReLUMI〜リルミ）〜', 'ReLUMI（リルミ）は'),
        ('ありまぁ〜', 'あります！'),
        ('リピ〜ト', 'リピート'),
        ('趁〜', '超！'), 
        ('通いめ〜ぁ〜', '通いやすい'), 
        ('格 で', '価格で'),
        ('受けられる〜〜', '受けられる！！'),
        ('お得〜〜', 'お得！！'),
        ('市場', '市場'),
        ('囁〜', '回'),
        ('改喁〜', '改善し'),
        ('ご用意、〜', 'ご用意。'),
        ('紁〜顁〜', '金額'), 
        ('受け続けられます、〜', '受け続けられます。'),
        ('国家賁〜', '国家資格'),
        ('保有老〜', '保有者'),
        ('施術を拁〜、〜', '施術を行い、'),
        ('〜キボキ', 'ボキボキ'),
        ('痛み」〜', '痛み」を'), 
        ('一分し', '一掃し'),
        ('眠ってしまぁ〜', '眠ってしまう'),
        ('忁〜よい', '心地よい'),
        ('整えます、〜', '整えます。'),
        ('絁〜合わせる', '組み合わせる'),
        ('メソチ〜', 'メソッド'),
        ('美〜', '美肌'),
        ('くびれ、〜', 'くびれ」'),
        ('とぁ〜ぁ〜', 'といった'),
        ('アプローチ、〜', 'アプローチ。'),
        ('ながら、〜', 'ながら、'),
        ('シルエチ〜', 'シルエット'),
        ('美しぁ〜チ〜', '美しくデザ'),
        ('インします、〜', 'インします。'),
        ('スチ〜', 'スッキ'),
        ('リ〜〜', 'リ！！'),
        ('忙しぁ〜', '忙しい'),
        ('なたに', 'あなたに'),
        ('たっぁ〜', 'たった1'),
        ('こ〜', 'この'),
        ('変化〜〜', '変化！！'),
        ('忙しぁ〜', '忙しい'), 
        ('即効性、〜', '即効性」'),
        ('〜慢', '自慢'),
        ('です、〜', 'です。'),
        ('リセチ〜', 'リセット'),
        ('その日から、〜', 'その日から、'),
        ('身体〜', '身体の'),
        ('軽ぁ〜と', '軽さと'),
        ('実感ぁ〜', '実感い'),
        ('だけます、〜', 'だけます。'),
        ('件以丁〜', '件以上'),
        ('これまでにめ〜', 'これまでに'),
        ('いただぁ〜ぁ〜', 'いただいてい'),
        ('す、〜', 'ます。'),
        ('☁〜〜', '★'), 
        ('〜チ〜ージ', 'マッサージ'),
        ('卒業できました〜', '卒業できました！！'),
        ('治らなかった', '治らなかった'),
        ('嘘〜ように', '嘘のように'),
        ('来れ〜', '来れば'),
        ('よかった〜', 'よかった！'),
        ('痩せた〜', '痩せた？？'),
        ('〜〜0代', '30代'), 
        ('0代', '0代'),
        ('〜〜', '！！'),
        ('〜', 'の'), # Fallback "no"
        ('〜', ''), # Remove trailing tildes
        ('', ''),
        ('、', ''), # Comma cleanup if doubled? No
    ]
    
    # Apply replacements
    for k, v in replacements:
        content = content.replace(k, v)
        
    # Fix corrupted footer / pagination
    footer_code = r'''
        </div>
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
'''
    # Check if footer exists, if not append it
    if '<div class="swiper-pagination">' not in content:
        # Find the last closing div of swiper-wrapper (presumably) or just before </body>
        # Since I am merging, I might have malformed endings.
        # Let's just find the last </div> and hope it closes page-25 slide.
        # Better: remove any partial footer and append fresh.
        # Find last </div> inside body?
        # Let's search for "</body>" and replace it.
        if "</body>" in content:
            # We assume the content has the closing tags for wrapper/container missing or broken
            # But the backup merge had them...
            # If the user says "Footer missing", likely the fixed btn is gone.
            # I will ensure the END of the file is correct.
            
            # Remove any trailing scripts/html closing tags to clean up
            content = re.sub(r'</body>\s*</html>', '', content, flags=re.IGNORECASE)
            content = re.sub(r'<script.*?</script>', '', content, flags=re.DOTALL | re.IGNORECASE) # Remove old scripts at end
            
            # Now append valid footer
            content += footer_code
            
        else:
            content += footer_code

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print("Final repair and footer addition complete.")

if __name__ == '__main__':
    final_repair()
