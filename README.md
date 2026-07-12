# NDS Cover Sync

[中文](#中文说明) · [English](#english)

## 中文说明

从 Nintendo DS ROM 头读取四字符 TID，在地区封面目录中匹配图片，并为烧录卡或模拟器生成统一尺寸封面的 Python 工具。

### 功能

- 从 ROM 文件头偏移 `0x0C` 读取四字符 TID；
- 按 `EN`、`US`、`JA` 的顺序匹配 `<TID>.png`；
- 默认把封面调整为 `128 × 115`；
- 使用 `dstdb.txt` 为 TID 匹配游戏标题；
- 输出匹配报告和缺失封面列表；
- 附带 `NDS_Boxart.psd`，用于手工制作缺失封面。

### 使用

需要 Python 3 和 Pillow：

```powershell
python -m pip install Pillow
python .\nds_cover_tool.py
```

脚本会依次要求选择 ROM 目录和输出目录。封面资源目录应位于脚本旁边：

```text
.
├── nds_cover_tool.py
├── dstdb.txt
├── NDS_Boxart.psd
├── EN\
├── US\
└── JA\
```

处理前请保留原始封面和输出目录备份。脚本读取 ROM 头信息，但不会修改 ROM 文件。

## English

Python utility that reads the four-character TID from Nintendo DS ROM headers,
matches regional `<TID>.png` artwork, and writes consistently sized covers for
flashcarts or emulators.

Install Pillow and run `python .\nds_cover_tool.py`. The script reads cover
sources from `EN`, `US`, and `JA` directories, uses `dstdb.txt` for title
lookup, and includes `NDS_Boxart.psd` for manually creating missing artwork.
