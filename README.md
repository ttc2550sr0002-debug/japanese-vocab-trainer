# Japanese Tech & N2 Vocab Trainer

[日本語](#日本語) | [English](#english)

---

## 日本語

IT・工学分野の専門用語および **JLPT N2** 語彙を効率よく学習・定着させるための **Streamlit** ベース単語学習・クイズアプリケーションです。

### 主な機能
- **フラッシュカード（分野別フィルタ・要復習リスト対応）**: 単語の意味・例文の表示／非表示切替、復習対象リストへの追加が可能。
- **4択クイズ**: ランダム出題による理解度チェックとスコア集計。
- **単語一覧・復習CSV出力**: 登録単語の一覧確認および要復習リストの CSV ダウンロードに対応。

### 技術スタック
- Python
- Streamlit
- Pandas

### セットアップ・起動方法

```bash
git clone https://github.com/ttc2550sr0002-debug/japanese-vocab-trainer.git
cd japanese-vocab-trainer
pip install -r requirements.txt
streamlit run app.py
```
### スクリーンショット / Screenshots
![Screen 1](screen1.png)
![Screen 2](screen2.png)
![Screen 3](screen3.png)
![Screen 4](screen4.png)
