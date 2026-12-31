#!/usr/bin/env bash
# Download every URL in the staging sitemap into a fresh temp dir.
# Usage: bash fetch_live.sh  -> prints the dir; pages land in <dir>/pages/
set -euo pipefail
D=$(mktemp -d /tmp/recon-XXXX); cd "$D"
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
curl -s -A "$UA" https://propitious-action-092959.framer.app/sitemap.xml -o sitemap.xml
grep -o '<loc>[^<]*' sitemap.xml | sed 's/<loc>//' > urls.txt
mkdir pages; i=0
while read -r u; do
  f=$(echo "$u" | sed 's#https://[^/]*##; s#/$##; s#^$#/index#; s#/#__#g')
  curl -s -A "$UA" "$u" -o "pages/$f.html" & i=$((i+1)); [ $((i%10)) = 0 ] && wait
done < urls.txt; wait
echo "$D"
