#!/usr/bin/env bash
set -euo pipefail
ROOT="D:/Temp/newyear_2027"
CHROME="/c/Program Files/Google/Chrome/Application/chrome.exe"
mkdir -p "${ROOT}/shots"

run_case() {
  local budget="$1" query="$2" out summary
  out="$("$CHROME" --headless=new --disable-gpu --hide-scrollbars \
    --user-data-dir="${ROOT}/.chrome" --autoplay-policy=no-user-gesture-required \
    --window-size=390,844 \
    --virtual-time-budget="${budget}" --dump-dom "file:///${ROOT}/index.html?${query}" \
    2>"${ROOT}/shots/chrome.log")"
  summary="$(echo "$out" | grep -o '<title>SELFTEST[^<]*' | sed 's/<title>//' | head -1 || true)"
  echo "[${query}] ${summary:-NO SELFTEST TITLE}"
  if [ -z "$summary" ] || [ "${summary#SELFTEST PASS }" = "$summary" ]; then
    echo "---- detail ----"
    echo "$out" | grep -o '<pre id="selftest"[^>]*>[^<]*' | head -40 || true
    echo "---- console ----"
    grep -E 'Uncaught|CONSOLE.*ERROR|ERROR' "${ROOT}/shots/chrome.log" | head -10 || true
    exit 1
  fi
  if grep -qE 'Uncaught' "${ROOT}/shots/chrome.log"; then
    echo "CONSOLE ERRORS:"; grep -E 'Uncaught' "${ROOT}/shots/chrome.log"; exit 1
  fi
}

for c in \
  "10000|selftest=1&reduce=1" \
  "1500|selftest=1&reduce=1&demo=show&now=2026-12-31T23:59:50%2B08:00" \
  "8000|selftest=1&reduce=1&demo=finale&now=2027-01-01T00:00:30%2B08:00" \
  "1500|selftest=1&reduce=1&demo=card&now=2027-01-01T00:00:30%2B08:00" \
  "5500|selftest=1&reduce=1&demo=boss&now=2026-12-31T23:59:50%2B08:00" \
  ; do
  run_case "${c%%|*}" "${c#*|}"
done
echo "ALL SELFTESTS PASSED"
