"""分層建模：分別用 clean_card.csv、clean_nocard.csv 訓練（特徵與 feature_model.py v3 相同）。
先執行 split_card.py，再執行：python model_v2.py
輸出在 model_output_split/ 資料夾；不改動任何 CSV。"""
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

plt.rcParams["font.sans-serif"] = ["Microsoft JhengHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
OUT = Path("model_output_split")
OUT.mkdir(exist_ok=True)

# 與 feature_model.py 相同的非遊戲排除
flag = pd.read_csv("non_game_list.csv", encoding="utf-8-sig")
MANUAL = [1812620, 798810, 388080, 954280, 235900, 779960, 877850, 652150]
DROP_IDS = set(flag.loc[flag["分組"].str.startswith("1_"), "AppID"]) | set(MANUAL)


def to_list(x):
    if pd.isna(x):
        return []
    s = str(x).strip()
    is_dict = s.startswith("{")
    if s.startswith(("[", "{")):
        s = s[1:-1]
    items = s.split(",")
    if is_dict:
        items = [i.rsplit(":", 1)[0] for i in items]
    items = [i.strip().strip("'\"").strip() for i in items]
    return [i for i in items if i]


def run(label, path):
    print(f"\n===== {label}：{path} =====", flush=True)
    df = pd.read_csv(path, encoding="utf-8-sig")
    before = len(df)
    df = df[~df["AppID"].isin(DROP_IDS)].reset_index(drop=True)
    print(f"排除非遊戲 {before - len(df)} 款，剩 {len(df)} 款")

    def col(name):
        norm = lambda s: s.lower().replace(" ", "").replace("_", "")
        for c in df.columns:
            if norm(c) == norm(name):
                return df[c]
        raise KeyError(f"找不到欄位 {name}")

    genres = col("Genres").apply(to_list).apply(set)
    cats = col("Categories").apply(to_list).apply(set)
    tags = col("Tags").apply(to_list).apply(set)
    langs = col("Supported languages").apply(to_list).apply(set)
    audio = col("Full audio languages").apply(to_list)
    y_raw = col("Median playtime forever")
    y = np.log1p(y_raw)

    train_idx, test_idx = train_test_split(df.index, test_size=0.2, random_state=42)

    def dummies(series, names, prefix):
        return pd.DataFrame({f"{prefix}_{n}": series.apply(lambda s: int(n in s)) for n in names},
                            index=df.index)

    genre_names = sorted(set().union(*genres))
    # 卡牌欄位在這個分層裡是常數，直接不放進特徵
    cat_names = sorted(c for c in set().union(*cats)
                    if c.lower() not in ("single-player",) and "trading cards" not in c.lower())
    skip = {g.lower() for g in genre_names} | {"singleplayer"}
    tag_count = Counter(t for s in tags.loc[train_idx] for t in s if t.lower() not in skip)
    tag_names = [t for t, _ in tag_count.most_common(30)]

    num = pd.DataFrame(index=df.index)
    num["原價"] = col("Initial price")
    num["是否免費"] = (num["原價"] == 0).astype(int)
    release = pd.to_datetime(col("Release date"), errors="coerce", format="mixed")
    num["上架天數"] = (pd.Timestamp("2026-12-14") - release).dt.days
    num["DLC數"] = col("DLC count")
    num["成就數"] = col("Achievements")
    for c in ["原價", "DLC數", "成就數"]:
        num[c] = np.log1p(num[c])
    n_lang = langs.apply(len)
    abnormal = (n_lang >= 100) | (n_lang == 0)
    num["語言數"] = n_lang.where(~abnormal)
    num["語言數異常"] = abnormal.astype(int)
    num["支援中文"] = langs.apply(lambda s: int(any("Chinese" in v for v in s)))
    num["完整配音"] = audio.apply(lambda v: int(len(v) > 0))

    X = pd.concat([num, dummies(genres, genre_names, "類型"),
                dummies(tags, tag_names, "標籤"),
                dummies(cats, cat_names, "功能")], axis=1)

    fill = X.loc[train_idx].median()          # 中位數只用訓練集計算
    X_tr, X_te = X.loc[train_idx].fillna(fill), X.loc[test_idx].fillna(fill)

    lin = LinearRegression().fit(X_tr, y.loc[train_idx])
    rf = RandomForestRegressor(n_estimators=300, min_samples_leaf=5,
                            random_state=42, n_jobs=-1).fit(X_tr, y.loc[train_idx])

    rows = []
    for m_name, model in [("線性迴歸", lin), ("隨機森林", rf)]:
        pred = model.predict(X_te)
        rows.append({
            "分層": label, "模型": m_name,
            "訓練筆數": len(train_idx), "測試筆數": len(test_idx),
            "R2_訓練": r2_score(y.loc[train_idx], model.predict(X_tr)),
            "R2_測試": r2_score(y.loc[test_idx], pred),
            "MAE_log": mean_absolute_error(y.loc[test_idx], pred),
            "MAE_分鐘": mean_absolute_error(y_raw.loc[test_idx], np.expm1(pred)),
        })

    perm = permutation_importance(rf, X_te, y.loc[test_idx], n_repeats=5,
                                random_state=42, scoring="r2")
    imp = pd.Series(perm.importances_mean, index=X.columns).sort_values(ascending=False)
    plt.figure(figsize=(9, 7))
    imp.head(15)[::-1].plot.barh()
    plt.title(f"隨機森林重要特徵（{label}）")
    plt.xlabel("打亂該特徵後 R² 下降量")
    plt.tight_layout()
    plt.savefig(OUT / f"importance_{label}.png", dpi=200)
    plt.close()

    coef = pd.Series(lin.coef_, index=X.columns)
    coef.sort_values().to_csv(OUT / f"linear_coef_{label}.csv", header=["係數"], encoding="utf-8-sig")
    return rows, imp.head(10).index.tolist(), coef


all_rows, tops, coefs = [], {}, {}
for label, path in [("有卡牌", "clean_card.csv"), ("無卡牌", "clean_nocard.csv")]:
    rows, top, coef = run(label, path)
    all_rows += rows
    tops[label] = top
    coefs[label] = coef

res = pd.DataFrame(all_rows).round(3)
res.to_csv(OUT / "results.csv", index=False, encoding="utf-8-sig")
print("\n=== 結果對照（兩層測試集不同，R² 不能直接比大小）===")
print(res.to_string(index=False))

top = pd.DataFrame({k: pd.Series(v) for k, v in tops.items()}, index=range(10))
top.to_csv(OUT / "top10.csv", index=False, encoding="utf-8-sig")
print("\n=== 各層前 10 重要特徵 ===")
print(top.to_string(index=False))

# 類型係數並排：係數 -> 約略百分比變化 exp(b)-1
g = pd.DataFrame({k: v[v.index.str.startswith("類型_")] for k, v in coefs.items()})
g = g.dropna(how="all")
g_pct = (np.exp(g) - 1).mul(100).round(1).add_suffix("_%")
cmp_ = pd.concat([g.round(3), g_pct], axis=1)
cmp_["差異"] = (g["有卡牌"] - g["無卡牌"]).abs().round(3)
cmp_ = cmp_.sort_values("差異", ascending=False)
cmp_.to_csv(OUT / "genre_compare.csv", encoding="utf-8-sig")
focus = ["類型_RPG", "類型_Strategy", "類型_Sports", "類型_Action",
        "類型_Massively Multiplayer", "類型_Racing", "類型_Indie"]
print("\n=== 主要類型：線性迴歸係數與約略百分比（有卡牌 vs 無卡牌）===")
print(cmp_.loc[[f for f in focus if f in cmp_.index]].to_string())
print("\n完成，檔案在 model_output_split 資料夾")