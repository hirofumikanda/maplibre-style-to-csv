# MapLibre スタイルレイヤ抽出ツール

このツールは、MapLibre形式の `style.json` ファイルからスタイルレイヤ情報を抽出し、主要なプロパティ（`id`, `type`, `source`, `source-layer`, `paint`, `layout`, `minzoom`, `maxzoom` など）をCSV形式に変換します。

## 機能概要

- `style.json` 内の `layers` セクションから、各レイヤの基本情報を抽出
- `paint` および `layout` の内容は、JSON文字列として1セルに格納
- 空のプロパティは空欄で出力
- 日本語・UTF-8対応

## 必要要件

- Python 3.7 以上

## 使い方

1. 本リポジトリをクローンまたはダウンロード
2. `style.json` を同じディレクトリに配置
3. 以下のコマンドを実行：

```bash
python style_to_csv.py
```

4. `style_layers.csv` というCSVファイルが出力されます。

## ライセンス

MITライセンス
