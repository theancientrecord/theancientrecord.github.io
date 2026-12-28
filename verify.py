from pathlib import Path
from lxml import html
from urllib.parse import urlsplit, unquote
import re
root=Path(__file__).parent.resolve()
for p in root.rglob('*.html'):
 d=html.parse(str(p))
 assert d.xpath('count(//h1)')==1,p
 assert d.xpath('count(//main[@id="main"])')==1,p
 ids=d.xpath('//@id');assert len(ids)==len(set(ids)),p
 for e in d.xpath('//*[@href or @src]'):
  value=e.get('href') or e.get('src');u=urlsplit(value)
  if u.scheme: assert u.scheme=='https',value;continue
  if not u.path:
   if u.fragment:assert u.fragment in ids,(p,value)
   continue
  dst=(p.parent/unquote(u.path)).resolve()
  assert dst.is_relative_to(root) and dst.is_file(),(p,value)
  if u.fragment and dst.suffix=='.html':
   assert u.fragment in html.parse(str(dst)).xpath('//@id'),(p,value)
 print('Verified page and internal links:',p.relative_to(root))
css=(root/'assets/style.css').read_text()
for name in re.findall(r'url\(([^)]+)\)',css):assert (root/'assets'/name).is_file(),name
assert (root/'.nojekyll').exists()
for p in root.rglob('*'):
 if p.is_file() and p.suffix in {'.html','.js','.css'}:
  s=p.read_text()
  assert 'chatgpt.com/library' not in s
  assert 'AR-1228-YT' not in s
  assert 'libfile_' not in s
print('Local path, asset, archive and private-data checks passed.')
