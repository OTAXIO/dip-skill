# dip-exam-teacher

上海交通大学 2026 秋《数字图像处理与模式分析》（王利生老师）随堂开卷考答题 Agent Skill。

本 Skill 已内置蒸馏好的全部核心备考资料：40 节课堂字幕逐节要点（含 11-30 考前串讲）、字幕—课件逐页对齐表、21 类课上例题与卷面答法、概念题速查表、老师评分偏好与扣分红线，以及 PPT-1 至 PPT-11 逐页文字与整页图片人工配文。

## 开箱即用说明

- **无需原始 PPT PDF 和课堂字幕**：仓库内的 `SKILL.md` 和 `references/` 已经完整自包含，直接安装后即可用于考场/复习答题、认图查页、查老师偏好和知识点。
- **可选本地脚本**：仅当你需要全文检索原始课堂字幕（`scripts/search.py`）或把原始课件 PDF 某页渲染成 PNG 亲眼看图（`scripts/render_page.py`）时，才需要配置本机路径。

## 安装方式

将本仓库克隆到你的 Agent 对应 `skills` 目录（目录名建议保持为 `dip-exam-teacher`）：

- **Antigravity / Gemini**：
  ```bash
  git clone https://github.com/OTAXIO/dip-skill.git ~/.gemini/config/skills/dip-exam-teacher
  ```
- **Claude Code**：
  ```bash
  git clone https://github.com/OTAXIO/dip-skill.git ~/.claude/skills/dip-exam-teacher
  ```
- **其他支持 `SKILL.md` 的 Agent**：克隆到其自定义 skills 目录即可自动发现。

## 本机路径说明与修改（仅使用脚本时需要）

Skill 内保留了作者本机的几个默认路径，如你需要运行脚本查原始字幕或渲染 PDF，请按需替换为自己的本机路径（或通过环境变量覆盖，无需改代码）：

| 用途 | 作者默认路径 | 所在位置 | 他人使用如何修改 |
|---|---|---|---|
| 原始课堂字幕目录（40 个 `.txt`） | `D:\爱学习\课程\大三上\数字图像\资料\其他文件\课堂字幕` | `SKILL.md`、`scripts/search.py`、`references/lecture-log.md` | 设置环境变量 `DIP_SUBS_DIR`，或修改 `scripts/search.py` 中的 `SUBS`；若无字幕，运行 `search.py` 时加 `--src slides` 只搜内置课件文字 |
| 原始课件 PDF 目录（`PPT-1`–`PPT-11`） | `D:\爱学习\课程\大三上\数字图像\资料\课件` | `SKILL.md`、`scripts/render_page.py` | 设置环境变量 `DIP_SLIDES_DIR`，或修改 `scripts/render_page.py` 中的 `SRC` |
| 含 PyMuPDF 的 Python 路径 | `D:\Basement\Miniconda3\python.exe` | `SKILL.md`、`scripts/render_page.py` | 替换为你本机已安装 `pymupdf`（`pip install pymupdf`）的 `python` 路径 |
| 本地课程笔记（非必需） | `D:\爱学习\课程\大三上\数字图像\资料\笔记` | `SKILL.md` | 仅作作者参考链接，可忽略或替换为自己的笔记目录 |

## 如何使用

### 1. 在对话中直接调用

安装后直接向 Agent 提问（或显式输入 `/dip-exam-teacher`），例如：
- 贴出一张题图或课件原图，问：**“这道题怎么写处理思路？按老师偏好给能直接抄卷面的答案”**
- 问概念/红线题：**“拉普拉斯零交叉有哪些易错点？老师怎么评价 Canny 和 LoG？”**
- 查出处：**“PPT-6 p52 硬币题老师课上原话怎么点评学生方案的？”**

Agent 会自动按 `SKILL.md` 流程：认图 → 查 `lecture-map.md` / `class-problems.md` → 对齐 `teacher-preferences.md` → 按卷面四步模板直接输出答案。

### 2. 手动运行辅助脚本（可选）

```bash
# 仅检索仓库内置的 PPT-1~11 逐页文字（无需本地字幕）
python -X utf8 scripts/search.py top-hat --src slides

# 检索原始课堂字幕（需配置 DIP_SUBS_DIR 或修改 search.py，内置常见语音识别错字扩展）
python -X utf8 scripts/search.py 硬币 腐蚀 --date 10-21

# 将指定 PPT 页渲染为 PNG 到系统临时目录 %TEMP%/dip-slides/（需安装 pymupdf 并配置 DIP_SLIDES_DIR）
python -X utf8 -W ignore scripts/render_page.py 6 52
```

## 目录结构

```text
dip-exam-teacher/
├── SKILL.md                          # Skill 主指令、答题模板与高频偏好速查
├── README.md                         # 本使用说明
├── references/
│   ├── exam-scope.md                 # 考试形式、题型占比与 PPT-1~11 权重
│   ├── teacher-preferences.md        # 评分逻辑、卷面写法、各环节偏好与扣分红线
│   ├── class-problems.md             # 22 类课上讲过的典型处理题与开放题答法（18–21 为 ★ 页补充，22 为 11-30 课间答疑）
│   ├── concepts.md                   # 概念题速查：平滑/分割/边缘/形态学/纹理/颜色/PCA/图像基础对比表
│   ├── other-methods.md              # 其他常见解法：教材、经典文献、常用库的做法，按任务对应例题编号
│   ├── slide-figures.md              # PPT-1~11 整页图片页人工配文与 ★ 重点标记
│   ├── lecture-log.md                # 全部 40 节课堂字幕逐节要点（含 11-30 串讲）、修订记录与待核实项
│   ├── lecture-map.md                # 按节次 / 按课件页段的双向对齐索引表
│   └── slides/
│       ├── slide-index.md            # PPT-1~11 逐页摘要索引
│       └── PPT-1.txt ~ PPT-11.txt    # 课件逐页提取文字
└── scripts/
    ├── search.py                     # 字幕与课件关键词检索（含 ASR 错字同义扩展）
    └── render_page.py                # 课件 PDF 页面渲染为 PNG
```
