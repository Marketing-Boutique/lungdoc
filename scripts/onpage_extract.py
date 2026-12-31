"""Extract title, meta description, headings and images from fetched pages.
Usage: python3 -I scripts/onpage_extract.py <html_dir> <out.json>
<html_dir> is the output of scripts/onpage_fetch.sh (index.tsv + NNN.html)."""
import sys, json, os
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None; self.desc = None; self.heads = []; self.imgs = []
        self._in = None; self._buf = []; self._depth_skip = 0
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == 'title' and self.title is None:
            self._in = 'title'; self._buf = []
        elif tag == 'meta' and (a.get('name') or '').lower() == 'description' and self.desc is None:
            self.desc = a.get('content') or ''
        elif tag in ('h1', 'h2', 'h3') and self._in is None:
            self._in = tag; self._buf = []
        elif tag == 'img':
            self.imgs.append({'src': a.get('src') or '', 'alt': a.get('alt'),
                              'srcset': bool(a.get('srcset'))})
    def handle_endtag(self, tag):
        if self._in and tag == self._in:
            t = ' '.join(''.join(self._buf).split())
            if tag == 'title': self.title = t
            else: self.heads.append([tag, t])
            self._in = None
    def handle_data(self, d):
        if self._in: self._buf.append(d)

def main(d, out):
    rows = []
    for line in open(os.path.join(d, 'index.tsv')):
        f, url = line.rstrip('\n').split('\t')
        p = P(); p.feed(open(os.path.join(d, f), encoding='utf-8', errors='replace').read())
        path = url.replace('https://propitious-action-092959.framer.app', '') or '/'
        rows.append({'url': path, 'title': p.title or '', 'desc': p.desc or '',
                     'headings': p.heads, 'images': p.imgs})
    json.dump(rows, open(out, 'w'), indent=1, ensure_ascii=False)
    print(len(rows), 'pages')

main(*sys.argv[1:3])
