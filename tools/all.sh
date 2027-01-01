set -e
python3 tools/films.py
# order matters: loading the shared film lists rewrites the old Moods and Soon, so stage.py always runs last
python3 tools/movies.py >/dev/null; M='class="scr aisles"'; python3 tools/bold.py >/dev/null; python3 tools/picks.py >/dev/null; python3 tools/stage.py >/dev/null
grep -q 'class="mask\|id="mk"' home/mood.html && grep -q 'class="pic5"' home/bold3.html && grep -q 'pg7 vote' home/ratings.html && grep -q "$M" home/movies.html && grep -q 'class="tt"' home/bold3.html && grep -q 'My <strong>predictions' home/picks.html || { echo "AN OLD PAGE SLIPPED IN"; exit 1; }
python3 tools/build.py; python3 tools/app.py; python3 tools/site.py
# the finished app itself is looked at, not only the parts: every screen must be the newest design
for d in app site; do grep -q 'class="mask\|id="mk"' $d/screens/moods.html && grep -q 'class="pic5"' $d/screens/home.html && grep -q 'pg7 vote' $d/screens/ratings.html && grep -q "$M" $d/screens/movies.html && grep -q 'class="tt"' $d/screens/home.html && grep -q 'My <strong>predictions' $d/screens/picks.html || { echo "AN OLD PAGE SLIPPED INTO $d"; exit 1; }; done
