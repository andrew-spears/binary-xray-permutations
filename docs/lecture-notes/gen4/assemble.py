import json
d=json.load(open('frames.json'))
html=open('page.html').read().replace('__DATA__',json.dumps(d).replace('</','<\\/'))
open('index.html','w').write(html)
print(len(html))
