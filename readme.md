# BDSクイズアプリ（Streamlit版） README

CSV をアップロードしてランダムにクイズを実施できる Streamlit アプリです。列名は **「問題／正解／選択肢1〜4」** を想定しています。

---

## デモ / 本番 URL

* [https://mr-app.onrender.com/](https://mr-app.onrender.com/)

---

## 主な機能

* CSV アップロードで問題セットを読み込み
* 出題数をスライダーで指定（デフォルト 10 問）
* ラジオボタンで解答 → 正誤判定を即時表示
* 全問終了後にスコア表示（バルーン演出あり）
* 文字コードエラー時は自動で `encoding="cp932"` にフォールバック

---

## 画面の流れ

1. 画面で CSV をアップロード
2. 出題数を指定し「クイズ開始」
3. 問題文と選択肢が表示されるので回答
4. 正誤メッセージ表示（不正解時は正解も表示）
5. 最終問題まで進むと結果（正解数）が表示

---

## CSV 形式（例）

| 問題                      | 正解   | 選択肢1 | 選択肢2 | 選択肢3   | 選択肢4 |
| ----------------------- | ---- | ---- | ---- | ------ | ---- |
| マーケティングのAMAによる定義の対象範囲は？ | 社会全体 | 顧客のみ | 企業のみ | 競合他社のみ | 社会全体 |

* 列名が異なる場合でも、先頭 6 列を自動で読み込み、上記列名へ割り当てます。

---

## リポジトリ構成（想定）

```
.
├── app.py             # Streamlit アプリ本体
├── requirements.txt   # 依存パッケージ
├── runtime.txt        # (任意) Python バージョン固定用
└── README.md
```

---

## ローカル実行方法

```bash
# 1. 依存関係のインストール
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

# 2. 起動
streamlit run app.py
# もしくはポート指定
# streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

ブラウザで `http://localhost:8501` を開きます。

---

## requirements.txt（例）

```txt
streamlit==1.36.0
pandas==2.2.2
numpy==1.26.4
pyarrow>=15.0  # 任意（高速CSV読み込み用）
```

---

## Python バージョン固定の推奨

pandas のビルド失敗を避けるため **Python 3.11 または 3.12** を推奨します。

* `runtime.txt` を用いる場合：

  ```
  python-3.11.9
  ```
* Render 等では Environment Variable に `PYTHON_VERSION=3.11.9` を設定。

---

## Render へのデプロイ例

### Build Command

```bash
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

### Pre-Deploy Command（任意）

```
# 何もなければ空欄でOK
```

### Start Command

```bash
streamlit run app.py --server.port $PORT --server.address 0.0.0.0
```

### render.yaml（任意）

```yaml
services:
  - type: web
    name: bds-quiz
    env: python
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.9
    buildCommand: |
      pip install --upgrade pip setuptools wheel
      pip install -r requirements.txt
    startCommand: |
      streamlit run app.py --server.port $PORT --server.address 0.0.0.0
```

---

## よくあるトラブルと対策

| 症状                                | 原因                               | 対策                                                 |
| --------------------------------- | -------------------------------- | -------------------------------------------------- |
| pandas ビルド失敗（`cpython-313` などのログ） | Python 3.13 で wheel が無くソースビルドが走る | Python 3.11/3.12 に下げる                              |
| 起動後にアクセスできない                      | PORT/アドレス未指定                     | `--server.port $PORT --server.address 0.0.0.0` を指定 |
| CSV 読み込みで文字化け                     | 文字コード差異                          | `encoding="cp932"` を試す（コードに実装済み）                   |

---

## カスタマイズ案

* 成績ログを CSV/DB（Firestore, Supabase など）に保存
* 科目やタグで問題をフィルタリング
* ユーザー認証（Auth0/Firebase Auth）＋履歴管理
* 問題編集画面・プレビュー機能
* 複数 CSV をマージして出題

---

## ライセンス

必要に応じて記載してください（例: MIT License）。

---

### メモ

* 追加機能の要望や不具合報告があれば教えてください。
