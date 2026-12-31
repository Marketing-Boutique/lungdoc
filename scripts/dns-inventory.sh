#!/usr/bin/env bash
# Public DNS inventory via Cloudflare DNS-over-HTTPS (dig not available on all hosts).
# Usage: scripts/dns-inventory.sh [domain]   -> prints "name type ttl data" lines
set -u
D="${1:-lungdoc.us}"
q() { curl -s -A 'Mozilla/5.0' -H 'accept: application/dns-json' \
  "https://cloudflare-dns.com/dns-query?name=$1&type=$2" |
  python3 -I -c 'import sys,json
d=json.load(sys.stdin)
for a in d.get("Answer",[]): print(a["name"],{1:"A",28:"AAAA",5:"CNAME",15:"MX",16:"TXT",2:"NS",257:"CAA",6:"SOA"}.get(a["type"],a["type"]),a["TTL"],a["data"])'; }
for t in A AAAA CNAME MX TXT NS CAA SOA; do q "$D" $t; done
for s in www pp mail webmail smtp imap pop autodiscover autoconfig ftp cpanel whm portal blog shop staging dev api _dmarc default._domainkey google._domainkey selector1._domainkey selector2._domainkey k1._domainkey s1._domainkey s2._domainkey mx._domainkey dkim._domainkey zoho._domainkey em._domainkey _domainconnect enterpriseenrollment enterpriseregistration lyncdiscover sip msoid _sip._tls _sipfederationtls._tcp _autodiscover._tcp; do
  for t in A AAAA CNAME TXT MX SRV; do q "$s.$D" $t; done
done | sort -u
