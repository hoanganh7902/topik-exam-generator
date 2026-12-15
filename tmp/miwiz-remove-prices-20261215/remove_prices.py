import sys,json,fcntl,datetime
from pathlib import Path
from decimal import Decimal
sys.path.insert(0,str(Path.cwd()/'skill/miwiz/api'))
from miwiz_api import Client
ROOT=Path.cwd();OUT=ROOT/'tmp/miwiz-remove-prices-20261215'
PROTECTED=('id','name','type','content','file_name','audience','topic_id','attachments','relates','thumbnail','thumbnail2','user_id','start_time','end_time','is_arena_test')
def save(name,data):
 (OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def paginate(c,path,key):
 rows=[];seen=set();page=1
 while True:
  r=c.ok('GET',path+('&' if '?' in path else '?')+f'page={page}&limit=100&size=100')
  items=r[key];total=int(r['total_records'])
  if not items and len(rows)<total:raise RuntimeError('Pagination ended early')
  for item in items:
   if item['id'] in seen:raise RuntimeError('Repeated item during pagination')
   seen.add(item['id']);rows.append(item)
  if len(rows)>=total:return rows
  page+=1

def inventory(c,uid):
 fields=paginate(c,'/api/field/filter','fields');owned={}
 for field in fields:
  rows=paginate(c,f'/api/lession/filter?field_id={field["id"]}','lessions')
  mine=[x for x in rows if str(x.get('user_id'))==str(uid)]
  for x in mine:owned[x['id']]=x
  print(f'FIELD {field["id"]}: scanned {len(rows)}, owned {len(mine)}, priced {sum(Decimal(str(x.get("price") or 0))>0 for x in mine)}',flush=True)
 return fields,list(owned.values())

def main():
 with (ROOT/'skill/miwiz/automation/outputs/state-api/.scheduled-upload.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  if any(p.name!='.scheduled-upload.lock' for p in (ROOT/'skill/miwiz/automation/outputs/state-api').glob('*.lock')):raise RuntimeError('Other upload lock exists')
  c=Client();c.login();uid=c.ok('GET','/api/v2/users/me')['data']['id']
  if '--apply' not in sys.argv:
   if (OUT/'inventory.json').exists():raise RuntimeError('Preserve existing inventory')
   fields,owned=inventory(c,uid);priced=[x for x in owned if Decimal(str(x.get('price') or 0))>0]
   save('inventory.json',{'user_id':uid,'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'fields':[{'id':f['id'],'name':f['name']} for f in fields],'owned_lessons':owned,'priced_ids':[x['id'] for x in priced]})
   print(f'INVENTORY owned={len(owned)} priced={len(priced)}',flush=True);return
  inv=json.loads((OUT/'inventory.json').read_text());assert str(inv['user_id'])==str(uid)
  receipt_dir=OUT/'receipts';receipt_dir.mkdir(exist_ok=True)
  for i,lid in enumerate(inv['priced_ids'],1):
   before=c.lesson(lid)
   if not before or str(before.get('user_id',before.get('user',{}).get('id')))!=str(uid) or before.get('id')!=lid:raise RuntimeError(f'Wrong owner or identity {lid}')
   save(f'before-{lid}.json',before)
   if Decimal(str(before.get('price') or 0))>0:c.ok('PATCH',f'/api/v2/lessons/{lid}',{'price':0})
   after=c.lesson(lid)
   if not after or Decimal(str(after.get('price') or 0))!=0:raise RuntimeError(f'Price readback failed {lid}')
   changed=[k for k in PROTECTED if before.get(k)!=after.get(k)]
   if changed:raise RuntimeError(f'Unexpected fields changed {lid}: {changed}')
   result={'lesson_id':lid,'name':before['name'],'old_price':before.get('price'),'new_price':after.get('price'),'status':'verified'}
   (receipt_dir/f'{lid}.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
   print(f'{i}/{len(inv["priced_ids"])} VERIFIED lesson {lid}: {before.get("price")} -> 0',flush=True)
  fields,owned=inventory(c,uid);remaining=[{'id':x['id'],'name':x['name'],'price':x['price']} for x in owned if Decimal(str(x.get('price') or 0))>0]
  save('final-report.json',{'verified_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'user_id':uid,'owned_lessons':len(owned),'updated_lessons':len(inv['priced_ids']),'remaining_priced':remaining,'status':'PASS' if not remaining else 'FAIL'})
  if remaining:raise RuntimeError('Some priced lessons remain')
  print(f'PASS updated={len(inv["priced_ids"])} owned={len(owned)} remaining_priced=0',flush=True)
if __name__=='__main__':main()
