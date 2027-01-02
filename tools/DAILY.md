# Daily check-up of the Oscars app

The workshop is the branch `source` of this repository; the web address serves the branch `main`. Work in a clone of `source` (e.g. `/home/user/oscars-source`), with a clone of `main` in `/home/user/oscars`.

1. Read `home/news.json` (what is already in the app) and the calendar `EV` in `tools/newhome.py` (month, day, end, Oscars, name).
2. Which calendar events are due, that is dated yesterday or earlier or today, of the kind nominations or ceremony, and not yet in `news.json`? Voting periods and the luncheon have no results. If none is due, still do the part "Every day" below.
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
7. The phone app and the design board are artifacts (slugs are in the task's text). Read the version with `get_artifact`, then `publish_files` with only the changed files: from `app/`: `index.html`, `screens/{home,movies,moods,picks,ratings,odyssey,debut,film}.html`, `films/words-0.json` to `films/words-7.json` (new film pictures too, if there are any). From `out/board/`: `index.html`, `films/film.html`, `films/words-0.json` to `films/words-7.json`, and `films/pictures-*.json` only if a film was added. Never delete files, never touch the database: it holds the person's picks, scores and reviews.
8. Finish with one or two plain sentences: what came out and the biggest winners. No technical words.


The tapes on the Movies page show the expected nominations as stickers: when those numbers or the list of films change, run `python3 tools/spines.py` before `tools/all.sh`. A new film needs its own design in `tools/tapes.py`.

## Every day (also when no event is due)

A. Ceremony day: if today (Brasilia time) is the day of a ceremony in `EV`, send a notification from the app with `tools/bell/send.js`: name and start time from `TIME` in `tools/newhome.py` ("Golden Globes tonight, 9:30 PM Brasília time"). Check the start time by search a few days before and correct `TIME` and `EV`. BAFTA's time was not confirmed on December 31, 2026: add it when it is. New York is 2 hours behind Brasilia in January and February, 1 hour from March 14, London 3 hours ahead.
B. Predictions: until the Oscar nominations are out, search (WebSearch only) for the latest Gold Derby order per category. Its site forbids automatic reading: never fetch its pages. Change `home/goldderby.json` (order and date) only where a result states an order. `tools/order.py` does the rest.
C. New movies: a movie that enters the predicted nominees and has no page gets one in the same run: facts, poster (English), page, tape design in `tools/tapes.py`, trailer in English or with English subtitles, ratings. Then `python3 tools/spines.py`.
D. Release dates (`CIN` and `HOM` in `tools/extra.py`): cinema only for Brazil, from Brazilian sources; VOD dates are the US ones. Correct moved dates, add confirmed ones.
E. After the Oscar nominations (January 21, 2027) only nominated movies stay in the lists. This happens by itself in `news.py` and `moods.py`. Scores, reviews and picks saved on the phone are never deleted.
F. BAFTA and Actor Awards nominations and winners go into `home/news.json` like the others, with short category names. The trophy on the movie page is then lit and its pop-up appears by itself. Without results there is no pop-up.
G. If anything in the app changed (a new movie, a new order, a date, nominations, winners): update all three places, look at the changed pages, run `bash tools/tests.sh` and `node tools/fchk.js`, then send ONE notification from the app (`tools/bell/send.js`) that says what changed, under 200 characters, in plain words. If nothing changed and no ceremony is today: no notification.
H. `tools/ship.sh` keeps a backup of the last 3 days.

## Checks are part of the update
`tools/ship.sh` runs every check by itself and stops when one fails. Never go around it. When it stops: read the lines after "NOT OK", repair the cause, run it again. A new page, list or pop-up is found by `tools/sheets.js` by itself; if it opens in a new way, add its button to the list at the end of that file.

## Notifications come from the app itself
Never through Claude (no PushNotification). The person tapped one button in the app; everything else happens here.
1. Keys: `/home/user/.sealed/sender.json`. If it is gone, read it back as a file from the private design board (slug 539b0d21-4aa1-4444-9538-bb2f965bbe73, documents `sender/key` and `sender/phones`; the phones go to `phone.json`). Never print them, never put them in a repository.
   The relay refused the real phone (December 31), so the person pasted the code from the card: `node tools/bell/phones.js '<code>'`. Their phone is saved in `sender/phones`. If Apple answers 404 or 410 the address is gone: the card in the app comes back by itself; ask for the new code once.
2. `node tools/bell/phones.js` picks up the address of the phone (every day, before sending). When it says "new", save `phone.json` to the board again and send a welcome.
3. `node tools/bell/send.js "Title" "Text" page` sends (page: home, soon, picks, movies, moods).
Send: on a ceremony day the name and the start time in Brasilia time; when nominations or winners are in the app; when something a user would notice changed. Short and concrete. Nothing when nothing changed. "Apple took it" is not "it arrived".

## Since January 1, 2027
Soon is no page of its own any more: it lies under the envelopes on Home (`tools/soon3.py`, data in `soon2.py`): the picture of the chosen day, the month on it. A new date in `CIN` or `HOM` brings its picture by itself (from `out/films`); look at it, and if the number covers a face, give the movie a place in `PS`. The fifth tab is My ratings (`tools/ratings.py`): a box with the tapes that got a star. Stickers and cardboard are pictures (`tools/stickers.py`, `tools/cardboard.py`). `send.js … soon` opens Home at the calendar.
`node tools/heavy.js all` measures how heavy every movement is on a slowed processor, `node tools/start.js` the first seconds. Run them after every bigger change; no movement should wait longer than about 120 ms, and nothing may stall right after opening.
`node tools/open.js` measures the time from a tap until a movie opens (slowed processor): about 0.3 s, never above 0.42 s, longest frame under 70 ms.
Home: one envelope from the clock to the menu; nothing about Soon on it (the person removed the line "Coming soon"); Soon lies below and is reached by scrolling or a notification.
The big trophies, the stage and the sealed envelope of Soon are pictures in `home/big` (`tools/crystal.py`, `bigtroph.py`, `envelope.py`; photos enlarged with Real-ESRGAN). Never show a small drawing large.
`node tools/tabs.js` measures entering a tab, the first and the second time (frames, and pictures that are still unpacked while things move). Motion is always one `transform` per thing, and a shelf or row moves as one piece.

## Letterboxd (since January 1, 2027)
One way, Letterboxd to Sealed. A job in `main` (`.github/workflows/letterboxd.yml`, source in `tools/letterboxd/`) reads the person's public feed once an hour and writes `letterboxd.json` on the branch `letterboxd`; only movies that are in Sealed (`films.json`, made by `tools/site.py`). The app fetches that file on opening. Stars given in Sealed win. The feed holds only the latest entries; what came over stays. Check in the daily round: `gh run list --workflow letterboxd.yml` must show success. Never open Letterboxd profile pages, only the feed. Checked by `tools/lb.js`. A new movie needs its `lbs` in `films/scores.json` to be matched (otherwise name and year).

## iPad and computer, and pictures for Stories (since January 2, 2027)
The wide pages live in `wide/src` and are put into every build by `tools/wide.py` (only while `tools/wide.on` exists); a phone loads none of them. A change to a page's own script can break a text in `wide/src/*.rep.json`: the build stops and names it. `tools/widetest.js` checks five window sizes. A new movie works at once; for a sharp picture on large screens run `python3 wide/hd.py films SLUG`, `python3 wide/ratings-posters.py` and `python3 wide/out-home/mkhd.py`, and look at its page in `pc` and `ipad`.
Story pictures: `home/stories` and `home/stories.json`. A new movie needs its own scene and ticket (STORY-PICTURE-MANUAL.md in the memory repository); until then it simply has none.
