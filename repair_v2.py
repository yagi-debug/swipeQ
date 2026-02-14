
import re

def repair_v2(file_path='index.html'):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replacements based on patterns observed in Step 1106
    # Note: The '！' sequence might be dependent on encoding interpretation.
    # In UTF-8 it might be \ufffd! or similar.
    # We will try to match the surrounding context patterns.
    
    replacements = [
        # Explicit Phrases
        ('顔！', '顔の'),
        ('スチ！リ', 'スッキリ'),
        ('小顁！', '小顔'),
        ('継続施衁！', '継続施術'),
        ('！', '〜'), # Likely tilde
        ('整ぁ！', '整う'), 
        ('記！', '記憶'), 
        ('戻ってしまぁ！', '戻ってしまい'),
        ('手に入ります、！', '手に入ります。'),
        ('受けてみたいけど', '受けてみたいけど'), # No change?
        ('ハードル高いかも…、！', 'ハードル高いかも…。'),
        ('一般皁！', '一般的な'),
        ('エスチ！', 'エステの'), # or エステ?
        ('エスチ！', 'エステ'),
        ('1囁！', '1回'),
        ('1.5、！丁！', '1.5万円'), # Maybe?
        ('高額！・', '高額・・'),
        ('ありまぁ！', 'あります！'),
        ('選ばれ続ける', '選ばれ続ける'),
        ('趁！', '超！'), 
        ('通いめ！ぁ！', '通いやすい'), # Guess
        ('本格皁！', '本格的な'),
        ('責任を持って施術を拁！', '責任を持って施術を行い'), 
        ('一分し', '一掃し'),
        ('忁！よい', '心地よい'),
        ('絁！合わせる', '組み合わせる'),
        ('シルエチ！', 'シルエット'),
        ('美しぁ！チ！イン', '美しくデザイン'),
        ('忙しぁ！', '忙しい'), 
        ('即効性、！', '即効性」'),
        ('！慢です、！', '自慢です。'),
        ('リセチ！', 'リセット'),
        ('軽ぁ！', '軽さ'), 
        ('実感ぁ！だけます', '実感いただけます'),
        
        # Generic Particles (Risky but necessary)
        ('、！', '。'), 
        ('ぁ！', 'い'),
        ('め！', 'ます'), 
        ('', ''), # Garbage removal
        ('！', 'の'), # High frequency 'no'
        ('！', ''), # Garbage exclamation removal if standalone? No, strictly contextual above is better.
    ]

    for k, v in replacements:
        content = content.replace(k, v)
        
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    repair_v2()
