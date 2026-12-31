# before a change goes out, keep today's starting point: branches backup-DATE (the app) and backup-DATE-workshop; the newest 3 days stay
set -e; R=${OSCARS_MAIN:-/home/user/oscars}; W=${OSCARS_SOURCE:-/home/user/oscars-source}; T=$(date -u +%F)
cd "$R" || exit 1; L=$(git ls-remote --heads origin 'backup-*' | sed "s#.*refs/heads/##" | sort || true)
if ! echo "$L" | grep -qx "backup-$T"; then
  git fetch -q origin main && git push -q origin "FETCH_HEAD:refs/heads/backup-$T" || { echo "FAULT no backup made"; exit 1; }
  git -C "$W" fetch -q origin source && git -C "$W" push -q origin "FETCH_HEAD:refs/heads/backup-$T-workshop" || { echo "FAULT no backup made"; exit 1; }
  echo "backup of today kept"
fi
for d in $( { echo "$L"; echo "backup-$T"; } | grep -oE '^backup-[0-9]{4}-[0-9]{2}-[0-9]{2}$' | sort -u | head -n -3); do git push -q origin --delete "$d" "$d-workshop"; echo "old $d removed"; done
