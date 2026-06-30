# FC名義管理ツール（シンプル版）

Python / Streamlit / SQLite で動く、個人利用向けのFC名義管理Webアプリです。iPhoneのブラウザでも使いやすいよう、カード中心のシンプルな画面にしています。

## 機能

- ダッシュボードで名義カードを表示
- 更新期限の色分け（30日以内は黄色、7日以内は赤色）
- 7日以内の更新期限をブラウザ通知
- Supabase設定時のログイン機能
- Supabase設定時のクラウド保存
- 名義の追加・編集・削除
- 名義一覧テーブル
- CSVエクスポート / CSVインポート
- 当選歴の表形式管理（名義 × 公演）
- SQLiteの自動初期化

## セットアップ

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 起動

Windowsでかんたんに起動する場合は、`START_HERE.bat` をダブルクリックしてください。黒いウィンドウはアプリのサーバーなので、使っている間は閉じないでください。

iPhoneなど同じWi-Fi内のスマホから見る場合は、`START_PHONE.bat` をダブルクリックして起動してください。その後、PCのIPv4アドレスを使って `http://PCのIPアドレス:8509/` をスマホのブラウザで開きます。

```bash
streamlit run app.py
```

起動後、ブラウザで表示されたURLを開きます。同じWi-Fi内のiPhoneから使う場合は、PCのローカルIPアドレスとStreamlitのポート番号でアクセスしてください。

## ファイル構成

```text
app.py                 # ダッシュボード
database.py            # SQLite操作
models.py              # データモデル
notifications.py       # ブラウザ通知
pages/                 # 詳細・一覧・当選歴ページ
utils/                 # 日付処理・UI共通処理
manifest.json          # PWA用の下準備
service-worker.js      # PWA用の下準備
```

## 補足

Streamlitは通常の静的サイトとは配信方法が異なるため、PWAは将来拡張しやすい下準備として `manifest.json` と `service-worker.js` を同梱しています。本格的なホーム画面追加対応を行う場合は、Streamlitの静的ファイル配信設定や外部フロントエンド化を検討してください。

## クラウド公開

スマホ単体の4G/5G回線で使う場合は、Streamlit Community Cloudなどへ公開します。詳しい手順は `CLOUD_DEPLOY.md` を見てください。
