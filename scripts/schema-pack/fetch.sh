#!/usr/bin/env bash
# Download staging sitemap + every page into $1 (default /tmp/schema-pack-dl).
set -euo pipefail
OUT="${1:-/tmp/schema-pack-dl}"
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
BASE='https://propitious-action-092959.framer.app'
mkdir -p "$OUT/pages"
curl -s -A "$UA" "$BASE/sitemap.xml" -o "$OUT/sitemap.xml"
grep -o '<loc>[^<]*</loc>' "$OUT/sitemap.xml" | sed 's#<loc>##;s#</loc>##' > "$OUT/urls.txt"
while read -r u; do
  p="${u#$BASE}"; p="${p#/}"; p="${p%/}"; f="${p//\//__}"; [ -z "$f" ] && f=index
  curl -s -A "$UA" "$u" -o "$OUT/pages/$f.html"
done < "$OUT/urls.txt"
wc -l "$OUT/urls.txt"
