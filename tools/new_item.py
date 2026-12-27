#!/usr/bin/env python3
"""新しい生成物（診断・ミニゲーム等）の雛形を作るスクリプト。

使い方:
    python3 tools/new_item.py <slug> --title "タイトル" --type 診断 \
        --description "一覧に出る短い説明"

やること:
    1. items/<slug>/index.html に雛形ページを作成（共通CSS・計測スクリプト参照済み）
    2. assets/items.json の先頭にエントリを追加（一覧の先頭＝新着順になる）

slug は英小文字・数字・ハイフンのみ。
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

TEMPLATE = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | あそびば</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="../../assets/common.css">
<script src="../../assets/analytics.js"></script>
</head>
<body>
<div class="cp-wrap">
  <p><a class="cp-back" href="../../">← あそびば トップへ</a></p>
  <div class="cp-card">
    <span class="cp-tag">{type}</span>
    <h2>{title}</h2>
    <p>{description}</p>
    <p class="cp-meta">ここにコンテンツ本体を作ります。</p>
  </div>
  <footer class="cp-footer">あそびば</footer>
</div>
</body>
</html>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--title", required=True)
    ap.add_argument("--type", default="診断", dest="type")
    ap.add_argument("--description", required=True)
    args = ap.parse_args()

    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", args.slug):
        print("ERROR: slug は英小文字・数字・ハイフンのみです", file=sys.stderr)
        return 1

    dest_dir = ROOT / "items" / args.slug
    if dest_dir.exists():
        print(f"ERROR: items/{args.slug} は既に存在します", file=sys.stderr)
        return 1
    dest_dir.mkdir(parents=True)
    (dest_dir / "index.html").write_text(
        TEMPLATE.format(title=args.title, type=args.type, description=args.description),
        encoding="utf-8",
    )

    items_path = ROOT / "assets" / "items.json"
    data = json.loads(items_path.read_text(encoding="utf-8"))
    data.setdefault("items", []).insert(0, {
        "slug": args.slug,
        "title": args.title,
        "description": args.description,
        "type": args.type,
        "date": datetime.date.today().isoformat(),
    })
    items_path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"created items/{args.slug}/index.html and registered in assets/items.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
