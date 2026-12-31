"""Extract text, headings, links and title from downloaded Framer pages.

Usage: python3 -I extract_live.py <pages_dir> <out_json>
Download pages first with fetch_live.sh.
"""
import json, os, re, sys
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "svg", "template"}
BLOCK = {"p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "br", "section", "a", "span", "td", "th"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.lines, self.cur = [], []
        self.heads, self.links, self.title = [], [], ""
        self.htag, self.hbuf = None, []
        self.in_title = False
        self.a_href, self.a_buf = None, []
        self.meta = {}
        self.jsonld, self.in_ld, self.ld_buf = [], False, []

    def flush(self):
        t = re.sub(r"\s+", " ", "".join(self.cur)).strip()
        if t:
            self.lines.append(t)
        self.cur = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "script" and a.get("type") == "application/ld+json":
            self.in_ld = True
            self.ld_buf = []
        if tag in SKIP:
            self.skip += 1
            return
        if tag == "title":
            self.in_title = True
        if tag == "meta" and a.get("name") in ("description",):
            self.meta["description"] = a.get("content", "")
        if tag in BLOCK:
            self.flush()
        if re.fullmatch(r"h[1-6]", tag):
            self.htag, self.hbuf = tag, []
        if tag == "a":
            self.a_href, self.a_buf = a.get("href"), []

    def handle_endtag(self, tag):
        if tag == "script" and self.in_ld:
            self.in_ld = False
            self.jsonld.append("".join(self.ld_buf))
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if tag == "title":
            self.in_title = False
        if tag == self.htag:
            t = re.sub(r"\s+", " ", "".join(self.hbuf)).strip()
            if t:
                self.heads.append([tag, t])
            self.htag = None
        if tag == "a" and self.a_href is not None:
            self.links.append([self.a_href, re.sub(r"\s+", " ", "".join(self.a_buf)).strip()])
            self.a_href = None
        if tag in BLOCK:
            self.flush()

    def handle_data(self, d):
        if self.in_ld:
            self.ld_buf.append(d)
        if self.skip:
            return
        if self.in_title:
            self.title += d
            return
        self.cur.append(d)
        if self.htag:
            self.hbuf.append(d)
        if self.a_href is not None:
            self.a_buf.append(d)


def dedupe(seq):
    seen, out = set(), []
    for x in seq:
        k = json.dumps(x)
        if k not in seen:
            seen.add(k)
            out.append(x)
    return out


def main(pages, out):
    res = {}
    for fn in sorted(os.listdir(pages)):
        if not fn.endswith(".html"):
            continue
        path = fn[:-5].replace("__", "/")
        path = "/" if path == "/index" else path
        p = P()
        with open(os.path.join(pages, fn), encoding="utf-8", errors="replace") as f:
            p.feed(f.read())
        p.flush()
        lines = []
        for l in p.lines:  # drop exact repeats from breakpoint variants
            if l not in lines:
                lines.append(l)
        res[path] = {
            "title": p.title.strip(),
            "description": p.meta.get("description", ""),
            "headings": dedupe(p.heads),
            "links": dedupe(p.links),
            "text": "\n".join(lines),
            "jsonld_count": len(p.jsonld),
        }
    json.dump(res, open(out, "w"), indent=1)
    print(len(res), "pages ->", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
