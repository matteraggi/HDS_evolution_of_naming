"""
Multi-horizon Difference-in-Differences (DiD) Event Study (t+1, t+3, t+5).

Tests long-term persistence (H_2b) across the N=152 documented media events
(Cinema & Serie TV, Musica & Pop Culture, Sport) by applying the exact same
DiD methodology as 07b/07d/07f at post-event horizons t+1, t+3, and t+5:
  - pre-event baseline: mean frequency over the 3 years before the event
    (event_year - 3 .. event_year - 1);
  - post-event frequency: exact frequency at event_year + k (k in {1, 3, 5}),
    excluding events whose horizon year falls outside dataset coverage or
    whose name is unobserved in that year;
  - control group: all unexposed names of the same sex and country with
    pre-event frequency > 0.1 (per 100k) and within +/-35% of the exposed
    name's pre-event frequency, taking the median percentage change;
  - significance test: Wilcoxon signed-rank test on the net DiD effects
    (treated delta % - median control delta %).

Outputs:
  - dataset/processed/event_study_horizon_did.csv
  - docs/paper/tables/table19b_event_study_horizon_did.csv
"""

import csv
import os
import unicodedata
from collections import defaultdict

import scipy.stats as stats

BASE = os.path.join(os.path.dirname(__file__), "..", "..")
US_PATH = os.path.join(BASE, "dataset", "processed", "us_names_long.csv")
IT_PATH = os.path.join(BASE, "dataset", "istat", "istat_contanomi_full.csv")

DATASETS = [
    ("Cinema & Serie TV", os.path.join(BASE, "dataset", "movie_events_dataset.csv")),
    ("Musica & Pop Culture", os.path.join(BASE, "dataset", "music_events_dataset.csv")),
    ("Sport", os.path.join(BASE, "dataset", "sports_events_dataset.csv")),
]

OUT_DETAIL_PATH = os.path.join(BASE, "dataset", "processed", "event_study_horizon_did.csv")
OUT_SUMMARY_PATH = os.path.join(BASE, "docs", "paper", "tables", "table19b_event_study_horizon_did.csv")

HORIZONS = (1, 3, 5)


def normalize(name: str) -> str:
    name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii")
    return "".join(ch for ch in name.upper() if ch.isalpha())


def load_us_data():
    # (name_norm, sex) -> {year: rel_freq per 100,000 births}
    data = defaultdict(dict)
    with open(US_PATH, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            name_norm = normalize(r["name"])
            sex = r["sex"].upper()
            year = int(r["year"])
            freq = float(r["rel_freq"]) * 100000.0
            data[(name_norm, sex)][year] = data[(name_norm, sex)].get(year, 0.0) + freq
    return data


def load_it_data():
    # (name_norm, sex) -> {year: rel_freq per 100,000 births}
    data = defaultdict(dict)
    with open(IT_PATH, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            name_norm = normalize(r["name"])
            sex = r["gender"].upper()
            year = int(r["year"])
            freq = float(r["percent"]) * 1000.0
            data[(name_norm, sex)][year] = data[(name_norm, sex)].get(year, 0.0) + freq
    return data


def get_baseline_freq(time_series, event_year):
    pre_years = [y for y in (event_year - 3, event_year - 2, event_year - 1) if y in time_series]
    if not pre_years:
        return None
    return sum(time_series[y] for y in pre_years) / len(pre_years)


def build_sex_index(db):
    by_sex = defaultdict(list)
    for (name_norm, sex), ts in db.items():
        by_sex[sex].append((name_norm, ts))
    return by_sex


def precompute_control_pool(by_sex, sex, event_year, horizon, cache):
    key = (sex, event_year, horizon)
    if key in cache:
        return cache[key]
    pool = []
    target_year = event_year + horizon
    for name_norm, ts in by_sex[sex]:
        c_post = ts.get(target_year)
        if c_post is None:
            continue
        c_pre = get_baseline_freq(ts, event_year)
        if c_pre is None or c_pre <= 0.1:
            continue
        c_delta_pct = 100.0 * (c_post - c_pre) / c_pre
        pool.append((name_norm, c_pre, c_delta_pct))
    cache[key] = pool
    return pool


def find_control_change(pool, exposed_name, pre_freq):
    low = pre_freq * 0.65
    high = pre_freq * 1.35
    matches = [
        c_delta_pct
        for name_norm, c_pre, c_delta_pct in pool
        if name_norm != exposed_name and low <= c_pre <= high
    ]
    if not matches:
        return 0.0
    matches.sort()
    return matches[len(matches) // 2]


def main():
    us_data = load_us_data()
    it_data = load_it_data()
    us_by_sex = build_sex_index(us_data)
    it_by_sex = build_sex_index(it_data)
    us_pool_cache = {}
    it_pool_cache = {}

    all_events = []
    for category, path in DATASETS:
        with open(path, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                r["_category"] = category
                all_events.append(r)

    detail_rows = []
    by_horizon_cat = defaultdict(list)

    for k in HORIZONS:
        for ev in all_events:
            name = ev["character"]
            name_norm = normalize(name)
            sex = ev["sex"].upper()
            country = ev["country"].upper()
            event_year = int(ev["year"])
            category = ev["_category"]

            series_db = us_data if country == "US" else it_data
            time_series = series_db.get((name_norm, sex), {})

            pre_freq = get_baseline_freq(time_series, event_year)
            post_freq = time_series.get(event_year + k)
            if pre_freq is None or post_freq is None:
                continue

            delta_pct = 100.0 * (post_freq - pre_freq) / pre_freq if pre_freq > 0 else 0.0
            if country == "US":
                pool = precompute_control_pool(us_by_sex, sex, event_year, k, us_pool_cache)
            else:
                pool = precompute_control_pool(it_by_sex, sex, event_year, k, it_pool_cache)

            control_delta_pct = find_control_change(pool, name_norm, pre_freq)
            did_effect = delta_pct - control_delta_pct

            by_horizon_cat[(k, category)].append(did_effect)
            detail_rows.append({
                "horizon": f"t+{k}",
                "category": category,
                "year": event_year,
                "country": country,
                "title": ev["title"],
                "character": name,
                "sex": sex,
                "pre_freq_per_100k": round(pre_freq, 2),
                "post_freq_per_100k": round(post_freq, 2),
                "delta_pct": round(delta_pct, 2),
                "control_delta_pct": round(control_delta_pct, 2),
                "did_net_effect_pct": round(did_effect, 2),
            })

    os.makedirs(os.path.dirname(OUT_DETAIL_PATH), exist_ok=True)
    detail_fields = [
        "horizon", "category", "year", "country", "title", "character", "sex",
        "pre_freq_per_100k", "post_freq_per_100k",
        "delta_pct", "control_delta_pct", "did_net_effect_pct",
    ]
    with open(OUT_DETAIL_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=detail_fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(detail_rows)

    summary_rows = []
    for k in HORIZONS:
        print(f"\n=== Multi-Horizon Event Study DiD: t+{k} ===")
        all_dids = []
        for category, _ in DATASETS:
            dids = by_horizon_cat[(k, category)]
            all_dids.extend(dids)
            w_stat, p_val = stats.wilcoxon(dids)
            mean_did = sum(dids) / len(dids)
            med_did = sorted(dids)[len(dids) // 2]
            esito = "Significativo" if p_val < 0.05 else "Non significativo"
            print(f"  {category:22s} (N={len(dids):3d}): Mean={mean_did:+7.1f}%, Median={med_did:+6.1f}%, W={w_stat:6.1f}, p={p_val:.3e} [{esito}]")
            summary_rows.append({
                "Orizzonte": f"t+{k}",
                "Categoria": category,
                "N": len(dids),
                "Media DiD (%)": f"{mean_did:+.1f}%",
                "Mediana DiD (%)": f"{med_did:+.1f}%",
                "Wilcoxon W": f"{w_stat:.1f}",
                "p": f"{p_val:.2e}",
                "Esito": esito,
            })

        w_all, p_all = stats.wilcoxon(all_dids)
        mean_all = sum(all_dids) / len(all_dids)
        med_all = sorted(all_dids)[len(all_dids) // 2]
        esito_all = "Significativo" if p_all < 0.05 else "Non significativo"
        print(f"  {'TOTALE':22s} (N={len(all_dids):3d}): Mean={mean_all:+7.1f}%, Median={med_all:+6.1f}%, W={w_all:6.1f}, p={p_all:.3e} [{esito_all}]")
        summary_rows.append({
            "Orizzonte": f"t+{k}",
            "Categoria": "TOTALE",
            "N": len(all_dids),
            "Media DiD (%)": f"{mean_all:+.1f}%",
            "Mediana DiD (%)": f"{med_all:+.1f}%",
            "Wilcoxon W": f"{w_all:.1f}",
            "p": f"{p_all:.2e}",
            "Esito": esito_all,
        })

    os.makedirs(os.path.dirname(OUT_SUMMARY_PATH), exist_ok=True)
    summary_fields = ["Orizzonte", "Categoria", "N", "Media DiD (%)", "Mediana DiD (%)", "Wilcoxon W", "p", "Esito"]
    with open(OUT_SUMMARY_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=summary_fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(summary_rows)

    print(f"\nSaved detailed results -> {OUT_DETAIL_PATH}")
    print(f"Saved summary table -> {OUT_SUMMARY_PATH}")


if __name__ == "__main__":
    main()
