#!/usr/bin/env python3
"""
Bilan Design — builds v2/game.html (retro maze mini game; logic in v2/game.js, markup in tools/game_block.html).

  python3 tools/make_game.py     # then tools/shared.py and tools/seo_i18n.py. Ukrainian texts: tools/uk_deepl.json
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', 'v2')
s = open(os.path.join(ROOT, 'privacy.html'), encoding='utf-8').read()
a = s.index('<div class="prog"'); b = s.index('<!-- shared:contact -->')
s = s[:a] + open(os.path.join(HERE, 'game_block.html'), encoding='utf-8').read() + s[b:]
s = re.sub(r'\n"pv\.[^\n]*', '', s)                          # privacy texts are not needed here
s = re.sub(r',(\s*\})', r'\1', s) if re.search(r'",\s*\};', s) else s
s = s.replace('</body>', '<script src="game.js?v=2" defer></script>\n</body>', 1)
open(os.path.join(ROOT, 'game.html'), 'w', encoding='utf-8').write(s)
print('game.html written')
