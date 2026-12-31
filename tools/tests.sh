cd "$(dirname "$0")/.."; mkdir -p tr; rm -f tr/t-*.txt tr/checked.txt
run(){ n=tr/t-$1-$2.txt; shift 2; timeout 170 node "$@" > $n 2>&1; echo "exit $?" >> $n; }
(run near 0 tools/near.js; run sheets 0 tools/sheets.js; run homelink 0 tools/homelink.js; run menuc 0 tools/menuc.js; run upd 0 tools/upd.js)& (run shelf 0 tools/shelf.js; run ident 0 tools/ident.js; run tapem 0 tools/tapem.js; run drp 0 tools/drp.js; run lookfor 0 tools/lookfor.js)& (run fchk 0 tools/fchk.js; run ges 01 tools/ges.js 0,1; run ges 234 tools/ges.js 2,3,4)& (run tick 0 tools/tick.js; run save 0 tools/save.js; run fav 0 tools/fav.js; run apt 0 tools/apt.js; run shop 0 tools/shop.js)& wait
# one line of truth: anything that failed, crashed or ran out of time stops the update
bad=0; for f in tr/t-*.txt; do if ! tail -1 $f | grep -q "^exit 0$" || grep -qE "^ *FAIL|[^0-9][1-9][0-9]* (with )?faults" $f; then bad=1; echo "NOT OK $f"; grep -E "FAIL|fault|Error" $f | head -5 | cut -c1-220; fi; done
[ $bad = 0 ] && { cat site/sw.js | md5sum > tr/checked.txt; echo "ALL CHECKS PASS"; } || { rm -f tr/checked.txt; echo "CHECKS FAILED"; exit 1; }
