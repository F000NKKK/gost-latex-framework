"""Check A4, page numbering, heading alignment and font/spacing in a compiled fixture.
Requires Poppler (pdftotext, pdffonts); no Python dependencies.
"""
import argparse
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

def check(pdf, fixture=False):
    data = subprocess.check_output(["pdftotext", "-bbox-layout", str(pdf), "-"])
    root = ET.fromstring(data)
    ns = {"x": "http://www.w3.org/1999/xhtml"}
    pages = root.findall(".//x:page", ns)
    assert pages, "PDF contains no pages"
    seen_contents = False
    numbered = 0
    headings = {"СОДЕРЖАНИЕ", "ВВЕДЕНИЕ", "ЗАКЛЮЧЕНИЕ",
                "СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ", "РЕФЕРАТ", "ЗАДАНИЕ", "ОТЗЫВ"}
    lines_all = []
    for i, page in enumerate(pages, 1):
        width, height = float(page.attrib["width"]), float(page.attrib["height"])
        assert abs(width - 595.28) < 1 and abs(height - 841.89) < 1, (i, "not A4")
        lines = []
        for line in page.findall(".//x:line", ns):
            text = " ".join(w.text or "" for w in line.findall("x:word", ns))
            x0, x1, y0, y1 = [float(line.attrib[k]) for k in ("xMin", "xMax", "yMin", "yMax")]
            lines.append((text, x0, x1, y0, y1))
            lines_all.append((text, x0, x1, y0, y1))
            assert 0 <= x0 < x1 <= width + 1 and 0 <= y0 < y1 <= height + 1, (i, text, "out of page")
            if text in headings and y0 < 100:
                center = (x0 + x1) / 2
                assert abs(center - (width / 2 + 7.5 * 72 / 25.4)) < 3, (i, text, center, "heading alignment")
        foot = [l for l in lines if l[0] == str(i) and l[3] > 770]
        if seen_contents:
            assert len(foot) == 1, (i, "missing or duplicate page number")
            assert abs((foot[0][1] + foot[0][2]) / 2 - width / 2) < 2, (i, "footer not centred")
            numbered += 1
        # The appendix heading is three consecutive lines, not three blocks.
        for j, l in enumerate(lines):
            if l[0].startswith("ПРИЛОЖЕНИЕ ") and l[3] < 100:
                assert j + 2 < len(lines), (i, "Incomplete appendix heading")
                status, title = lines[j + 1:j + 3]
                assert status[0] in ("(справочное)", "(обязательное)", "(рекомендуемое)"), (i, "Invalid appendix status")
                first_gap = status[3] - l[3]
                second_gap = title[3] - status[3]
                assert abs(first_gap - second_gap) < 2 and 12 < first_gap < 28, (i, "Appendix heading spacing", first_gap, second_gap)
        if any(l[0] == "СОДЕРЖАНИЕ" for l in lines):
            seen_contents = True
    assert seen_contents and numbered, "Missing contents or numbered body"
    fonts = subprocess.check_output(["pdffonts", str(pdf)], text=True)
    assert any(f in fonts for f in ("LiberationSerif", "TimesNewRoman", "PTAstraSerif")), "No Times-compatible serif"
    if fixture:
        def find(prefix):
            return next(l for l in lines_all if l[0].startswith(prefix))
        a, b = find("Проверка интервала:"), find("Вторая строка.")
        assert abs(b[3] - a[3] - 20.92) < .5, "Incorrect body baseline"
        a, b = find("Рисунок 1"), find("интервала в двух")
        assert abs(b[3] - a[3] - 16.74) < .6, "Incorrect caption baseline"
        a = find("Размер таблицы")
        assert a[4] - a[3] < 12.5, "Table text not reduced"
    print(f"{pdf}: {len(pages)} pages; layout checks passed")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pdf", type=Path)
    p.add_argument("--fixture", action="store_true")
    args = p.parse_args()
    check(args.pdf, args.fixture)
