# content-platform — あそびば（集客コンテンツのハブ／リンク集）

Webで耳目を集めるコンテンツ（診断・ミニゲームなど）を量産して公開するための土台。
**1プロダクト = 1リポジトリ = 専用URL** が原則で、このリポジトリは各プロダクトへの
リンク集（ハブ）として機能する。公開先は **GitHub Pages**。
頭脳・MCPは将来VM側へ足す（設計は `docs/mcp-design.md`）。

> 状態（2026-12-27）: ハブ公開済み https://shimokei.github.io/content-platform/
> プロダクト第1号「週末ドライブ適性診断」は専用リポジトリへ移行済み:
> https://shimokei.github.io/weekend-drive-shindan/

## 構造

```
content-platform/               # ハブ（リンク集）
├── index.html                  # トップページ（リンク集。一覧は assets/items.json から自動生成）
├── assets/
│   ├── common.css              # 全プロダクト共通スタイル（テンプレート経由で各リポジトリへ配布）
│   ├── analytics.js            # アクセス計測の差し込み口（現状プレースホルダ・外部送信なし）
│   └── items.json              # プロダクト台帳（各エントリは専用URLへのリンク）
├── template/                   # 新規プロダクト用リポジトリ雛形
│   ├── index.html              #   トップページ1枚構成
│   ├── assets/                 #   共通CSS・計測プレースホルダ
│   ├── .github/workflows/      #   Pages自動デプロイ
│   └── README.md               #   雛形側の手順
├── tools/
│   ├── new_item.py             # 公開済みプロダクトを台帳（items.json）に登録する
│   └── check.py                # 構造チェック（CIでも実行される）
├── .github/workflows/pages.yml # push → チェック → GitHub Pages 自動デプロイ
└── docs/mcp-design.md          # 将来のMCP窓口の設計メモ（実装はまだ）
```

## プロダクト一覧

| プロダクト | 専用URL | リポジトリ |
|---|---|---|
| 週末ドライブ適性診断 | https://shimokei.github.io/weekend-drive-shindan/ | https://github.com/shimokei/weekend-drive-shindan |

## 新規プロダクトの作り方（テンプレートから）

1. **テンプレートからリポジトリを作成する**
   ```bash
   # template/ の中身を新しいディレクトリへコピーして土台にする
   cp -r template/ ~/workspace/<new-slug>/
   cd ~/workspace/<new-slug>
   git init -b main
   gh repo create <new-slug> --public
   git remote add origin https://github.com/shimokei/<new-slug>.git
   ```
   （`<new-slug>` は英小文字・数字・ハイフン。公開URLは `https://shimokei.github.io/<new-slug>/` になる）
2. **中身を差し替える**: `index.html` の【プロダクト名】【説明】を書き換え、本体を作り込む。
   ローカル確認は `python3 -m http.server 8000`。
3. **push して自動公開する**:
   ```bash
   git add -A && git commit -m "初版" && git push -u origin main
   gh api -X POST repos/shimokei/<new-slug>/pages -f build_type=workflow   # 初回のみ（Pages有効化）
   ```
   以後の更新は push するだけで GitHub Actions が自動でチェック＆Pagesへ公開する。
4. **ハブに登録する**（このリポジトリで）:
   ```bash
   python3 tools/new_item.py <new-slug> \
     --title "○○診断" --type 診断 --description "一覧に出る短い説明" \
     --url "https://shimokei.github.io/<new-slug>/"
   python3 tools/check.py   # 構造チェック
   ```
   コミットして `main` へ push すれば、ハブのトップ一覧に新しいプロダクトが載る。

## アクセス計測について

- `assets/analytics.js` が全プロダクト共通の差し込み口（テンプレートにも同梱）。
- 計測ID（`window.CP_MEASUREMENT_ID` または analytics.js 内の `DEFAULT_MEASUREMENT_ID`）を
  設定するまでは **何も送信しない**。
- 生成物側でイベントを送りたいときは `window.cpTrack("event_name", {...})` を使う。
- 計測を始めるタイミングで、analytics.js の1箇所だけを変更する。

## 公開（ハブの初回セットアップ）※実施済み

1. GitHub にログインする（`gh auth login`、workflow スコープが必要）。
2. リポジトリを作成してこのディレクトリを push する。
3. リポジトリ設定で Pages の公開元を「GitHub Actions」にする。
4. `main` への push で自動デプロイされることを確認する。
