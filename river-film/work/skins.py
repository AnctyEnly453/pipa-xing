import requests
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
urls=[
'https://download.tuxfamily.org/makehuman/assets/1.1/base/skins/young_asian_female/',
'https://free.downloads.tuxfamily.net/makehuman/assets/1.1/base/skins/young_asian_female/',
'http://download.makehumancommunity.org/assetpacks/makehuman_system_assets.zip',
'https://static.makehumancommunity.org/assets/assetpacks/makehuman_system_assets.html',
'https://github.com/makehumancommunity/makehuman/releases/expanded_assets/v1.3.0',
'https://raw.githubusercontent.com/makehumancommunity/makehuman-assets/master/README.md',
'https://raw.githubusercontent.com/kblood/CharacterCreator/master/LICENSE-NOTES.md']
def go(u):
 try:
    i=urls.index(u)
    r=requests.get(u,timeout=8)
    print(i,r.status_code,len(r.content))
    if r.ok:Path(f'work/location{i}.txt').write_bytes(r.content)
 except:pass
with ThreadPoolExecutor(7) as e:list(e.map(go,urls))
