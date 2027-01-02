"""Tickets after the first eight. Each ticket IS a thing out of its movie: own shape, own edge, own ground. Only the order stays: score left, name, five stars, stub. → story/tk-*-own.html"""
_g=open('tools/story_grid.py').read(); exec(_g[:_g.index('# The Odyssey: the ship')])
HA='<clipPath id="in"><path d="{0}"/></clipPath>'
def stub(ink,mins,a=316,b=354,y=75,k=1):
    """both lines in the middle of the free strip a..b: letter heights are measured, not guessed"""
    z,z2,g=15*k,7.4*k,4.6*k; h1,h2=.80*z,.70*z2; x0=(a+b)/2-(h1+g+h2)/2
    return f'<g class="stub" data-a="{a}" data-b="{b}" transform="translate({x0+h2+g:.2f} {y}) rotate(90)" text-anchor="middle" fill="{ink}"><text style="font:800 {z:.2f}px Fr,serif">Admit one</text><text y="{g+h2:.2f}" style="font:500 {z2:.2f}px Jost;letter-spacing:.08em">{mins} min</text></g>'


def write_stars(): # many teams write here: one at a time
    import fcntl
    with open('s3/t/stars.lock','w') as k:
        fcntl.flock(k,fcntl.LOCK_EX); s_=json.load(open('s3/t/stars.json')); s_|=ST; json.dump(s_,open('s3/t/stars.json.tmp','w')); os.replace('s3/t/stars.json.tmp','s3/t/stars.json')
