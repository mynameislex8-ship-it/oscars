"""the two colours of every film page, picked by eye from its own poster: the page | the ticket, numbers and icons.
Rule: only colours that can be seen in the poster or its lettering. A light page gets dark text by itself."""
import colorsys
from pal import lum,tone,con,hx
T='''La Bola Negra|f5aca7|311c0a
You Can See Everything|2f7590|f2c7a2
Wild Horse Nine|e9e3d3|a83c12
The Invite|1f5364|efbf7c
Project Hail Mary|b3560f|f9d67c
Possible Love|2d6390|cfe2f4
I Play Rocky|efefed|141414
Digger|d0430e|fbe6cf
Elsinore|7a4a72|f9cfb4
All of a Sudden|46609c|e2d3f5
Dune: Part Three|f4be59|542a15
Club Kid|b8336e|f9d712
Fatherland|2c2c2c|ececec
The Only Living Pickpocket in New York|c03f22|f6c3ad
Primetime|1565a8|a9d4f5
Obsession|2a478f|f3b066
Disclosure Day|c3d8d3|1c4a4c
Rose|cdae45|1b1c20
Fjord|1f5f86|f3b9a4
Being Heumann|b8291d|f3d6ac
Artificial|8c4a4c|f5c5ba
Mouse|fe7ac3|1d1d1f
Tender Loving Care|ec8381|0b2f57
The Further Mis-Adventures of Cliff Booth|eda02c|3d200d
Wildwood|235f9c|f0cfa6
Coyote vs. Acme|f3b863|7a170e
Toy Story 5|2b78b8|f7df35
Tangles|d9d9d9|252525
Iron Boy|5cc3f0|6d2205
Ray Gunn|a03c26|f6bd45
Hoppers|1877b0|f3cd3c
Forgotten Island|a01fae|fadbb4
Shaun the Sheep: The Beast of Mossy Bottom|6a1fa9|c9de52
In Waves|0d6db3|f7b0ac
Minotaur|5c6580|dfe3ee
Ben’Imana|1f3466|f2b56b
Coward|3f6470|f2d236
Filipiñana|3f6aa3|ecf02a
Adult Supervision|dba11c|2c2312
The Dreamed Adventure|eab760|1c3a3a
Once upon a Time in the Middle East|a3262a|f3ddb8
Rehearsals for a Revolution|c3dfdf|9c1f0a
Woman Unknown|9d0706|eccaa6
NAZA|4a5058|f3ead8
Once upon a Time in Harlem|97401a|bfdcb0
American Doctor|f6db99|4e3621
Steal This Story, Please!|3c5a3a|f2e0cc
Ask E. Jean|2c3a66|e9e7ea
The Bend in the River|7d5236|f6d9ae
Birds of War|66bfcf|7d122c
14th|e1e0dc|141414
A Fox under a Pink Moon|1f5264|eab0ac
Musk|f6c809|0d0d10
One in a Million|4d57b5|cfd8ff
Remake|3c6b41|bcd6f2
To Hold a Mountain|d2c690|3a3118
Clarissa|a94b0a|f8d679
Werwulf|3c4f56|e1f1f2
The Bride!|c04f10|f8e0d4
Paper Tiger|7a5426|f0dfb4
Queen at Sea|a9c0cc|1c2140
Your Mother Your Mother Your Mother|a51a10|f5b044
Behemoth!|874a1d|f3cf9f
Backrooms|c8b64e|3b2909
Wuthering Heights|3f5a64|f3aca8
I Love Boosters|6b2480|e6d83e
Michael|b35f1a|f6e7c2
Wicker|3c5f8c|f4acaa
Sense and Sensibility|dcb980|462a1b
The Devil Wears Prada 2|b1061b|f5e6df
Ebenezer|23508c|f3bd98
The Eyes of Ghana|1d5c4c|f3ca88
Tenzing|2f6f9c|f5d6b0
Gregg Allman: The Music of My Soul|2adab6|7d0e06
Maserati: The Brothers|6e3a1c|f3d09a
By Any Means|fec427|141414
The Hunger Games: Sunrise on the Reaping|0f6fa3|f3d9ba
Linda Perry: Let It Die Here|0b7598|f9d2ab
Tuner|46527e|f9d44c
Spider-Man: Brand New Day|b80d14|bcd6f5
Godzilla Minus Zero|0e4f94|a6d3ee
The Sheep Detectives|4d7a1c|f7d62e
Star Wars: The Mandalorian and Grogu|f0a42a|4c190f
Heart of the Beast|2c5f42|e9d6a6
The Odyssey|8c370a|ffcf8a
The Debut|a3161b|ffd978'''
C={a:(b,c) for a,b,c in (l.split('|') for l in T.split('\n'))}
rg=lambda h:tuple(int(h.strip('#')[i:i+2],16)/255 for i in(0,2,4))
def fit(c,lo,hi):
    "same colour, only as much lighter or darker as reading needs"
    y=lum(c)
    if lo<=y<=hi: return c
    h,l,s=colorsys.rgb_to_hls(*c); return tone(h,s,min(hi,max(lo,y)))
def make(bg,am):
    bg,am=rg(bg),rg(am); light=lum(bg)>.27; hb,_,sb=colorsys.rgb_to_hls(*bg); ha,_,sa=colorsys.rgb_to_hls(*am)
    if light:
        bg=fit(bg,.37,.9); am=fit(am,0,(lum(bg)+.05)/5-.05); cr=tone(ha,min(sa,.75),min(.014,lum(am))); mu=tone(ha,min(sa,.6),min(.03,(lum(bg)+.05)/5.5-.05)); li=tone(hb,sb*.75,lum(bg)*.5); p2=tone(hb,sb*.9,lum(bg)*.82)
    else:
        bg=fit(bg,.02,.142); am=fit(am,(lum(bg)+.05)*4.6-.05,1); cr=tone(ha if sa>.1 else hb,.9 if sa>.1 else .05,.94); mu=tone(hb,min(.9,sb),max(.62,min(.9,(lum(bg)+.05)*4.7-.05))); li=tone(hb,min(.8,sb),min(.5,lum(bg)*2.6)); p2=tone(hb,sb,lum(bg)*1.4)
    return dict({k:hx(v) for k,v in dict(bg=bg,am=am,cr=cr,mu=mu,li=li,p2=p2).items()},light=light)
if __name__=='__main__':
    import sys; import films as F
    print('no colours yet:',[f for f in F.ALL if f in F.ID and f not in C],'unknown:',[f for f in C if f not in F.ALL and f not in('The Odyssey','The Debut')])
