#!/usr/bin/env bash
# Tüm testleri çalıştırır. Gerekenler: python3, playwright (pip install playwright openpyxl && playwright install chromium), node.
# Uygulama localhost:8765'ten, sahte Firebase (mock) localhost:8790'dan sunulur. Gerçek veritabanına hiç dokunulmaz.
cd "$(dirname "$0")/.."
mkdir -p tests/out
python3 -m http.server 8765 >/dev/null 2>&1 & WEB=$!
node tests/mock-rtdb.js >/dev/null 2>&1 & MOCK=$!
trap 'kill $WEB $MOCK 2>/dev/null' EXIT
sleep 1.5
fail=0
for t in tests/t*.py; do
  echo "=== $t"
  out=$(python3 "$t" 2>&1); code=$?
  echo "$out" | tail -25
  if [ $code -ne 0 ] || echo "$out" | grep -q "Traceback"; then echo "!!! HATA: $t"; fail=1; fi
done
exit $fail
