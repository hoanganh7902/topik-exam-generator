import json,sys
want=sys.argv[2].split('|')
idx={}
for l in open(sys.argv[1],encoding='utf-8'):
    d=json.loads(l); idx.setdefault(d['tu_tieng_Han'],[]).append(d)
for w in want:
    for d in idx.get(w,[]):
        print('==',w,d['tu_loai'],d['trinh_do'],'id',d['id'])
        for n in d['cac_nghia'][:4]:
            v='; '.join((x['tu_tuong_duong'] or '').strip()+' — '+(x['giai_nghia'] or '').strip() for x in n['nghia_tieng_Viet'])
            print('  -',v,'|',' / '.join([e for e in n.get('vi_du_tieng_Han',[]) if len(e)<22][:3]))
