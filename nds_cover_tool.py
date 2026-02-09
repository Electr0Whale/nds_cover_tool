import os
import glob
import struct
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import xml.etree.ElementTree as ET
from xml.dom import minidom

# ================= 配置区域 =================
# NDS头文件中TID的标准偏移量通常是 0x0C (12)
# 如果你的ROM确实特殊，请修改这里。长度默认为4字节。
TID_OFFSET = 0x0C
TID_LENGTH = 4

# 目标封面尺寸
TARGET_WIDTH = 128
TARGET_HEIGHT = 115

# 封面文件夹优先级 (按列表顺序查找)
COVER_DIRS = ['EN', 'US', 'JA']
DB_FILENAME = 'dstdb.txt'

# ===========================================

def load_dstdb(db_path):
    """读取 dstdb.txt 生成字典 {TID: Title}"""
    db = {}
    if not os.path.exists(db_path):
        print(f"警告: 未找到 {db_path}，将只进行TID匹配，无标题信息。")
        return db
    
    try:
        with open(db_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('TITLES'):
                    continue
                if '=' in line:
                    parts = line.split('=', 1)
                    tid = parts[0].strip()
                    title = parts[1].strip()
                    db[tid] = title
    except Exception as e:
        print(f"读取数据库出错: {e}")
    return db

def get_rom_tid(rom_path):
    """从NDS文件读取TID"""
    try:
        with open(rom_path, 'rb') as f:
            f.seek(TID_OFFSET)
            tid_bytes = f.read(TID_LENGTH)
            # 将字节转换为字符串 (例如 b'A22E' -> 'A22E')
            tid = tid_bytes.decode('ascii', errors='ignore')
            # 过滤掉非字母数字字符，防止非法文件名
            tid = ''.join(c for c in tid if c.isalnum())
            return tid
    except Exception as e:
        print(f"读取ROM失败 {rom_path}: {e}")
        return None

def find_cover_image(tid, base_path):
    """在三个文件夹中查找对应的封面"""
    for folder in COVER_DIRS:
        # 尝试匹配 png (区分大小写的文件系统可能需要注意，这里假设文件名是大写的TID)
        img_path = os.path.join(base_path, folder, f"{tid}.png")
        if os.path.exists(img_path):
            return img_path
    return None

def process_roms():
    # 1. 初始化 GUI 选择文件夹
    root = tk.Tk()
    root.withdraw() # 隐藏主窗口

    print("请选择包含 .nds ROM 文件的文件夹...")
    rom_dir = filedialog.askdirectory(title="选择 NDS ROM 文件夹")
    if not rom_dir:
        return

    print("请选择封面输出文件夹...")
    output_dir = filedialog.askdirectory(title="选择封面输出文件夹")
    if not output_dir:
        return
    
    # 获取脚本所在目录，用于定位 dstdb.txt 和 封面文件夹
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 2. 加载数据库
    print("正在加载数据库...")
    db_path = os.path.join(script_dir, DB_FILENAME)
    game_db = load_dstdb(db_path)

    # 3. 扫描 ROM
    print(f"正在扫描 {rom_dir} ...")
    nds_files = glob.glob(os.path.join(rom_dir, '*.nds'))
    
    matched_list = [] # 存储成功匹配的信息
    unmatched_list = [] # 存储未匹配的信息

    total = len(nds_files)
    processed = 0

    print(f"找到 {total} 个 ROM 文件，开始处理...")

    for rom_path in nds_files:
        processed += 1
        filename = os.path.basename(rom_path)
        tid = get_rom_tid(rom_path)

        if not tid or len(tid) != 4:
            unmatched_list.append({'filename': filename, 'tid': 'INVALID/READ_ERR'})
            print(f"[{processed}/{total}] 跳过 (无效TID): {filename}")
            continue

        # 查找封面
        cover_src = find_cover_image(tid, script_dir)
        
        if cover_src:
            # 处理图片
            try:
                with Image.open(cover_src) as img:
                    # 调整大小 (允许拉伸)
                    img_resized = img.resize((TARGET_WIDTH, TARGET_HEIGHT), Image.Resampling.LANCZOS)
                    
                    # 保存到输出目录
                    out_path = os.path.join(output_dir, f"{tid}.png") # 或者使用 filename.png? 这里按通常习惯保存为 TID.png
                    img_resized.save(out_path)
                    
                    # 记录成功
                    game_title = game_db.get(tid, "Unknown Title")
                    matched_list.append({
                        'filename': filename,
                        'tid': tid,
                        'title': game_title
                    })
                    print(f"[{processed}/{total}] 成功: {tid} - {filename}")
            except Exception as e:
                print(f"ERROR 处理图片 {cover_src}: {e}")
                unmatched_list.append({'filename': filename, 'tid': tid})
        else:
            # 记录未找到封面
            unmatched_list.append({'filename': filename, 'tid': tid})
            print(f"[{processed}/{total}] 未找到封面: {tid} - {filename}")

    # 4. 生成报告
    generate_reports(output_dir, matched_list, unmatched_list)
    
    messagebox.showinfo("完成", f"处理完成！\n成功: {len(matched_list)}\n失败: {len(unmatched_list)}\n报告已生成至输出目录。")

def generate_reports(output_dir, matched, unmatched):
    # 生成 XML (匹配成功的)
    root = ET.Element("GameList")
    for item in matched:
        game = ET.SubElement(root, "Game")
        ET.SubElement(game, "Filename").text = item['filename']
        ET.SubElement(game, "TID").text = item['tid']
        ET.SubElement(game, "Title").text = item['title']
    
    xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
    xml_path = os.path.join(output_dir, "matched_games.xml")
    with open(xml_path, "w", encoding="utf-8") as f:
        f.write(xml_str)

    # 生成 TXT (未匹配的)
    txt_path = os.path.join(output_dir, "missing_covers.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write("=== 未找到封面的 ROM 列表 ===\n")
        f.write("文件名 | TID\n")
        f.write("-" * 40 + "\n")
        for item in unmatched:
            f.write(f"{item['filename']} | {item['tid']}\n")

if __name__ == "__main__":
    process_roms()