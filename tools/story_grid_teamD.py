exec(open('tools/story_grid_head.py').read())
# Once upon a Time in Harlem: the record that played at the party; the score is on its label
v=ONE or 4.5; BR,BK,CR,RD,OR,TE,GO='#4a1c0e','#17100d','#f6e3bd','#c8321f','#e9812c','#3f8f7d','#f0b24a'; cx,cy,R=75,75,72
bands=''.join(f'<path d="M354 {y0}H{x0}C{x0-22} {y0} {x0-27} {y0+34} {x0-52} {y0+74}" stroke="{c}" stroke-width="7" fill="none"/>' for y0,x0,c in((0,168,TE),(6.9,170.5,RD),(13.8,173,OR),(20.7,175.5,GO)))
gro=''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3a2c26" stroke-width=".8"/>' for r in(36,40,43.5,47,52,55,58,62,65,68))
shine_=''.join(f'<path d="M{cx} {cy}L{cx+R*math.cos(a-w):.1f} {cy+R*math.sin(a-w):.1f}A{R} {R} 0 0 1 {cx+R*math.cos(a+w):.1f} {cy+R*math.sin(a+w):.1f}Z" fill="{CR}" fill-opacity="{o}"/>' for a,w,o in((-.9,.16,.13),(-.9,.07,.14),(2.24,.16,.13),(2.24,.07,.14)))
rec=f'<circle cx="{cx+4}" cy="{cy+3}" r="{R}" fill="#000" opacity=".30"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="{BK}"/>{shine_}{gro}<circle cx="{cx}" cy="{cy}" r="31" fill="{OR}"/><path d="M{cx-31} {cy}A31 31 0 0 1 {cx+31} {cy}Z" fill="{RD}" opacity="0"/><circle cx="{cx}" cy="{cy}" r="27.500" fill="none" stroke="{BR}" stroke-width="1.200"/>{num(v,cx,cy+17.500,36,BR)}<circle cx="{cx}" cy="{cy-17.500}" r="2.300" fill="{BK}"/>'
P=[(180.500+i*30.3,119,11) for i in range(5)]
art=f'<rect width="354" height="150" fill="{BR}"/>{bands}{rec}{T(167,48,16.5,"Once upon a Time in",CR,400,"start","0")}{T(166,88,40,"Harlem",GO,800,"start","0")}{tl(318,88,"1972",CR,"end",9)}<rect x="164" y="103" width="154" height="32" rx="16" fill="{BK}"/>{empt(v,P,CR)}<path d="M325 36V142" stroke="{CR}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/>{stub(CR,100,327,353,91,.79)}'
build('once-upon-a-time-in-harlem',v,f'<circle cx="{cx}" cy="{cy}" r="{R}"/><path d="M92 0H354V150H92Z"/>',art,P)

# NAZA: the film is made of conversations, recorded at night. The ticket is the recorder; the score is on its paper label, like the number of a tape
v=ONE or 4; G0,G1,G2,BK,PA,IN,CR,CO='#2b3138','#39414a','#1d2227','#0e1114','#e9e6dc','#20262c','#eceae3','#a9bccd'
sh='M10 14H150V4H176V14H180V4H206V14H210V4H236V14H240V4H266V14H270V4H296V14H344Q354 14 354 24V140Q354 150 344 150H10Q0 150 0 140V24Q0 14 10 14Z'
keys=''.join(f'<path d="M{x} 4H{x+26}V18H{x}Z" fill="{PA if k!=1 else "#b9b6ac"}"/><path d="M{x} 14H{x+26}V18H{x}Z" fill="#000" opacity=".25"/>' for k,x in enumerate((150,180,210,240,270)))+f'<path d="M160 7.500l7 3.500-7 3.500Z" transform="translate(0 -1.500)" fill="{IN}"/><path d="M189.500 7h2.600v6h-2.600ZM194 7h2.600v6h-2.600Z" fill="{IN}"/><path d="M220 7h6v6h-6Z" fill="{IN}"/><path d="M248 10l5-3v6ZM253 10l5-3v6Z" fill="{IN}"/><circle cx="283" cy="10" r="3.200" fill="#8c2f2a"/>'
gril=''.join(f'<circle cx="{13+i*5.6+(j%2)*2.8:.1f}" cy="{29+j*4.9:.1f}" r="1.500" fill="{BK}"/>' for j in range(24) for i in range(18) if 13+i*5.6+(j%2)*2.8<111 and not(23<13+i*5.6+(j%2)*2.8<100 and 47<29+j*4.9<119))
lab=f'<rect x="28" y="51" width="68" height="66" fill="#000" opacity=".35"/><rect x="26" y="49" width="68" height="66" rx="1.500" fill="{PA}"/><path d="M26 49H94V58H26Z" fill="{CO}"/><path d="M33 108H87" stroke="{CO}" stroke-width="1.300"/>{num(v,60,101,50,IN)}'
P=[(140+i*33,113,11.8) for i in range(5)]
art=f'<rect width="354" height="150" fill="{G1}"/><path d="M0 14H354V21H0Z" fill="{G0}"/>{keys}<rect x="7" y="23" width="107" height="120" rx="5" fill="{G0}"/>{gril}{lab}{T(122,76,50,"NAZA",CR)}{tl(124,90,"conversations at night",CO,z=9.400,ls=".05em")}<rect x="121" y="96.500" width="186" height="34" rx="4" fill="{BK}"/><rect x="121" y="96.500" width="186" height="34" rx="4" fill="none" stroke="{CO}" stroke-opacity=".45" stroke-width="1"/>{empt(v,P,CR)}<path d="M316 30V138" stroke="{CO}" stroke-width="2" stroke-dasharray=".1 5.200" stroke-linecap="round"/>{stub(CR,77,319,350,84,.94)}'
build('naza',v,f'<path d="{sh}"/>',art,P)

# American Doctor: the pocket of a surgeon's shirt; the score is on the card clipped to it
v=ONE or 4; TE,T2,T3,NV,CR,WH,SU='#267d78','#256f6c','#1b5553','#15323c','#f2ead8','#fbf8f0','#f0b04e'
sh='M0 0H354V122Q354 130 347 134L322 148Q318 150 312 150H42Q36 150 32 148L7 134Q0 130 0 122Z'
wv_=''.join(f'<path d="M{x} 0L{x-60} 150" stroke="{T2}" stroke-width=".7" stroke-opacity=".30"/>' for x in range(0,420,4))
st_='<path d="M5 24H349M5 28.500H349" stroke="#bfe0d8" stroke-width="1.100" stroke-dasharray="4 2.600"/><path d="M5 34V121Q5 127 10 130L34 143.500Q38 145.500 43 145.500H311Q316 145.500 320 143.500L344 130Q349 127 349 121V34" stroke="#bfe0d8" stroke-width="1.100" stroke-dasharray="4 2.600" fill="none"/>'
card=f'<path d="M47 0V22M77 0V22" stroke="#c9d3d3" stroke-width="0"/><rect x="25" y="33" width="76" height="99" rx="5" fill="#0c2a2c" opacity=".4"/><rect x="22" y="30" width="76" height="99" rx="5" fill="{WH}"/><path d="M22 35Q22 30 27 30H93Q98 30 98 35V47H22Z" fill="{NV}"/><rect x="49" y="35" width="22" height="5.400" rx="2.700" fill="{TE}"/><path d="M52 6H68V40H52Z" fill="#9fadb0"/><path d="M52 6H68V12H52Z" fill="#c9d3d3"/><circle cx="60" cy="27" r="3" fill="#6b7a7e"/>{num(v,60,103,56,NV)}<path d="M34 115H86M34 121H70" stroke="#9db5b6" stroke-width="2.400" stroke-linecap="round"/>'
pen='<path d="M292 3H300V24H292Z" fill="#15323c"/><path d="M299 5H302.500V21H299Z" fill="#c9d3d3"/>'
P=[(136+i*34.5,112.5,12) for i in range(5)]
art=f'<rect width="354" height="150" fill="{TE}"/>{wv_}<path d="M0 0H354V26H0Z" fill="{T2}"/>{st_}{card}{pen}{T(116,54,22,"American",CR,300)}{T(115,88,42,"Doctor",CR)}{tl(305,54,"do no harm",CR,"end",9.800)}<rect x="115" y="95" width="191" height="35" rx="3" fill="{NV}"/>{empt(v,P,CR)}{stub(CR,90,313,345.5,80,.94)}'
build('american-doctor',v,f'<path d="{sh}"/>',art,P)

# Musk: the chainsaw of his poster; the score is on its motor, the name on the blade
v=ONE or 3; YE,BK,RD,R2,GR,G2,CR='#f6c915','#121214','#c7261d','#8f1712','#b9bcbe','#6d7174','#fff3cf'; import numpy as np
x0,x1,yt,yb=96,284,17,137; rr=(yb-yt)/2; ym=(yt+yb)/2; L1=x1-x0; Lt=2*L1+math.pi*rr
def pt(s,o=0):
    if s<L1: return x0+s,yt-o,-90
    if s<L1+math.pi*rr: a=-pi/2+(s-L1)/rr; return x1+(rr+o)*math.cos(a),ym+(rr+o)*math.sin(a),math.degrees(a)
    return x1-(s-L1-math.pi*rr),yb+o,90
n=44; tee='';tsh=''
for k in range(n):
    s=(k+.5)*Lt/n; x,y,a=pt(s); g=f'transform="translate({x:.1f} {y:.1f}) rotate({a+90:.1f})"'; d_='M-5.500 1V-4.500Q-5.500 -6.500 -3.500 -6.500L3 -10.500 4.500 -1V1Z' if k%2==0 else 'M-5 1V-5H5V1Z'
    tee+=f'<path {g} d="{d_}" fill="{GR if k%2==0 else G2}"/>'; tsh+=f'<path {g} d="{d_}"/>'
bar=f'M{x0} {yt}H{x1}A{rr} {rr} 0 0 1 {x1} {yb}H{x0}Z'; i_=7
bin_=f'M{x0} {yt+i_}H{x1}A{rr-i_} {rr-i_} 0 0 1 {x1} {yb-i_}H{x0}Z'
mot='M6 30Q6 20 16 20H84Q104 20 110 34L114 52V112Q114 142 92 142H22Q6 142 6 126Z'
han='<path d="M18 30C18 2 34 6 62 5 92 4 100 10 101 30" fill="none" stroke="C_" stroke-width="W_" stroke-linecap="round"/>'
fins=''.join(f'<path d="M{96+i*0} {44+i*9}H112" stroke="{R2}" stroke-width="3.400"/>' for i in range(8))
slots=''.join(f'<path d="M{58+33*math.cos(a):.1f} {82+33*math.sin(a):.1f}L{58+43*math.cos(a+.16):.1f} {82+43*math.sin(a+.16):.1f}" stroke="{R2}" stroke-width="4" stroke-linecap="round"/>' for a in [k*pi/10 for k in range(20)])
P=[(143.5+i*31,111,11.6) for i in range(5)]
art=f'<rect width="354" height="150" fill="{BK}"/>{tee}<path d="{bar}" fill="{G2}"/><path d="{bin_}" fill="{YE}"/>'+''.join(f'<path d="M{pt((k+.5)*Lt/n,-3.5)[0]:.1f} {pt((k+.5)*Lt/n,-3.5)[1]:.1f}h.1" stroke="{BK}" stroke-width="3.400" stroke-linecap="round"/>' for k in range(n))+f'{han.replace("C_",BK).replace("W_","12")}{han.replace("C_",G2).replace("W_","2")}<path d="{mot}" fill="{RD}"/><path d="M6 30Q6 20 16 20H84Q104 20 110 34H6Z" fill="{R2}"/>{slots}<circle cx="58" cy="82" r="30" fill="{BK}"/><circle cx="58" cy="82" r="30" fill="none" stroke="{GR}" stroke-width="1.600"/>{num(v,58,97,46,CR)}{T(126,82,53,"Musk",BK)}{tl(285,70,"by Alex",BK,"end",9)}{tl(285,82.5,"Gibney",BK,"end",9)}<path d="M126 92H286V130H126Z" fill="{BK}"/>{empt(v,P,CR)}<path d="M292 32V122" stroke="{BK}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/>{stub(BK,235,296,327,77,.98)}'
build('musk',v,f'<path d="{bar}"/>{tsh}<path d="{mot}"/>{han.replace("C_","#fff").replace("W_","12")}',art,P)
write_stars()
