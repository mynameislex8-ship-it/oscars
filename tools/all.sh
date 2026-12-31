set -e
python3 tools/films.py
# order matters: loading the shared film lists rewrites the old Moods and Soon, so stage.py always runs last
python3 tools/movies.py >/dev/null; python3 tools/bold.py >/dev/null; python3 tools/picks.py >/dev/null; python3 tools/stage.py >/dev/null
grep -q 'class="mask\|id="mk"' home/mood.html && grep -q 'class="led"' home/soon.html && grep -q 'class="mq"' home/movies.html && grep -q 'class="tt"' home/bold3.html && grep -q 'My <strong>predictions' home/picks.html || { echo "AN OLD PAGE SLIPPED IN"; exit 1; }
python3 tools/build.py; python3 tools/app.py; python3 tools/site.py
