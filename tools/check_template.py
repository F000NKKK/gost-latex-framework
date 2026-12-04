"""Validate a rendered template's title, page composition and pagination."""
import argparse
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET

TITLES = {
    'Report':'ОТЧЁТ', 'ExplanatoryNote':'ПОЯСНИТЕЛЬНАЯ ЗАПИСКА',
    'Thesis':'ВЫПУСКНАЯ КВАЛИФИКАЦИОННАЯ РАБОТА', 'Coursework':'КУРСОВАЯ РАБОТА',
    'Courseproject':'КУРСОВОЙ ПРОЕКТ', 'Lab':'ОТЧЁТ',
    'Calculation':'РАСЧЁТНО-ГРАФИЧЕСКАЯ РАБОТА', 'Practice':'ОТЧЁТ О ПРАКТИКЕ',
    'Research':'ОТЧЁТ О НАУЧНО-ИССЛЕДОВАТЕЛЬСКОЙ РАБОТЕ'
}
NS = {'x':'http://www.w3.org/1999/xhtml'}

def check(pdf, kind, title=None, hidden_front=False, review=False, log=None):
    xml = subprocess.check_output(['pdftotext','-bbox-layout',str(pdf),'-'])
    pages = ET.fromstring(xml).findall('.//x:page', NS)
    assert pages, 'Empty document'
    all_lines = []
    for page in pages:
        lines = []
        for line in page.findall('.//x:line', NS):
            text = ' '.join(w.text or '' for w in line.findall('x:word', NS))
            lines.append((text,*[float(line.attrib[k]) for k in ('xMin','xMax','yMin','yMax')]))
        all_lines.append(lines)
    title = title or TITLES[kind]
    assert title in ' '.join(x[0] for x in all_lines[0]), ('Wrong title', title)
    expected = []
    if kind in ('ExplanatoryNote','Thesis','Coursework','Courseproject'):
        expected.append('ЗАДАНИЕ')
    if review:
        expected.append('ОТЗЫВ')
    if kind in ('ExplanatoryNote','Thesis','Coursework','Courseproject','Research'):
        expected.append('РЕФЕРАТ')
    expected += ['СОДЕРЖАНИЕ','ВВЕДЕНИЕ','ЗАКЛЮЧЕНИЕ','СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ']
    pos = -1
    for heading in expected:
        pos = next((i for i in range(pos + 1, len(pages)) if any(l[0] == heading and l[3] < 100 for l in all_lines[i])), -1)
        assert pos >= 0, ('Missing or out-of-order heading', heading)
    # Standard template contents occupies one page. Stress documents use check_layout.py.
    toc = next(i for i, ls in enumerate(all_lines) if any(l[0]=='СОДЕРЖАНИЕ' for l in ls))
    for i, (page, lines) in enumerate(zip(pages, all_lines)):
        w, h = float(page.attrib['width']), float(page.attrib['height'])
        assert abs(w-595.28)<1 and abs(h-841.89)<1, (i+1,'Page format')
        foot = [l for l in lines if l[0]==str(i+1) and l[3]>780]
        assert bool(foot) == (i>toc if hidden_front else i>0), (i+1,'Page number visibility')
        assert len(foot)<2, (i+1,'Duplicate footer')
        for l in foot:
            assert abs((l[1]+l[2])/2-w/2)<2,(i+1,'Footer alignment')
        assert any(l not in foot for l in lines), (i+1,'Blank page')
        for text,x0,x1,y0,y1 in lines:
            assert 0<=x0<x1<=w+1 and 0<=y0<y1<=h+1,(i+1,'Text outside page',text)
            assert '??' not in text,(i+1,'Unresolved reference',text)
    if log:
        warnings = re.findall(r'(?m)^.*(?:Overfull \\[hv]box|Missing character:|undefined references).*$',Path(log).read_text(errors='replace'))
        assert not warnings, warnings
    print(f'{kind}: {len(pages)} pages; title, composition and pagination passed')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('pdf',type=Path)
    p.add_argument('--type',choices=TITLES,required=True)
    p.add_argument('--title')
    p.add_argument('--hidden-front',action='store_true')
    p.add_argument('--review',action='store_true')
    p.add_argument('--log',type=Path)
    a=p.parse_args()
    check(a.pdf,a.type,a.title,a.hidden_front,a.review,a.log)
