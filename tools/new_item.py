#!/usr/bin/env python3
"""新しいプロダクトをハブ（リンク集）の台帳に登録するスクリプト。

プロダクトは「1プロダクト = 1リポジトリ = 専用URL」が原則（template/ 参照）。
プロダクト側のリポジトリを作って公開したあと、このスクリプトで
assets/items.json の先頭に登録すると、ハブのトップ一覧に載る。

使い方:
    python3 tools/new_item.py <slug> --title "タイトル" --type 診断 \
        --description "一覧に出る短い説明" \
        --url "https://shimokei.github.io/<slug>/"

slug は英小文字・数字・ハイフンのみ（リポジトリ名と一致させる）。
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--title", required=True)
    ap.add_argument("--type", default="診断", dest="type")
    ap.add_argument("--description", required=True)
    ap.add_argument("--url", required=True, help="プロダクトの公開URL（https）")
    args = ap.parse_args()

    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", args.slug):
        print("ERROR: slug は英小文字・数字・ハイフンのみです", file=sys.stderr)
        return 1
    if not args.url.startswith("https://"):
        print("ERROR: --url は https で始めてください", file=sys.stderr)
        return 1

    items_path = ROOT / "assets" / "items.json"
    data = json.loads(items_path.read_text(encoding="utf-8"))
    items = data.setdefault("items", [])
    if any(it.get("slug") == args.slug for it in items):
        print(f"ERROR: slug {args.slug} は既に登録されています", file=sys.stderr)
        return 1
    items.insert(0, {
        "slug": args.slug,
        "title": args.title,
        "description": args.description,
        "type": args.type,
        "date": datetime.date.today().isoformat(),
        "url": args.url,
    })
    items_path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"registered {args.slug} ({args.url}) in assets/items.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
