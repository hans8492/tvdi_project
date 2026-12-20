"""把 steam_data_clean3.csv 依「有無 Steam Trading Cards」切成兩個檔。不改動原檔。
放在 tvdi_project 資料夾執行：python split_card.py"""
import pandas as pd

df = pd.read_csv("steam_data_clean3.csv", encoding="utf-8-sig")

norm = lambda s: s.lower().replace(" ", "").replace("_", "")
cat_col = next((c for c in df.columns if norm(c) == "categories"), None)
if cat_col is None:
    raise KeyError(f"找不到 Categories 欄位，現有欄位：{list(df.columns)}")

has_card = df[cat_col].fillna("").str.contains("steam trading cards", case=False, regex=False)

df[has_card].to_csv("clean_card.csv", index=False, encoding="utf-8-sig")
df[~has_card].to_csv("clean_nocard.csv", index=False, encoding="utf-8-sig")

print(f"原檔 {len(df)} 筆")
print(f"clean_card.csv   有卡牌 {has_card.sum()} 筆")
print(f"clean_nocard.csv 無卡牌 {(~has_card).sum()} 筆")
assert has_card.sum() + (~has_card).sum() == len(df)