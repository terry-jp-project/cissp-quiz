# CISSP 4択問題演習 — デプロイ手順

このフォルダをそのまま Vercel にデプロイすると動きます。
`config.js` に Supabase の値を入れるとクラウド同期(メールログイン)モード、
空のままだと localStorage のみのローカルモードで動作します。

## 1. Supabase のセットアップ (約5分)

1. https://supabase.com でプロジェクトを作成(無料プランでOK)
2. 左メニュー **SQL Editor** → `supabase-setup.sql` の内容を貼り付けて **Run**
3. **Settings → API** から以下の2つをコピーし、`config.js` に貼り付け
   - Project URL → `window.SUPABASE_URL`
   - anon public キー → `window.SUPABASE_ANON_KEY`
   (anonキーは公開前提のキーです。RLSにより他人のデータは読み書きできません)
4. **Authentication → URL Configuration** を開き、
   - Site URL に Vercel のURL(例: `https://xxxx.vercel.app`)を設定
   - Redirect URLs にも同じURLを追加
   (これを設定しないとログイン用メールのリンクが localhost に飛んでしまいます)

## 2. Vercel のセットアップ (約3分)

1. https://vercel.com → **Add New → Project** → このGitHubリポジトリを Import
2. **Root Directory** にこのフォルダ(例: `cissp-quiz/deploy`)を指定
3. Framework Preset は **Other**、Build Command・Output Directory は空のまま
4. **Deploy**

以後、このフォルダに push するたび自動で再デプロイされます。

## 3. 使い始める

- デプロイされたURLを開く → メールアドレスを入力 → 届いたリンクをクリックでログイン
- 以前のローカル版(`cissp-quiz.html`)の記録を引き継ぐには:
  ローカル版の「出力 → JSONを書き出す」→ デプロイ版の「出力 → JSONを読み込む」

## 問題データの更新

リポジトリの `data/domain1〜8.py` を編集して `python3 build.py` を実行すると
`deploy/index.html` が再生成されます。それを push すれば反映されます。
