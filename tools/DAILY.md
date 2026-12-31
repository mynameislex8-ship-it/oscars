# Daily check-up of the Oscars app

The workshop is the branch `source` of this repository; the web address serves the branch `main`. Work in a clone of `source` (e.g. `/home/user/oscars-source`), with a clone of `main` in `/home/user/oscars`.

1. Read `home/news.json` (what is already in the app) and the calendar `EV` in `tools/newhome.py` (month, day, end, Oscars, name).
2. Which calendar events are due, that is dated yesterday or earlier or today, of the kind nominations or ceremony, and not yet in `news.json`? Voting periods and the luncheon have no results. If none is due: change nothing, build nothing, stop.
3. For each due event search the web for the official result. Use the organisation's own page or a major trade paper (Variety, The Hollywood Reporter, Deadline, AP, BBC). At least two independent sources must agree. If the results are not out yet, or the sources do not agree, leave it out and try again next time. Never guess, never fill gaps from predictions.
4. Add one entry to `events` (format at the top of `tools/news.py`):
   - `event` exactly as in the calendar, `kind` `nominations` or `winners`, `date` of the day it happened, `source` one link.
   - `rows`: `[category, film, person or song]`. Film titles exactly as in `home/predictions.json`. Film awards only, no television.
   - The Oscars: category names exactly as in `home/predictions.json` (`Picture`, not `Best Picture`), all 24 categories, 10 nominees for Picture and 5 for the others; the person only in Director, the four acting categories and Original Song (song title in “quotes”).
   - Other shows: category names as the show writes them.
   - An event that moved or was cancelled: correct its date in `EV`.
   - Set `checked` to today.
5. `python3 tools/news.py` must say `news fine`. A `NOTE` about a film without a page is allowed: it is shown by name without a link. For an Oscar nominee it gets a drawn page by itself.
6. `python3 tools/scores.py` refreshes the ratings (Letterboxd, IMDb, Metacritic). Then `bash tools/ship.sh "Golden Globes winners"` builds, checks and updates the web address and this branch. Then `node tools/fchk.js` must report 0 faults. Node needs Playwright's Chromium.
7. The phone app and the design board are artifacts (slugs are in the task's text). Read the version with `get_artifact`, then `publish_files` with only the changed files: from `app/`: `index.html`, `screens/{home,movies,moods,picks,soon,odyssey,debut,film}.html`, `films/words-0.json` to `films/words-7.json` (new film pictures too, if there are any). From `out/board/`: `index.html`, `films/film.html`, `films/words-0.json` to `films/words-7.json`, and `films/pictures-*.json` only if a film was added. Never delete files, never touch the database: it holds the person's picks, scores and reviews.
8. Finish with one or two plain sentences: what came out and the biggest winners. No technical words.


The tapes on the Movies page show the expected nominations as stickers: when those numbers or the list of films change, run `python3 tools/spines.py` before `tools/all.sh`. A new film needs its own design in `tools/tapes.py`.
