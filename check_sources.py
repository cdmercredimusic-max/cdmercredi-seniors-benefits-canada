import concurrent.futures, datetime, hashlib, json, pathlib, urllib.request
urls=json.loads(pathlib.Path('sources.json').read_text())
def fetch(url):
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'CDMercrediBenefitsSourceMonitor/1.0'})
  with urllib.request.urlopen(req,timeout=20) as r:
   return {'url':url,'status':r.status,'sha256':hashlib.sha256(r.read()).hexdigest()}
 except Exception as e:
  return {'url':url,'status':None,'error':type(e).__name__}
try:
 with urllib.request.urlopen('https://cdmercredimusic-max.github.io/cdmercredi-seniors-benefits-canada/source-status.json',timeout=10) as r:
  old={x['url']:x.get('sha256') for x in json.load(r)['sources']}
except Exception:
 old={}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
 results=list(pool.map(fetch,urls))
status={'checked':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M'),'total':len(results),'ok':sum(x['status']==200 for x in results),'changed':sum(bool(old.get(x['url']) and x.get('sha256') and old[x['url']]!=x['sha256']) for x in results),'sources':results}
pathlib.Path('public/source-status.json').write_text(json.dumps(status,indent=2))
print(f"Checked {status['total']} sources; {status['ok']} reachable.")
