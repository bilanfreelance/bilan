#!/usr/bin/env python3
"""
Bilan Design — Ukrainian texts via DeepL.

  DEEPL_AUTH_KEY=... python3 tools/deepl_translate.py          # translate every English text that has no DeepL version yet
  DEEPL_AUTH_KEY=... python3 tools/deepl_translate.py --all    # re-translate everything

Collects the English text of every [data-i] element on every page (the same texts seo_i18n.py swaps for /uk/),
sends them to DeepL (HTML-aware, so <b>, <span class="ser"> etc. stay in place) and stores the result in
tools/uk_deepl.json as {english: ukrainian}. seo_i18n.py prefers these over the hand-written dictionaries.
Meta titles / descriptions are NOT touched: the Ukrainian ones are written for Ukrainian search queries.
"""
import json, os, re, sys, time, urllib.request, urllib.error, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'uk_deepl.json')
spec = importlib.util.spec_from_file_location('seo', os.path.join(HERE, 'seo_i18n.py')); seo = importlib.util.module_from_spec(spec); spec.loader.exec_module(seo)

CONTEXT = ('Website of Valentyn Bilan, a Ukrainian freelance web designer and developer. He builds websites, online stores and landing pages '
           'with bold design and motion, and automates small businesses with AI chatbots and workflows. Readers are business owners; '
           'tone is confident, friendly and plain, addressing the reader formally ("ви"). Keep brand and product names in Latin letters.')


def english_texts():
    texts = set()
    for f in seo.PAGES:
        p = os.path.join(seo.ROOT, f)
        if not os.path.exists(p): continue
        s = open(p, encoding='utf-8').read()
        rr = seo.code_ranges(s); seen = set()
        for m in re.finditer(r'<([a-zA-Z0-9]+)\b[^>]*?\sdata-i="([^"]+)"[^>]*>', s):
            if seo.in_ranges(m.start(), rr) or m.group(2) in seen: continue
            seen.add(m.group(2))
            a, b = seo.element_end(s, m.start(), m.group(1))
            if a is None: continue
            t = s[a:b].strip()
            if re.search(r'[A-Za-z]{2}', re.sub(r'<[^>]+>', '', t)): texts.add(t)
        for m in re.finditer(r'<(?:input|textarea)\b[^>]*data-ph="[^"]+"[^>]*placeholder="([^"]*)"', s):
            if m.group(1).strip(): texts.add('ph::' + m.group(1))
    return sorted(texts)


def deepl(batch, key):
    host = 'https://api-free.deepl.com' if key.endswith(':fx') else 'https://api.deepl.com'
    body = json.dumps({'text': [t[4:] if t.startswith('ph::') else t for t in batch], 'source_lang': 'EN', 'target_lang': 'UK',
                       'tag_handling': 'html', 'context': CONTEXT, 'preserve_formatting': True}).encode()
    req = urllib.request.Request(host + '/v2/translate', data=body, headers={'Authorization': 'DeepL-Auth-Key ' + key, 'Content-Type': 'application/json'})
    for attempt in range(5):
        try:
            return [x['text'] for x in json.load(urllib.request.urlopen(req, timeout=60))['translations']]
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < 4: time.sleep(3 * (attempt + 1)); continue
            sys.exit(f'DeepL error {e.code}: {e.read()[:300]!r}')


def main():
    key = os.environ.get('DEEPL_AUTH_KEY', '').strip()
    if not key: sys.exit('DEEPL_AUTH_KEY is not set')
    done = {} if '--all' in sys.argv else (json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {})
    todo = [t for t in english_texts() if t not in done]
    chars = sum(len(t) for t in todo)
    print(f'{len(todo)} texts, {chars} characters to translate')
    for i in range(0, len(todo), 40):
        batch = todo[i:i + 40]
        for en, uk in zip(batch, deepl(batch, key)):
            done[en] = uk
        json.dump(done, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
        print(f'  {min(i + 40, len(todo))}/{len(todo)}')
    print('saved', OUT)


if __name__ == '__main__':
    main()
