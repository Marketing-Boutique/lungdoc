#!/usr/bin/env bash
# Fetch the staging sitemap and every page into a fresh dir (arg 1).
# Usage: scripts/onpage_fetch.sh /tmp/onpage-html
set -euo pipefail
OUT="${1:?output dir}"; mkdir -p "$OUT"
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
BASE=https://propitious-action-092959.framer.app
curl -s -A "$UA" "$BASE/sitemap.xml" -o "$OUT/sitemap.xml"
grep -o '<loc>[^<]*</loc>' "$OUT/sitemap.xml" | sed 's/<[^>]*>//g' > "$OUT/urls.txt"
i=0
while read -r u; do
  i=$((i+1)); f=$(printf '%03d' "$i").html
  curl -s -A "$UA" "$u" -o "$OUT/$f"; printf '%s\t%s\n' "$f" "$u"
done < "$OUT/urls.txt" > "$OUT/index.tsv"
wc -l "$OUT/index.tsv"
