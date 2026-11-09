# NDS Cover Sync (`nds-covers`)

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Nintendo%20DS-e60012.svg?style=flat-square" alt="Platform">
  <img src="https://img.shields.io/badge/Language-Python%203-3776ab.svg?style=flat-square" alt="Python 3">
  <img src="https://img.shields.io/badge/Library-Pillow-yellow.svg?style=flat-square" alt="Pillow">
  <img src="https://img.shields.io/badge/Output-Standardized%20Boxart%20(128x115)-success.svg?style=flat-square" alt="Output">
</p>

[中文说明](#中文说明) · [English](#english)

---

## 中文说明

自动读取 Nintendo DS ROM 二进制文件头中的 4 字符游戏代号 (TID)，跨地区图库检索匹配封面，并为 AK2i、R4、DSTwo 等烧录卡内核或模拟器生成统一分辨率标称封面的自动化 Python 工具。

### 核心特性

- **直接解析头部**：从 `.nds` 文件头偏移 `0x0C` 处读取标准 4 字符 Game TID（仅读取文件头，零写入，安全无损）；
- **跨区域封面匹配**：按 `EN` $\to$ `US` $\to$ `JA` 优先级自动检索对应 `<TID>.png` 封面图样；
- **自适应重采样裁切**：默认将匹配到的游戏封面规整缩放为 `128 × 115` 标称分辨率并输出；
- **本地标题数据库**：附带离线 `dstdb.txt` 检索字典，自动输出对齐报告与封面缺失报表；
- **补漏工模模板**：内置 `NDS_Boxart.psd`，方便为冷门或汉化改版游戏手工快速排版生成缺失封面。

### 目录与工作区布局

```text
nds-covers/
├── nds_cover_tool.py             # 核心批处理脚本
├── dstdb.txt                     # NDS TID 与游戏全称对照索引库
├── NDS_Boxart.psd                # 封面手工复刻 Photoshop 分层源模板
├── EN/                           # 欧版封面源库 (按需放置)
├── US/                           # 美版封面源库 (按需放置)
├── JA/                           # 日版封面源库 (按需放置)
└── README.md
```

### 快速开始

```powershell
# 1. 克隆仓库并安装 Pillow
git clone https://github.com/Electr0Whale/nds-covers.git
cd nds-covers
python -m pip install Pillow

# 2. 启动封面同步工具
python nds_cover_tool.py
```

运行后将弹出文件夹选择对话框，依次指定待处理的 ROM 文件夹和封面输出目标文件夹即可完成批量生成。

---

## English

A Python automation utility that inspects the 4-character TID from Nintendo DS ROM headers, retrieves matched regional `<TID>.png` boxart, and generates standardized thumbnails for flashcart kernels (AK2i, Wood R4, SuperCard DSTwo) and frontend emulators.

### Workflow
1. Extracts TID from ROM header offset `0x0C` without modifying the ROM.
2. Performs multi-region fallback lookup (`EN` -> `US` -> `JA`).
3. Resizes output boxart to standardized `128 × 115` pixels.
4. Generates batch matching logs and identifies missing cover art.
