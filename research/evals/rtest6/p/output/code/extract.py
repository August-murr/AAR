import sys,re,html
for p in sys.argv[1:]:
    t=open(p,errors='ignore').read()
    t=re.sub(r'(?s)<(script|style|math).*?</\1>','',t)
    t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(re.sub(r'\s+',' ',t))
    open(p.replace('.html','.txt'),'w').write(t)
