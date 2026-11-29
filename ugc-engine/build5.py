import json
d=json.load(open('/home/claude/explainer/assets.json'));t=open('tpl5.html').read()
t=t.replace('__FONT__',d['font']).replace('__ICON__',d['icon']).replace('(C.hook.size||104)','100')
open('reel5.html','w').write(t);print('built',len(t))
