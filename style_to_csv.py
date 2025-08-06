import json
import csv
from pathlib import Path

def extract_layer_properties(layer):
    props = {
        "id": layer.get("id"),
        "type": layer.get("type"),
        "source": layer.get("source"),
        "source-layer": layer.get("source-layer"),
        "minzoom": layer.get("minzoom"),
        "maxzoom": layer.get("maxzoom"),
        "filter": json.dumps(layer.get("filter", {}), ensure_ascii=False),
        "paint": json.dumps(layer.get("paint", {}), ensure_ascii=False),
        "layout": json.dumps(layer.get("layout", {}), ensure_ascii=False),
    }
    return props

def convert_style_json_to_csv(style_path, csv_path):
    with open(style_path, 'r', encoding='utf-8') as f:
        style = json.load(f)

    layers = style.get("layers", [])
    print(f"レイヤーの数: {len(layers)}")

    rows = [extract_layer_properties(layer) for layer in layers]

    fieldnames = ["id", "type", "source", "source-layer", "minzoom", "maxzoom", "filter", "paint", "layout"]

    with open(csv_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"CSVファイルを出力: {csv_path}")

if __name__ == "__main__":
    input_path = "style.json"
    output_path = "style_layers.csv"
    convert_style_json_to_csv(input_path, output_path)
