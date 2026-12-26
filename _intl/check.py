from pathlib import Path
import re
from xml.etree import ElementTree as ET
from urllib.parse import urlparse
import build as b

urls = {n.text for n in ET.parse('sitemap-international.xml').iterfind('.//{*}loc')}
assert len(urls) == 3 * len(b.markets)
assert Path('CNAME').read_text().strip() == 'monbonecran.fr'
for model in ('','c6','g6'):
    for lang in b.names:
        path = b.route(lang,model)
        page = (Path(path.strip('/')) / 'index.html').read_text()
        assert b.links(model) in page and b.menu(model) in page
        assert page.count('<link rel="canonical"') == 1
        assert f'rel="canonical" href="{b.site}{path}"' in page
        if lang == b.fr:
            continue
        assert b.site+path in urls
        assert 'antho24kb-21' not in page
        assert f'lang="{lang}"' in page
        if model:
            item = b.markets[lang]['models'][model]
            assert item['sku'].lower() in item['url'] and item['url'] in page
            assert urlparse(item['url']).hostname == 'www.lg.com'
        for target in re.findall('(?:href|src)="(/[^"]*)"',page):
            if target not in ['/mentions-legales.html','/confidentialite.html']:
                assert Path(target.lstrip('/') or '.').exists(),target

sample = dict(shop='Amazon',market='en-US',sku='TEST',url='https://www.amazon.com/dp/B000000000?tag=test-20')
item = dict(sku='TEST',offers=[sample])
assert not b.shop('en-US',item,b.copy['en'])
sample['approved'] = True
assert 'sponsored' in b.shop('en-US',item,b.copy['en'])
for changes in [dict(market='en-GB'),dict(sku='OTHER'),dict(url='https://www.amazon.fr/dp/B000000000?tag=test-21')]:
    try:
        b.shop('en-US',dict(sku='TEST',offers=[sample|changes]),b.copy['en'])
    except ValueError:
        continue
    raise AssertionError(changes)
print(len(urls),'pages OK')
