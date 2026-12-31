"a cut-paper picture for each short film without a poster"
import sys,json,os; sys.path.insert(0,'tools'); import motif as MO
import subprocess
# the very same picture the lists draw for it, only larger and with paper and light
PAL=[['#7a1f16','#ffd9a0','#c8452c'],['#143a3f','#f6e3b8','#2f7a78'],['#e0a63c','#3a160e','#f3cd7c'],['#1d2747','#f3dcc0','#4c62a8'],['#d9c7a4','#3a160e','#b1492d'],['#3d1a3f','#ffd3b5','#8b3f79'],['#b8432a','#fff0d6','#ef8a4a'],['#26361f','#f1e2b2','#6f8d45'],['#16100f','#f3c27a','#5a3a2a'],['#5b2a14','#ffe0ae','#b8672c']]
S=[lambda a:f'<circle cx="50" cy="52" r="30" fill="{a}"/>',lambda a:f'<path d="M18 92V48a32 32 0 0 1 64 0v44z" fill="{a}"/>',lambda a:f'<path d="M0 64L38 26 62 50 78 36 100 58V90H0z" fill="{a}"/>',lambda a:f'<g fill="none" stroke="{a}" stroke-width="5"><circle cx="50" cy="48" r="10"/><circle cx="50" cy="48" r="22"/><circle cx="50" cy="48" r="34"/></g>',lambda a:f'<path d="M12 10h14v72H12zM43 26h14v56H43zM74 10h14v72H74z" fill="{a}"/>',lambda a:f'<path d="M100 0v84L16 0z" fill="{a}"/>',lambda a:f'<path d="M0 40q25-22 50 0t50 0v14q-25 22-50 0t-50 0zM0 70q25-22 50 0t50 0v12q-25 22-50 0t-50 0z" fill="{a}"/>']
def main():
    import films as F
    os.makedirs('films/d',exist_ok=True)
    J={}
    for n,f in enumerate(x for x in F.ALL if x not in F.ID):
        h=F.drawn(f); c=PAL[h%10]; J[F.SL[f]]=f'<body style="margin:0"><svg width="860" height="1290" viewBox="0 0 100 150"><defs><filter id="n"><feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="2"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .9 -.32"/></filter><filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="1" stdDeviation="1.4" flood-opacity=".45"/></filter><radialGradient id="l" cx=".5" cy=".3" r=".8"><stop stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#000" stop-opacity=".28"/></radialGradient></defs><path d="M0 0h100v150H0z" fill="{c[0]}"/><g filter="url(#s)">{S[(h>>5)%7](c[2])}</g><path d="M0 0h100v150H0z" fill="url(#l)"/><path d="M0 0h100v150H0z" filter="url(#n)" opacity=".32"/></svg>'
    json.dump(J,open('films/d.json','w'))
    subprocess.run(['node','-e',"const {chromium}=require('playwright'),J=JSON.parse(require('fs').readFileSync('films/d.json'));(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:860,height:1290}});for(const k in J){await p.setContent(J[k]);await p.screenshot({path:'films/d/'+k+'.png'})}await b.close()})()"],check=True)
if __name__=='__main__': main()
