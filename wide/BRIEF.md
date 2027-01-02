# Sealed on iPad and computer: brief for every team
Work folder `/tmp/claude-0/s/354872677911/scratchpad` (cd there in EVERY command). The app is live on a phone and loved; now the same app gets its own layout for iPad and PC. The user's first words about the raw version: **"tem muito espaço branco" (too much empty space)**. That is fault number one.

## Read first
1. `/home/user/cerebellum-video-gsap-and-hyperframes/APP-DESIGN-GUIDE.md` sections 1 to 5 and 8, and `SEALED-VISUAL-MANUAL.md` next to it (+ `guide/sealed-visual-manual.jpg`). They win over every skill.
2. Plugins, with the Skill tool: `impeccable:impeccable` (its adapt and layout references), `vectorlab-ux-skills:viewports`, `vectorlab-ux-skills:spacing`, `vectorlab-ux-skills:keyboard`. If one does not open, go on. Do not start servers, decision pages or questions from them: the direction is fixed here.

## The idea
Same materials, same objects, same colours, same letters, same motion; a NEW composition for a wide window. Never the phone page in the middle, never a stretched phone page, never a card grid out of a template. The page's own object becomes big and fills the window edge to edge; what was under each other on the phone stands side by side.
- Empty space: no area larger than about a fifth of the window without an object, letters or pattern that belongs there. Fill it with the page's own things (more tapes, a bigger picture, the calendar beside it), never with new decoration, texts or statistics, and never by repeating.
- Text stays readable: small text 14 to 18, body lines at most 70 characters, one giant thing per window.
- Nothing is dropped and nothing is invented: every function of the phone page is there.

## Sizes (no others)
- under 700 px: the phone. **Must stay pixel for pixel as it is.** Every rule in `@media (min-width:700px)`, every script starts with `if(innerWidth<700)return` or listens for the change.
- M 700 to 1023: iPad upright, half windows. Menu stays at the bottom.
- L 1024 and up: iPad sideways, PC. The menu is a 104 px rail at the left (made by the lead in `wide/src/common.css`; the scroll area `#s` already starts right of it). Do not draw a menu yourself. `#pl` and `.sheet` are yours on your page: they also start right of the rail, or cover everything on purpose.
- Test windows: mini 744x1133, ipad 820x1180, ipadl 1180x820, pro 1366x1024, pc 1440x900, full 1920x1080 (the shell enlarges the page a little there, 1.2 times), phone 393x852.
- Margins: M 32, L 48 from the page's edge (not 24), the same on every page.

## How you work
- Your files only: `wide/src/<page>.css`, `wide/src/<page>.js`, and if the page's own script must change `wide/src/<page>.rep.json` = [[old text, new text], ...], each old text exactly once in the finished page (`site/screens/<page>.html`, generated: read it, never edit it; strip `data:` blobs when reading). Sources for understanding: `tools/stage.py`, `bold.py`, `movies.py`, `moods.py`, `picks.py`, `ratings.py`, `films.py`.
- Look: `bash wide/look.sh TEAM TAB [sizes] ['js run in the page before the picture']`, e.g. `bash wide/look.sh home home pc,ipad "document.getElementById('sl').click()"`; a movie: TAB `film:obsession`. Pictures land in `wide/out-TEAM/`. Read them with the Read tool. At most two or three sizes per call; the machine is shared with long picture renders. NEVER start renders, never touch `site/`, `/home/user/oscars`, `tr/`, other teams' files, or publish anything. "busy" = wait a minute and try again (that is the app's own release).
- Images are packed for a phone. If something shown large looks blurred at the computer, say so in your report with the name and the size needed; look first in `home/` for a larger original and note its path.
- Touch and mouse both: everything works with a finger (iPad) AND with mouse wheel, drag, click and keyboard (arrows where something is swiped, Enter, Esc closes). Hover only as an extra, inside `@media (hover:hover)`, calm (a tape rises a little). Visible focus.
- Turning the iPad or resizing the window while something is open must not break it.
- Motion: transform and opacity only, one soft curve, `prefers-reduced-motion` respected.
- Close is the same thin x, 48 tappable, on the page margin.

## Done means
You looked with your own eyes at every state (top, middle, end, every list and pop-up open, something chosen) in ipad, ipadl, pc and mini, and at full and pro for the main state; no sideways scroll; no cut or overlapping words; nothing under the rail; phone picture identical (compare `out-TEAM/TAB-phone.png` with a picture made with your files moved aside). Then report in at most 12 lines: what the composition is, which states were looked at, what is open, images that need a larger version. The pictures of your final state must lie in `wide/out-TEAM/`.
