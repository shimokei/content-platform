#!/usr/bin/env python3
"""content-platform 簡易チェック（CIでもローカルでも使う）。

- assets/items.json が正しいJSONで、items がリストであること
- url を持つエントリ（別リポジトリのプロダクト）は url が https であること
- url を持たないエントリは items/<slug>/index.html が存在すること
- トップページ index.html が存在すること
- 各生成物ページが共通CSSと計測スクリプトを参照していること（警告のみ）

使い方: python3 tools/check.py   （リポジトリのルートから実行）
終了コード: 0=OK / 1=エラーあり
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []
warnings = []


def main() -> int:
    index = ROOT / "index.html"
    if not index.exists():
        errors.append("index.html がありません")

    items_json = ROOT / "assets" / "items.json"
    if not items_json.exists():
        errors.append("assets/items.json がありません")
        items = []
    else:
        try:
            data = json.loads(items_json.read_text(encoding="utf-8"))
            items = data.get("items", [])
            if not isinstance(items, list):
                errors.append("items.json の items がリストではありません")
                items = []
        except json.JSONDecodeError as e:
            errors.append(f"items.json が不正なJSONです: {e}")
            items = []

    seen = set()
    for it in items:
        slug = it.get("slug", "")
        if not slug:
            errors.append(f"slug が空のエントリがあります: {it}")
            continue
        if slug in seen:
            errors.append(f"slug が重複しています: {slug}")
        seen.add(slug)
        for key in ("title", "description", "type", "date"):
            if not it.get(key):
                warnings.append(f"{slug}: items.json に {key} がありません")
        url = it.get("url", "")
        if url:
            # 別リポジトリで公開しているプロダクト: ローカルにページは無い
            if not url.startswith("https://"):
                errors.append(f"{slug}: url は https で始めてください: {url}")
            continue
        page = ROOT / "items" / slug / "index.html"
        if not page.exists():
            errors.append(f"items/{slug}/index.html がありません")
        else:
            html = page.read_text(encoding="utf-8")
            if "assets/common.css" not in html:
                warnings.append(f"{slug}: 共通CSS (assets/common.css) を参照していません")
            if "assets/analytics.js" not in html:
                warnings.append(f"{slug}: 計測スクリプト (assets/analytics.js) を参照していません")

    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    if errors:
        print(f"check FAILED ({len(errors)} errors)")
        return 1
    print(f"check OK ({len(items)} items)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
