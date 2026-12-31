python3 tools/bold.py 2>&1 | grep -v "^{"
node tools/look.js home/bold3.html ca "index()" 0,560,1500 & node tools/look.js home/bold3.html ct "tapes(0)" 0,560,1200 & node tools/look.js home/bold3.html cu "tapes(3);setTimeout(()=>sh.querySelectorAll('.tp')[2].click(),200)" 0,400 & wait
python3 tools/mont.py m1 ca0 ca1 ca2; python3 tools/mont.py m2 ct0 ct1 ct2 cu0 cu1
