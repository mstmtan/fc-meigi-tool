# スマホ単体で開く方法

Wi-Fiなしでスマホから開くには、このアプリをインターネット上に公開する必要があります。PC内で動いている `127.0.0.1` や `192.168.x.x` のURLは、PCと同じネットワークにいる時だけ使えます。

## 一番かんたんな候補

Streamlit Community Cloud に公開すると、スマホの4G/5G回線からでもURLで開けます。

公式手順:

- https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started
- https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app

## 注意

このアプリにはメールアドレス、パスワード、住所、電話番号などの個人情報を入れる想定があります。公開URLにする場合は、ログイン機能やクラウドDBの設定を入れてから使うのがおすすめです。

特に Streamlit Community Cloud にそのまま置く場合、アプリ自体は公開URLになります。個人情報を保存する本運用では、次の対応を先に入れてください。

- ログイン機能
- SupabaseなどのクラウドDB
- パスワード欄の暗号化または保存しない設計
- 公開範囲の制限

## 公開に必要なもの

- GitHubアカウント
- Streamlit Community Cloudアカウント
- このフォルダの中身をGitHubリポジトリにアップロード
- メインファイルとして `app.py` を指定

## 現在のローカル起動との違い

ローカル起動:

```text
PCで起動 → 同じWi-Fiのスマホだけ見られる
```

クラウド公開:

```text
クラウドで起動 → スマホ単体の4G/5Gでも見られる
```

## Supabase設定

1. Supabaseで新しいProjectを作成
2. SQL Editorを開く
3. このフォルダの `supabase_schema.sql` の内容を実行
4. Project Settings > API から `Project URL` と `anon public key` をコピー
5. Streamlit Community CloudのSecretsに次を設定

```toml
SUPABASE_URL = "https://xxxxxxxxxxxxxxxxxxxx.supabase.co"
SUPABASE_ANON_KEY = "your-anon-key"
```

この2つが設定されている場合、アプリは自動でSupabase保存 + ログイン画面に切り替わります。設定がない場合は、これまで通りSQLiteのローカル保存で動きます。

## GitHubへアップロード

このフォルダ `fc-meigi-tool` の中身をGitHubリポジトリにアップロードします。

アップロード対象:

- `app.py`
- `auth.py`
- `database.py`
- `store.py`
- `supabase_store.py`
- `pages/`
- `utils/`
- `requirements.txt`
- `.streamlit/config.toml`
- `supabase_schema.sql`

アップロードしないもの:

- `fc_members.db`
- `.streamlit/secrets.toml`
- `__pycache__/`

`.gitignore` に除外設定を入れてあります。

## Streamlit Community Cloudへ公開

1. Streamlit Community Cloudへログイン
2. New appを選択
3. GitHubリポジトリを選択
4. Main file pathに `app.py` を指定
5. SecretsにSupabase情報を登録
6. Deploy

公開後に発行されるURLをスマホで開けば、Wi-Fiなしでも使えます。

## ホーム画面に追加

iPhoneの場合:

1. Safariで公開URLを開く
2. 共有ボタンを押す
3. 「ホーム画面に追加」を選ぶ
4. 名前を確認して追加

## 次にやるとよいこと

本当にスマホ単体で使うなら、次の順番がおすすめです。

1. Supabase保存に対応する
2. ログイン機能を追加する
3. Streamlit Community Cloudへ公開する
4. スマホのホーム画面に追加する
