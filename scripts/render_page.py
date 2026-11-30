"""Render slide pages to PNG so an agent can look at the original figure.

Usage (needs PyMuPDF, e.g. `pip install pymupdf`; replace python path with your own):
    D:\\Basement\\Miniconda3\\python.exe -X utf8 -W ignore render_page.py 6 52 [53 ...] [--dpi 110]

Prints the path of each PNG, written to %TEMP%\\dip-slides\\PPT-<n>_p<page>.png.
"""
import argparse
import glob
import os
import re
import tempfile

try:
    import pymupdf as fitz
except ImportError:
    import fitz

# 作者本机课件 PDF 目录（需包含 PPT-1 ~ PPT-11 的 PDF）；他人复用时请修改此路径，或设置环境变量 DIP_SLIDES_DIR
SRC = os.environ.get('DIP_SLIDES_DIR', r'D:\爱学习\课程\大三上\数字图像\资料\课件')
OUT = os.path.join(tempfile.gettempdir(), 'dip-slides')


def find_pdf(n):
    for pdf in glob.glob(os.path.join(SRC, '*.pdf')):
        m = re.search(r'PPT-(\d+)', os.path.basename(pdf))
        if m and int(m.group(1)) == n:
            return pdf
    raise SystemExit(f'没有找到 PPT-{n}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ppt', type=int)
    ap.add_argument('pages', type=int, nargs='+')
    ap.add_argument('--dpi', type=int, default=110)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    doc = fitz.open(find_pdf(a.ppt))
    for p in a.pages:
        if not 1 <= p <= doc.page_count:
            print(f'PPT-{a.ppt} 只有 {doc.page_count} 页，跳过 p{p}')
            continue
        path = os.path.join(OUT, f'PPT-{a.ppt}_p{p}.png')
        doc[p - 1].get_pixmap(dpi=a.dpi).save(path)
        print(path)


if __name__ == '__main__':
    main()
