"""how big the tape is in the picture, without rendering: bl/bin/python tools/tape_size.py SCENE"""
import sys; SC=sys.argv[1]; sys.argv=['x',SC,'tr/none.png','1080','1']; src=open('tools/story3d.py').read(); exec(src[:src.index('R=S.render; R.engine')])
