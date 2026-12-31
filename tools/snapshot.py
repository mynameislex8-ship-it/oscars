"copies everything the app is built from (and nothing else) into a folder: python3 tools/snapshot.py FOLDER"
import os,sys,shutil
T=sys.argv[1]; F=[x.strip() for x in open('tools/parts.txt')]
JS='upd.js fchk.js app_f.js apt.js back.js read.js fit.js sitet.js store.js shop.js bot.js letter.js tops.js ipm.js iph.js bdt.js rl.js'.split()
for x in F+['tools/'+j for j in JS]+['tools/'+x for x in os.listdir('tools') if x in('all.sh','ship.sh','check.sh','parts.txt','DAILY.md') or x.endswith('.py') and not x.startswith(('fix','cine','emu'))]+['out/films/'+x for x in os.listdir('out/films')]+['films/t/'+x for x in os.listdir('films/t')]:
    if os.path.isfile(x): os.makedirs(os.path.dirname(f'{T}/{x}'),exist_ok=True); shutil.copy(x,f'{T}/{x}')
