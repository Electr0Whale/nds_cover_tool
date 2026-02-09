# NDS Cover Sync Tool / NDS 封面自动同步工具

A specialized Python utility for NDS enthusiasts to automatically extract **Game TIDs** from ROMs, match them with regional boxart databases, and generate standardized covers for flashcarts or emulators.

这是一个专门为 NDS 爱好者设计的 Python 小工具。它能自动从 ROM 文件中提取 **TID (游戏编号)**，并与不同地区的封面库进行匹配，为烧录卡或模拟器生成统一尺寸的封面图。

---

## 🚀 Main Features / 主要功能

* **TID Extraction**: Automatically reads the 4-character Game ID from the NDS header (`0x0C`).
* **TID 提取**：自动读取 NDS 文件头（偏移量 `0x0C`）处的 4 位游戏识别码。


* **Regional Priority Matching**: Searches for covers across multiple regions (EN, US, JA) in order of preference.
* **多地区匹配**：按优先级在不同地区文件夹（英、美、日）中检索对应封面。


* **Auto-Resizing**: Batch resizes covers to a specified resolution (default: 128x115) with stretching support.
* **自动缩放**：批量将封面调整至指定分辨率（默认 128x115），支持拉伸填充。


* **Database Integration**: Matches TID with official game titles using `dstdb.txt`.
* **数据库关联**：结合 `dstdb.txt` 对照表，自动获取游戏的正式中文/英文名称。


* **Reporting**: Generates a detailed XML log for matched games and a TXT list for missing covers.
* **生成报告**：生成已匹配游戏的 XML 对照表，以及缺失封面的 TID 汇总报告，方便手动补全。



---

## 📂 Directory Structure / 目录结构

Ensure your local folder is organized as follows before running the script:
运行脚本前，请确保目录结构如下：

```text
.
├── nds_cover_tool.py    # The script / 脚本本体
├── dstdb.txt            # GameID database / 数据库文件
├── NDS_Boxart.psd       # Template for DIY covers / 封面制作模板
├── EN/                  # Europe covers / 英国(欧洲)封面目录
├── JA/                  # Japan covers / 日本封面目录
├── US/                  # USA covers / 美国封面目录
└── [Your ROMs]          # Folder containing .nds files / 你的ROM文件夹

```

---

## 🛠️ Installation & Usage / 安装与使用

### 1. Prerequisites / 前置条件

You need Python installed. Install the image processing library:
确保已安装 Python，并安装图像处理库：

```bash
pip install Pillow

```

### 2. Run the Script / 运行脚本

```bash
python nds_cover_tool.py

```

1. **Select ROM Folder**: Choose where your `.nds` files are stored.
2. **Select Output Folder**: Choose where the processed covers and reports should be saved.
3. **选择 ROM 目录**：选择包含 `.nds` 文件的文件夹。
4. **选择输出目录**：选择处理后的封面图和报告文件的存放位置。

---

## 🎨 PSD Template / PSD 模板说明

The included **`NDS_Boxart.psd`** is a high-quality template designed for manual cover creation. If a cover is missing from the database, you can use this template to create a matching one, ensuring the output remains consistent with the rest of your collection.

仓库内附带的 **`NDS_Boxart.psd`** 是一个高质量的封面模板。如果部分游戏在数据库中缺失，你可以使用此模板自制封面，以保证你的收藏集在视觉上保持高度统一。
