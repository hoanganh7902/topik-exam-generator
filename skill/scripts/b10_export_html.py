#!/usr/bin/env python3
"""Export TOPIK I as portable HTML, with separate answers and transcript.

Uses the established print parser, embeds images, and copies listening tracks.
Fails before writing if questions, answers, or required media are incomplete.
"""
import argparse
import base64
import csv
import html
import json
from pathlib import Path
import re
import shutil

from b8_build_pdf import parse, BD

ROOT = Path(__file__).resolve().parents[2]


def rich(value):
    value = html.escape(value)
    for tag in ('u', 'strong', 'br'):
        value = value.replace('&lt;'+tag+'&gt;', '<'+tag+'>').replace('&lt;/'+tag+'&gt;', '</'+tag+'>')
    value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
    return re.sub(r"__(.+?)__", r"<u>\1</u>", value)


def document(title, body):
    return ('<!doctype html><html lang="ko"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{html.escape(title)}</title><style>'
            'body{font-family:Arial,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;'
            'line-height:1.8;color:#17242c;background:#f2f5f6;margin:0}'
            'main{max-width:880px;margin:auto;padding:32px;background:white}'
            'h1,h2{line-height:1.4}h2{border-bottom:2px solid #235c61;padding-bottom:10px}'
            'article{margin:26px 0;break-inside:avoid}p{white-space:pre-wrap}'
            '.passage,.example{padding:18px;border:1px solid #9baeb2;margin:16px 0}'
            '.images{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}'
            'img{max-width:100%;height:auto}figure{margin:8px 0}audio{width:100%}'
            'table{border-collapse:collapse;width:100%}td,th{border:1px solid #bbb;padding:8px}'
            'nav a{margin-right:20px}@media(max-width:600px){main{padding:18px}}'
            '.choice{display:block;border:1px solid #bccbd0;border-radius:8px;padding:12px;margin:8px 0;cursor:pointer}.choice:has(input:checked){background:#e4f3f1;border-color:#23736b}input[type=radio]{width:20px;height:20px;vertical-align:middle;margin-right:10px}.choice.correct{background:#dcf4df;border-color:#28733a}.choice.wrong{background:#ffe3e3;border-color:#ae3333}.toolbar{position:sticky;top:0;background:#fff;padding:12px;border-bottom:1px solid #bbb;z-index:2}button{padding:12px 20px;margin:4px;border:0;border-radius:6px;background:#235c61;color:white;cursor:pointer}#result{padding:16px;background:#e4f3f1}input:disabled{cursor:default}'
            '@media print{body{background:white}main{padding:0}audio,nav{display:none}}'
            '</style></head><body><main>' + body + '</main></body></html>')


def build(exam, output):
    if not re.fullmatch(r"PBT-T1-\d{4}", exam.name):
        raise ValueError("Chỉ hỗ trợ TOPIK I")
    text = (exam / 'de-nhap.md').read_text()
    groups = sorted(parse(text), key=lambda g: g['a'])
    items = [c for g in groups for c in g['items']]
    with (exam / 'khung.tsv').open() as f:
        frame = {int(r['so_cau']): r for r in csv.DictReader(f, delimiter='\t')}
    if sorted(c['n'] for c in items) != list(range(1, 71)):
        raise ValueError('Phải có đủ 70 câu, không trùng số')
    if any(sum(int(r['diem']) for n, r in frame.items() if (n <= 30) == listening) != 100
           for listening in (True, False)):
        raise ValueError('Mỗi phần phải có đúng 100 điểm')
    for c in items:
        row = frame[c['n']]
        if (c['dap_an'], c['diem']) != (row['dap_an_dung'], int(row['diem'])):
            raise ValueError(f"Câu {c['n']}: đáp án/điểm không khớp khung")
        if not any(i['loai'] == 'A' for i in c['imgs']) and len(c['opts']) != 4:
            raise ValueError(f"Câu {c['n']}: thiếu phương án")
    images = [i for g in groups for t in [g] + g['items'] for i in t['imgs']]
    expected_images = set(re.findall(r'\[HÌNH \| câu \d+ \| loại [A-E] \| tệp ([^\s|]+) \|', text.split(BD)[0]))
    if {i['tep'] for i in images} != expected_images:
        raise ValueError('Không đọc được đầy đủ hình trong bản nháp')
    tracks = sorted(set(re.findall(r'\[TỆP (\d+-\d+) \|', text.split(BD)[-1])))
    if len(tracks) != 31:
        raise ValueError('Thiếu kịch bản đầy đủ 31 tệp nghe')
    for path in [exam/'images'/i['tep'] for i in images] + [exam/'audio'/(t+'.mp3') for t in tracks]:
        if not path.is_file() or not path.stat().st_size:
            raise ValueError(f'Thiếu media: {path}')

    def pics(imgs, question=None):
        figures = []
        for index, im in enumerate(imgs):
            data = base64.b64encode((exam/'images'/im['tep']).read_bytes()).decode()
            label = '①②③④'[index % 4] if im['loai'] == 'A' else ''
            picture = f'<img alt="{label} 그림" src="data:image/png;base64,{data}">'
            if question is not None and im['loai'] == 'A':
                picture = f'<label class="choice"><input type="radio" name="q{question}" value="{index+1}">{label}{picture}</label>'
            figures.append(f'<figure>{picture}</figure>')
        result = ''.join(figures)
        return '<div class="images">'+result+'</div>' if any(i['loai']=='A' for i in imgs) else result

    def paragraphs(lines):
        return ''.join('<p>'+rich(s)+'</p>' for s in lines)

    title = exam.name + ' · 한국어능력시험 TOPIK I'
    body = f'<h1>{title}</h1><p>모의시험 · 듣기 30문항 / 40분 · 읽기 40문항 / 60분 · 각 100점</p>'
    body += '<nav><a href="#listening">듣기</a><a href="#reading">읽기</a></nav>'
    body += '<div class="toolbar"><span id="progress" aria-live="polite">Đã chọn 0/70 câu</span> <button id="submit" type="button">Nộp bài</button><button id="reset" type="button">Làm lại</button></div><div id="result" hidden tabindex="-1" aria-live="polite"></div>'
    answers = f'<h1>{title} · 정답</h1><table><tr><th>문항</th><th>정답</th><th>배점</th></tr>'
    script = f'<h1>{title} · 듣기 대본</h1>'
    for g in groups:
        if g['a'] == 1:
            body += '<h2 id="listening">듣기</h2><audio controls preload="none" src="voice/1-00.mp3"></audio>'
        if g['a'] == 31:
            body += '<h2 id="reading">읽기</h2>'
        body += f'<section><h3>[{g["a"]}–{g["b"]}] {rich(g["lenh"])}</h3>'
        if g['boki']:
            body += '<div class="example">&lt;보기&gt;'+paragraphs(g['boki'])+'</div>'
        if g['passage']:
            body += '<div class="passage">'+paragraphs(g['passage'])+'</div>'
        body += pics(g['imgs'])
        for c in g['items']:
            n = c['n']
            body += f'<article id="q{n}"><h4>{n}. ({c["diem"]}점)</h4>'
            if n <= 30:
                body += f'<audio controls preload="none" src="voice/1-{n:02d}.mp3"></audio>'
            body += paragraphs([c['lenh']] if c['lenh'] else [])+paragraphs(c['stem'])+pics(c['imgs'], n)
            body += ''.join(f'<label class="choice"><input type="radio" name="q{n}" value="{index+1}">'+rich(label+' '+value)+'</label>' for index,(label,value) in enumerate(c['opts']))+'<p class="feedback" hidden></p></article>'
            answers += f'<tr><td>{n}</td><td>{c["dap_an"]}</td><td>{c["diem"]}</td></tr>'
            if c['voice']:
                script += f'<h2>{n}</h2>'+paragraphs(c['voice'])
        if g.get('voice_g'):
            script += f'<h2>{g["a"]}–{g["b"]}</h2>'+paragraphs(g['voice_g'])
        body += '</section>'
    key = {c['n']: ['①②③④'.index(c['dap_an'])+1, c['diem']] for c in items}
    body += '<script>const answerKey='+json.dumps(key)+''';
let submitted=false;
const selected=()=>document.querySelectorAll('input[type=radio]:checked');
document.addEventListener('change',()=>document.getElementById('progress').textContent='Đã chọn '+selected().length+'/70 câu');
document.getElementById('submit').onclick=()=>{
 if(submitted)return;
 const missing=70-selected().length;
 if(missing&&!confirm('Bạn còn '+missing+' câu chưa chọn. Vẫn nộp bài?'))return;
 let listening=0,reading=0,correct=0;
 for(const [n,[answer,points]] of Object.entries(answerKey)){
  const article=document.getElementById('q'+n),pick=article.querySelector('input:checked');
  const right=pick&&Number(pick.value)===answer;
  if(right){correct++;if(Number(n)<=30)listening+=points;else reading+=points;}
  article.querySelector('input[value="'+answer+'"]').closest('label').classList.add('correct');
  if(pick&&!right)pick.closest('label').classList.add('wrong');
  const f=article.querySelector('.feedback');f.hidden=false;f.textContent=(right?'Đúng':'Sai / chưa trả lời')+' · Đáp án: '+'①②③④'[answer-1];
 }
 submitted=true;document.querySelectorAll('input[type=radio]').forEach(i=>i.disabled=true);
 document.getElementById('submit').disabled=true;
 const r=document.getElementById('result');r.hidden=false;r.textContent='Kết quả: '+(listening+reading)+'/200 điểm · Nghe: '+listening+'/100 · Đọc: '+reading+'/100 · Đúng '+correct+'/70 câu';r.focus();r.scrollIntoView({behavior:'smooth',block:'center'});
};
document.getElementById('reset').onclick=()=>{
 if(!confirm('Xóa các lựa chọn và làm lại?'))return;
 submitted=false;document.querySelectorAll('input[type=radio]').forEach(i=>{i.disabled=false;i.checked=false;});
 document.querySelectorAll('.choice').forEach(l=>l.classList.remove('correct','wrong'));
 document.querySelectorAll('.feedback').forEach(f=>f.hidden=true);
 document.getElementById('result').hidden=true;document.getElementById('submit').disabled=false;document.getElementById('progress').textContent='Đã chọn 0/70 câu';
};
</script>'''
    output.mkdir(parents=True, exist_ok=True)
    (output/'voice').mkdir(exist_ok=True)
    for t in tracks:
        shutil.copy2(exam/'audio'/(t+'.mp3'), output/'voice'/(t+'.mp3'))
    for name, content in [('de-thi', body), ('dap-an', answers+'</table>'), ('script-nghe', script)]:
        (output/(name+'.html')).write_text(document(title, content))
    standalone = document(title, body)
    for t in tracks:
        data = base64.b64encode((exam/'audio'/(t+'.mp3')).read_bytes()).decode()
        standalone = standalone.replace('src="voice/'+t+'.mp3"', 'src="data:audio/mpeg;base64,'+data+'"')
    (output/'de-thi-tuong-tac.html').write_text(standalone)
    print(f'ĐẠT: 70 câu, 200 điểm, {len(images)} ảnh, {len(tracks)} audio → {output}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('ma_de')
    args = ap.parse_args()
    build(ROOT/'exams/pbt'/args.ma_de, ROOT/'ouput/Topik1'/args.ma_de)
