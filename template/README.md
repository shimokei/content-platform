# 【プロダクト名】

あそびば（集客コンテンツ生成プラットフォーム）のプロダクト1個分のリポジトリ雛形。
このリポジトリ単体で GitHub Pages に公開される（公開URLは `https://shimokei.github.io/<リポジトリ名>/`）。

## 構造

```
├── index.html                  # プロダクト本体（トップページ1枚構成）
├── assets/
│   ├── common.css              # あそびば共通スタイル
│   └── analytics.js            # アクセス計測の差し込み口（現状プレースホルダ・外部送信なし）
└── .github/workflows/pages.yml # push → チェック → GitHub Pages 自動デプロイ
```

## 作り方

1. `index.html` の【プロダクト名】【説明】を書き換え、本体（診断・ミニゲーム等）を作り込む。
   共通CSS `assets/common.css` と計測 `assets/analytics.js` の参照はそのまま使う。
2. ローカルで表示確認する:
   ```bash
   python3 -m http.server 8000   # http://localhost:8000
   ```
3. コミットして `main` へ push する → GitHub Actions が自動でチェック＆Pagesへ公開する。
4. ハブ（content-platform）の `assets/items.json` に、このプロダクトのURLを登録すると
   ハブのトップ一覧に載る。

## アクセス計測について

- `assets/analytics.js` が差し込み口。計測IDを設定するまでは **何も送信しない**。
- イベントを送りたいときは `window.cpTrack("event_name", {...})` を使う。
