# build everything, check that an update keeps what is saved, put it on the web address (branch main), then keep the workshop (branch source) in step
set -e
cd "$(dirname "$0")/.."; H=$PWD; R=${OSCARS_MAIN:-/home/user/oscars}; W=${OSCARS_SOURCE:-/home/user/oscars-source}; M="${1:-Update the app}

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JP23T1MZqbzS3t2yEBtBLD"
python3 tools/order.py; python3 tools/news.py; python3 tools/moods.py; bash tools/all.sh
# nothing goes out before every check of every earlier mistake has passed on exactly this build
# the pictures for Stories and the iPad pages may never get fewer by accident
n=$(ls site/stories | wc -l); m=$(ls "$R/stories" 2>/dev/null | wc -l); [ "$n" -ge "$m" ] || { echo "STOP: $n story pictures, live has $m"; exit 1; }; [ ! -d "$R/wide" ] || [ -d site/wide ] || { echo "STOP: the iPad and PC pages are missing"; exit 1; }
bash tools/tests.sh
bash "$H/tools/backup.sh"
cd "$R"; git pull -q --rebase; rm -rf films screens stories wide; cp -r "$H/site/." .; git add -A; git diff --cached --quiet && echo "nothing new on the web address" || { git commit -qm "$M"; git push -q origin main; git log --oneline -1; }
cd "$H"; if [ "$H" != "$W" ]; then git -C "$W" fetch -q origin source; git -C "$W" merge -q --ff-only origin/source; python3 tools/snapshot.py "$W"; fi
cd "$W"; git add -A; git diff --cached --quiet && echo "workshop unchanged" || { git commit -qm "$M"; git push -q origin source; echo "workshop kept"; }
