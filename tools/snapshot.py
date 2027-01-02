"copies everything the app is built from (and nothing else) into a folder: python3 tools/snapshot.py FOLDER"
import os,sys,shutil
T=sys.argv[1]; F=[x.strip() for x in open('tools/parts.txt')]
JS='upd.js fchk.js app_f.js apt.js back.js read.js fit.js sitet.js store.js shop.js bot.js letter.js tops.js ipm.js iph.js bdt.js rl.js'.split()
for x in F+['tools/'+j for j in JS]+['tools/'+x for x in os.listdir('tools') if x in('all.sh','ship.sh','check.sh','parts.txt','DAILY.md') or x.endswith('.py') and not x.startswith(('fix','cine','emu'))]+['out/films/'+x for x in os.listdir('out/films')]+['films/t/'+x for x in os.listdir('films/t')]:
    if os.path.isfile(x): os.makedirs(os.path.dirname(f'{T}/{x}'),exist_ok=True); shutil.copy(x,f'{T}/{x}')
# the checks, the movements, the notifications and the drawn pictures belong to the workshop too
import re
for d,ok in(('tools',lambda x:x in('tests.sh','backup.sh','enter.js','gesture.js','heavy.js','open.js','tabs.js','start.js','strip.js','tour.js','near.js') or x in re.findall(r'tools/([a-z]+\.js)',open('tools/tests.sh').read())),('tools/bell',lambda x:True),('home/stickers',lambda x:True),('home/box',lambda x:True),('tools/letterboxd',lambda x:True),('home/big',lambda x:True),('up',lambda x:x.endswith(('.png','.py')))):
    for x in os.listdir(d):
        if ok(x) and os.path.isfile(f'{d}/{x}'): os.makedirs(f'{T}/{d}',exist_ok=True); shutil.copy(f'{d}/{x}',f'{T}/{d}/{x}')
# iPad and PC
shutil.rmtree(f'{T}/wide/src',ignore_errors=True); shutil.copytree('wide/src',f'{T}/wide/src')
for x in('wide/hd.py','wide/ratings-posters.py','wide/ratings-img.py','wide/out-home/mkhd.py','wide/BRIEF.md','tools/wide.on'):
    if os.path.isfile(x): os.makedirs(os.path.dirname(f'{T}/{x}'),exist_ok=True); shutil.copy(x,f'{T}/{x}')
# the pictures for Stories: without them the next build would take them out of the app
shutil.rmtree(f'{T}/home/stories',ignore_errors=True); shutil.copytree('home/stories',f'{T}/home/stories'); shutil.copy('home/stories.json',f'{T}/home/stories.json'); os.makedirs(f'{T}/shr',exist_ok=True)
for x in os.listdir('shr'):
    if x.endswith('.json'): shutil.copy(f'shr/{x}',f'{T}/shr/{x}')
