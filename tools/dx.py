import zipfile,re,html,sys
z=zipfile.ZipFile(sys.argv[1]); x=z.read('word/document.xml').decode()
x=re.sub(r'</w:tc>',' | ',x); x=re.sub(r'</w:p>(?=(?:(?!<w:p[ >]).)*? \| )','',x,flags=re.S) if 0 else x
x=re.sub(r'<w:pStyle w:val="([^"]+)"/>',r'[[\1]]',x); x=re.sub(r'</w:p>|</w:tr>|<w:br/>','\n',x)
print(re.sub(r'\n\s*\n+','\n',re.sub(r'\n \| ',' | ',html.unescape(re.sub(r'<[^>]+>','',x)))))
