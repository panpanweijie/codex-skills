#!/usr/bin/env python3
"""
检测知识库中各文件夹的新增图片（对比逐图识别明细.md中已有记录）。

用法：
  python detect_new_images.py /path/to/知识库
  python detect_new_images.py /path/to/知识库 --folder "亮度相关/AE 评估模型"
  python detect_new_images.py /path/to/知识库 --json

输出：
  - 默认：按文件夹列出新增图片数量和文件名
  - --json：JSON格式，便于程序消费

规则：
  - 跳过 _压缩版_2048_q95、_拼图输出、其他、_drive_download 等派生目录
  - 明细文件中 ## filename 前缀匹配（忽略扩展名大小写差异）
"""

import os
import re
import json
import argparse
import sys
from pathlib import Path

SKIP_DIRS = {
    "_压缩版_2048_q95", "_compressed_2048_q95",
    "_拼图输出", "_drive_download",
    "其他", ".system", ".git", "__pycache__"
}
IMG_EXTS = {".jpg", ".jpeg", ".png", ".heic", ".bmp", ".gif", ".tiff", ".webp"}


def get_image_files(folder: Path) -> list[str]:
    """返回文件夹中所有图片文件名（排序后）"""
    imgs = []
    for f in folder.iterdir():
        if f.is_file() and f.suffix.lower() in IMG_EXTS and not f.name.startswith("._"):
            imgs.append(f.name)
    return sorted(imgs)


def get_recorded_stems(detail_path: Path) -> set[str]:
    """从逐图识别明细.md中提取已记录的文件名主干（忽略扩展名）"""
    stems = set()
    if not detail_path.exists():
        return stems
    with open(detail_path, "r", encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^##\s+(.+)$", line)
            if m:
                stem = os.path.splitext(m.group(1).strip())[0].lower()
                stems.add(stem)
    return stems


def scan_kb(root: Path, target_folder: str | None = None) -> list[dict]:
    """扫描知识库，返回有新增图片的文件夹列表"""
    results = []

    for dirpath, dirnames, filenames in os.walk(root):
        # 过滤跳过目录
        dirnames[:] = [
            d for d in dirnames
            if d not in SKIP_DIRS and not d.startswith(".")
        ]

        imgs = get_image_files(Path(dirpath))
        if not imgs:
            continue

        # 如果指定了目标文件夹，只处理匹配的
        rel = os.path.relpath(dirpath, root)
        if target_folder and not rel.startswith(target_folder):
            continue

        detail_path = Path(dirpath) / "逐图识别明细.md"
        recorded = get_recorded_stems(detail_path)

        new_imgs = [img for img in imgs
                    if os.path.splitext(img)[0].lower() not in recorded]

        if new_imgs:
            results.append({
                "folder": rel,
                "total": len(imgs),
                "recorded": len(recorded),
                "new_count": len(new_imgs),
                "new_images": new_imgs,
                "has_detail": detail_path.exists(),
            })

    return results


def main():
    parser = argparse.ArgumentParser(description="检测知识库新增图片")
    parser.add_argument("root", help="知识库根目录路径")
    parser.add_argument("--folder", default=None, help="只检测指定文件夹（相对路径）")
    parser.add_argument("--json", action="store_true", help="JSON格式输出")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"错误：目录不存在 {root}", file=sys.stderr)
        sys.exit(1)

    results = scan_kb(root, args.folder)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        if not results:
            print("所有文件夹均无新增图片。")
            return

        total_new = sum(r["new_count"] for r in results)
        print(f"共 {len(results)} 个文件夹有新增，合计 {total_new} 张新图片：\n")

        for r in results:
            existing = "有明细" if r["has_detail"] else "新文件夹"
            sample = ", ".join(r["new_images"][:5])
            more = f" ...等" if r["new_count"] > 5 else ""
            print(f"[{existing}] {r['folder']}")
            print(f"  总计{r['total']}张, 新增{r['new_count']}张: {sample}{more}")
            print()


if __name__ == "__main__":
    main()