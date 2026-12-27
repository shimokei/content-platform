# content-platform — 集客コンテンツ生成プラットフォーム（土台 v1）

Webで耳目を集めるコンテンツ（診断・ミニゲームなど）を量産して公開するための土台。
公開先は **GitHub Pages**。頭脳・MCPは将来VM側へ足す（設計は `docs/mcp-design.md`）。

> 状態（2026-12-27）: ローカル構築まで完了。GitHub リポジトリ作成・push・Pages有効化は
> 本人の最終確認後に別途行う（まだ公開されていない）。

## 構造

```
content-platform/
├── index.html                  # トップページ（一覧は assets/items.json から自動生成）
├── assets/
│   ├── common.css              # 全ページ共通スタイル
│   ├── analytics.js            # アクセス計測の差し込み口（現状プレースホルダ・外部送信なし）
│   └── items.json              # コンテンツ台帳（一覧はここから描画される）
├── items/
│   └── weekend-drive-shindan/  # 生成物1個 = 1ディレクトリ
│       └── index.html          #   サンプル: 週末ドライブ適性診断
├── tools/
│   ├── new_item.py             # 新しい生成物の雛形を作って台帳に登録する
│   └── check.py                # 構造チェック（CIでも実行される）
├── .github/workflows/pages.yml # push → チェック → GitHub Pages 自動デプロイ
└── docs/mcp-design.md          # 将来のMCP窓口の設計メモ（実装はまだ）
```

## 新しい生成物を追加する手順

1. 雛形を作る:
   ```bash
   python3 tools/new_item.py my-new-shindan \
     --title "○○診断" --type 診断 --description "一覧に出る短い説明"
   ```
   → `items/my-new-shindan/index.html` ができ、`assets/items.json` の先頭に登録される。
2. `items/my-new-shindan/index.html` の本体を作り込む（共通CSS `../../assets/common.css` と
   計測 `../../assets/analytics.js` の参照は雛形に含まれているのでそのまま使う）。
3. ローカルで確認する:
   ```bash
   python3 tools/check.py                 # 構造チェック
   python3 -m http.server 8000            # http://localhost:8000 で表示確認
   ```
4. コミットして `main` へ push する → GitHub Actions が自動でチェック＆Pagesへ公開する。

※ 手作業でディレクトリを作った場合は、`assets/items.json` への登録を忘れないこと
（トップの一覧は items.json が正）。

## アクセス計測について

- `assets/analytics.js` が全ページ共通の差し込み口。
- 計測ID（`window.CP_MEASUREMENT_ID` または analytics.js 内の `DEFAULT_MEASUREMENT_ID`）を
  設定するまでは **何も送信しない**。
- 生成物側でイベントを送りたいときは `window.cpTrack("event_name", {...})` を使う。
- 計測を始めるタイミングで、analytics.js の1箇所だけを変更する。

## 公開（初回セットアップ）

本人の確認後に行う手順:

1. GitHub にログインする（`gh auth login`）。
2. リポジトリを作成してこのディレクトリを push する。
3. リポジトリ設定で Pages の公開元を「GitHub Actions」にする。
4. `main` への push で自動デプロイされることを確認する。
