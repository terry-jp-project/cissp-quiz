# CISSP 4択問題演習アプリ

CISSP 8ドメインを網羅した全1034問の4択問題演習アプリ(フラッシュカード形式)。
出題内容は [tex2e CISSP勉強ノート](https://tex2e.github.io/blog/security/cissp-notes) と
[Qiita CISSP記事](https://qiita.com/kau/items/f6f0dc91fbd2cd042966) を参考に作成した学習用教材です。

## 主な機能

- **全1034問**(8ドメイン別 / 全問に解説つき)
- **テストモード / 練習モード**(練習は正答率に反映されない)
- **ドメイン別の正答率分析**(得意・苦手ドメインの自動判定)
- **マスター機能**(連続3回正解で出題から除外→マスター済み一覧へ)
- **苦手優先出題・誤答復習・ブックマーク**
- **結果出力**(テキストレポート / CSV / JSONバックアップ)
- **ユーザー分け** — 名前ごと(ローカル)またはメールログイン(クラウド)

## 2つの動作モード

このアプリは1枚のHTMLで、`deploy/config.js` の設定有無により自動でモードが切り替わります。

| | ローカルモード | クラウドモード |
|---|---|---|
| 使い方 | `dist/cissp-quiz.html` をブラウザで開くだけ | Vercelにデプロイ + Supabase連携 |
| ログイン | 名前を入力 | メールのマジックリンク(Supabase Auth) |
| 保存先 | ブラウザのlocalStorage | Supabase(端末間で同期) |
| 設定 | 不要 | `deploy/config.js` にSupabaseのURL/anonキー |

## ディレクトリ構成

```
.
├── data/domain1〜8.py    問題データ(概念+手作りシナリオ問題)
├── app_template.html     アプリ本体テンプレート
├── build.py              問題生成+HTML組み立てスクリプト
├── dist/cissp-quiz.html  ← ビルド成果物(ローカル用・単一ファイル)
└── deploy/               ← Vercelデプロイ用一式
    ├── index.html          ビルド成果物(クラウド対応版)
    ├── config.js           Supabaseの接続情報を入れる
    ├── supabase-setup.sql  テーブル+RLSポリシー
    └── README.md           デプロイ手順書
```

## ビルド方法

```bash
python3 build.py
```

`dist/cissp-quiz.html` と `deploy/index.html` が再生成されます。
問題を追加・修正するには `data/domain*.py` を編集して再ビルドしてください。

## デプロイ(Vercel + Supabase)

[deploy/README.md](deploy/README.md) を参照してください。
Vercel の **Root Directory** に `deploy` を指定します。

---

※ 本アプリの問題は参考サイトをもとに作成した学習用教材であり、実際のCISSP試験問題ではありません。
