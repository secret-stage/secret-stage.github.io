# Run before every commit: adds a version to each script link, so browsers don't mix new pages with old texts.
import glob,hashlib,re
for p in glob.glob('*.html'):
    s=open(p,encoding='utf-8').read()
    n=re.sub(r'src="([\w-]+\.js)(\?v=\w+)?"',lambda m:f'src="{m[1]}?v={hashlib.sha1(open(m[1],"rb").read()).hexdigest()[:8]}"',s)
    if n!=s: open(p,'w',encoding='utf-8').write(n);print('updated',p)
