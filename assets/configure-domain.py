from pathlib import Path
from urllib.parse import urlparse
from xml.sax.saxutils import escape
import sys,re,json
root=Path(__file__).resolve().parent
url=sys.argv[1].rstrip('/') if len(sys.argv)>1 else ''
u=urlparse(url)
if u.scheme!='https' or not u.hostname or u.path or u.query or u.fragment or u.username or u.port:
 raise SystemExit('Usage: python3 configure-domain.py https://your-real-domain.co.za')
files=sorted(root.glob('*.html'))
for f in files:
 s=f.read_text();s=s.replace('noindex,follow','index,follow')
 s=re.sub(r'<link rel="canonical"[^>]*>','',s)
 s=re.sub(r'<meta property="og:(url|image)"[^>]*>','',s)
 page=url+'/'+('' if f.name=='index.html' else f.name)
 s=s.replace('</head>',f'<link rel="canonical" href="{escape(page)}"><meta property="og:url" content="{escape(page)}"><meta property="og:image" content="{escape(url)}/assets/images/cape-logo.jpeg"></head>')
 def schema_update(m):
  d=json.loads(m.group(1));d['url']=url;d['image']=url+'/assets/images/cape-logo.jpeg';return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
 s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',schema_update,s)
 f.write_text(s)
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /configure-domain.py\nDisallow: /README.md\nSitemap: '+url+'/sitemap.xml\n')
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+escape(url+'/'+('' if f.name=='index.html' else f.name))+'</loc></url>' for f in files)+'</urlset>')
print('Canonical URLs, sharing metadata, robots and sitemap configured.')
