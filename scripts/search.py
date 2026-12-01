"""Search the lecture transcripts and slide text for a topic.

Usage:
    python -X utf8 search.py 硬币 [腐蚀 ...] [--ctx 3] [--src subs|slides|all] [--date 10-21] [--max 40]

Several keywords are OR-ed. Common ASR misspellings are expanded automatically
(e.g. 阈值 also matches 预值/玉子/域值), because the transcripts are raw speech recognition.
"""
import argparse
import glob
import os
import re

# 作者本机课堂字幕目录；他人复用时请修改此路径，或设置环境变量 DIP_SUBS_DIR
# 若本地没有原始字幕，运行时加 `--src slides` 仍可检索内置课件文字
SUBS = os.environ.get('DIP_SUBS_DIR', r'D:\爱学习\课程\大三上\数字图像\资料\其他文件\课堂字幕')
SLIDES = os.path.join(os.path.dirname(__file__), '..', 'references', 'slides')

ALIASES = {
    '阈值': '阈值|预值|玉子|域值|玉植|与值|欲值|预制|预知|滤纸|移植',
    '形态学': '形态学|心态学|青苔学|行丹雪|形态雪|新开学|氢态学|请态学',
    '腐蚀': '腐蚀|辅食|辅时|扶持|服饰|复式|俯视|复蚀|辐蚀',
    '膨胀': '膨胀|碰撞|蓬胀|碰胀|膨大',
    '连通': '连通|联通|零动|连同|连空气',
    '开运算': '开运算|开操作|开预算|开用算',
    '闭运算': '闭运算|闭操作|必运算|并运算|避运算|避用算',
    '结构元': '结构元|结构员|结构源',
    'otsu': 'otsu|大津|去山皂|欧苏|大金',
    '硬币': '硬币|钱币|一元|五角|一角',
    '细胞': '细胞|系泊',
    '中值': '中值|中指|中职|种植|中资',
    '均值': '均值|种植|中资|增制',
    '分割': '分割|分隔|分歌|风格|方格|分格|峰哥',
    '考试': '考试|考题|考的|开学考试',
    '直方图': '直方图|脂肪图|脂肪库|脂肪部|脂肪多|脂肪凸',
    '椒盐': '椒盐|交易噪声|教研噪声|胶原噪声|校验噪声|交烟',
    '拉普拉斯': '拉普拉斯|拉帕斯|拉筷子|拿筷子|拉布拉兹',
    '零交叉': '零交叉|零轴叉|零九叉|零周叉|零轴三',
    'canny': 'canny|看算子|开算子|看窗子',
    'hough': 'hough|霍夫|互互变化|负负变化|互负变化',
    '分水岭': '分水岭|风碎点|分碎脸|风水岭',
    'top-hat': 'top-hat|tophat|top 拍摄|托部 had|白帽|黑帽',
    '纹理': '纹理|伦理|门理|蒙利',
    '共生矩阵': '共生矩阵|工程矩阵|共振矩阵|工证局证',
    'lbp': 'lbp|局部二值模式|局部二级模式|lbd|lpb',
    'hsi': 'hsi|his|agsi|igsi|ihsi',
    '伪彩色': '伪彩色|微彩色|维彩色',
    'pca': 'pca|主成分|主分量|主风量|pcr',
    '基底': '基底|基地|肌底|针灸基地|正酒基地',
    '眼底': '眼底|岩底|年底|阴力图像',
    '病灶': '病灶|冰症|编造|兵种',
}


def pattern(words):
    parts = [ALIASES[w.lower()] if w.lower() in ALIASES else re.escape(w) for w in words]
    return re.compile('|'.join(parts), re.I)


def search_subs(pat, ctx, date, limit):
    hits = 0
    for f in sorted(glob.glob(os.path.join(SUBS, '*.txt'))):
        name = os.path.basename(f)[:15]  # 2026-10-21_1050
        if date and date not in name:
            continue
        lines = [l.rstrip() for l in open(f, encoding='utf-8')]
        idx = [i for i, l in enumerate(lines) if pat.search(l)]
        if not idx:
            continue
        print(f'##### {name}  ({len(idx)} 处)')
        prev = -99
        for i in idx:
            lo, hi = max(0, i - ctx), min(len(lines), i + ctx + 1)
            if lo > prev + 1:
                print('--')
            for j in range(max(lo, prev + 1), hi):
                print(('>> ' if j == i else '   ') + lines[j])
            prev = hi - 1
            hits += 1
            if hits >= limit:
                print(f'... 已达 --max {limit}，缩小关键词或加 --date')
                return


def search_slides(pat, limit):
    hits = 0
    for f in sorted(glob.glob(os.path.join(SLIDES, 'PPT-*.txt')),
                    key=lambda p: int(re.search(r'PPT-(\d+)', p).group(1))):
        page = None
        for line in open(f, encoding='utf-8'):
            if line.startswith('=== '):
                page = line.strip('= \n')
                continue
            if page and pat.search(line):
                print(f'{page} | {line.strip()[:100]}')
                page = None  # one line per page is enough
                hits += 1
                if hits >= limit:
                    print(f'... 已达 --max {limit}')
                    return


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('words', nargs='+')
    ap.add_argument('--ctx', type=int, default=3)
    ap.add_argument('--src', choices=['subs', 'slides', 'all'], default='all')
    ap.add_argument('--date', default='')
    ap.add_argument('--max', type=int, default=40)
    a = ap.parse_args()
    pat = pattern(a.words)
    if a.src in ('slides', 'all'):
        print('======== 课件文字 ========')
        search_slides(pat, a.max)
    if a.src in ('subs', 'all'):
        print('======== 课堂字幕 ========')
        search_subs(pat, a.ctx, a.date, a.max)


if __name__ == '__main__':
    main()
