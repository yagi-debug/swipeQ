
import re

def repair_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Context-aware replacements (Longer phrases first)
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
        
        # Suffixes/Particles
        ('冁E', '円'),
        ('刁E', '分'),
        ('晁E', '時'),
        ('年閁E', '年中無休'), # Fix broken
        ('1丁E', '1万'), # Likely
        ('E', '！'), 
        ('E', '（'),
        ('E', '）'),
        ('E', 'の'), # Often 'の' becomes this
        ('めE', 'ます'), # Sentence end
        ('ぁE', 'い'), # Very common
        ('ÁE', '×'),
        
        # Cleanup
        ('E', ''), # Remove stray E if not matched above? Risky.
    ]

    for k, v in replacements:
        content = content.replace(k, v)
    
    # Specific fix for "年閁E" if it failed
    content = content.replace('年閁E', '年中無休')

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    repair_file('index.html')
