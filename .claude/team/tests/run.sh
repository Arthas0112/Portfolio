#!/usr/bin/env bash
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
DIR="$(cd "$(dirname "$0")" && pwd)"
export TEST_OUT="${1:-/tmp/portfolio-tests}"
PORT="${PORT:-8080}"
export TEST_URL="http://localhost:$PORT/"
SUITE="${2:-all}"
mkdir -p "$TEST_OUT"
cd "$ROOT" && python3 -m http.server "$PORT" >/dev/null 2>&1 &
SRV=$!
trap 'kill $SRV 2>/dev/null' EXIT
for i in $(seq 1 30); do curl -s -o /dev/null "$TEST_URL" && break; sleep 0.3; done
run(){ echo "== $1"; timeout 300 python3 "$DIR/$1" "${@:2}" > "$TEST_OUT/${1%.py}${2:+-$2}.log" 2>&1; echo "   -> $([ $? -eq 0 ] && echo OK || echo ECHEC) ($TEST_OUT/${1%.py}${2:+-$2}.log)"; }
case "$SUITE" in
  rapide) run fps.py; run touch.py ;;
  all) run desk.py; run mob.py port; run mob.py land; run touch.py; run opt.py; run arr.py 1280 720 0 desk; run fps.py ;;
  *) run "$SUITE" ;;
esac
if [ "$SUITE" = all ] && command -v npx >/dev/null; then
  echo "== lighthouse"
  npx -y lighthouse@13 "$TEST_URL" --quiet --chrome-path=/usr/bin/google-chrome --chrome-flags="--headless=new --no-sandbox" --form-factor=mobile --output=json --output-path="$TEST_OUT/lighthouse.json" >/dev/null 2>&1 \
    && python3 -c "import json;d=json.load(open('$TEST_OUT/lighthouse.json'));print('   ',{k:round(v['score']*100) for k,v in d['categories'].items()})" \
    || echo "   lighthouse indisponible"
fi
echo "Captures et journaux : $TEST_OUT"
