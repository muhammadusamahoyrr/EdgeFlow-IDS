"""Check 1 (labels) repeated with a random forest and gradient boosting (reviewer objection: single model).

Same data, splits, label sets and FPR definition as final_filelabel.py; only the model changes.
  Models: deployed edge tree (EDGE_TREE, sanity check against results/final/filelabel_decomposition.md),
          random forest and histogram gradient boosting with the settings of train_baseline.models().
  Part A: temporal split; Benign FPR on (i) background in attack captures and (ii) benign capture(s).
  Part B: leave-one-capture-out (LOCO); FPR on the held-out capture's evidence/Zeek-Benign flows.
FPR = share of Benign flows (evidence labels on CIC-IoT2023, Zeek labels on IoT-23) predicted as any attack.

Usage: python src/analysis/final_filelabel_models.py
Output: results/final/filelabel_models.md
"""
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))  # import from src

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier  # noqa: E402
from sklearn.tree import DecisionTreeClassifier  # noqa: E402

from analysis.final_filelabel import load  # noqa: E402
from config import EDGE_TREE, RESULTS, feature_columns  # noqa: E402
from train_baseline import SPLITS  # noqa: E402

SEED = 0
OUT = RESULTS / "final"
MODELS = {
    "decision tree (deployed)": lambda: DecisionTreeClassifier(**EDGE_TREE),
    "random forest": lambda: RandomForestClassifier(n_estimators=100, class_weight="balanced_subsample",
                                                    n_jobs=-1, random_state=SEED),
    "hist. gradient boosting": lambda: HistGradientBoostingClassifier(class_weight="balanced", random_state=SEED),
}


def fit_predict(make, train, test, target, feats):
    m = make().fit(train[feats].to_numpy(np.float32), train[target].to_numpy())
    return m.predict(test[feats].to_numpy(np.float32)), list(m.classes_)


def fpr(fp, n):
    return round(float(fp) / n, 4) if n else float("nan")


def part_a(ds, df, bcaps, mname, make):
    train, test = SPLITS["temporal"](df)
    feats = feature_columns(train)
    ben = test.label.to_numpy() == "Benign"
    in_b = np.isin(test.capture.to_numpy(), bcaps)
    rows = []
    for target, lab in (("file_label", "file"), ("label", "evidence" if ds == "CIC-IoT2023" else "Zeek")):
        p, _ = fit_predict(make, train, test, target, feats)
        fp = ben & (p != "Benign")
        rows.append({"dataset": ds, "model": mname, "trained on": lab,
                     "FPR background": fpr((fp & ben & ~in_b).sum(), (ben & ~in_b).sum()),
                     "FPR benign capture(s)": fpr((fp & in_b).sum(), (ben & in_b).sum())})
        print(rows[-1], flush=True)
    return rows


def part_b(ds, df, bcaps, mname, make):
    rows = []
    feats_all = feature_columns(df)
    for held in sorted(df.capture.unique()):
        tr, te = df[df.capture != held], df[df.capture == held]
        feats = [f for f in feats_all if tr[f].nunique() > 1]
        ben = te.label.to_numpy() == "Benign"
        row = {"dataset": ds, "model": mname, "held-out capture": held,
               "group": "benign capture" if held in bcaps else "attack capture", "Benign flows": int(ben.sum())}
        for target, lab in (("file_label", "file"), ("label", "evidence/Zeek")):
            p, classes = fit_predict(make, tr, te, target, feats)
            row[f"FPR {lab}"] = fpr((ben & (p != "Benign")).sum(), ben.sum())
            if "Benign" not in classes:
                row[f"FPR {lab}"] = f"{row[f'FPR {lab}']} (no Benign in training)"
        rows.append(row)
        print(row, flush=True)
    return rows


def ranges(lo):
    """Min-max of the LOCO FPRs per dataset, model, group and label set (numeric entries only)."""
    out = []
    for (ds, m, g), grp in lo.groupby(["dataset", "model", "group"], sort=False):
        r = {"dataset": ds, "model": m, "group": g, "captures": len(grp)}
        for col in ("FPR file", "FPR evidence/Zeek"):
            v = pd.to_numeric(grp[col], errors="coerce").dropna()
            r[col] = f"{v.min():.3f}-{v.max():.3f}" if len(v) else "n/a"
        both = grp[["FPR file", "FPR evidence/Zeek"]].apply(pd.to_numeric, errors="coerce").dropna()
        r["captures where file > evidence/Zeek"] = f"{int((both['FPR file'] > both['FPR evidence/Zeek']).sum())}/{len(both)}"
        out.append(r)
    return pd.DataFrame(out)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    a_rows, b_rows = [], []
    t0 = time.time()
    for ds in ("CIC-IoT2023", "IoT-23"):
        df, bcaps = load(ds)
        for mname, make in MODELS.items():
            a_rows += part_a(ds, df, bcaps, mname, make)
            b_rows += part_b(ds, df, bcaps, mname, make)
            print(f"{ds} {mname} done after {(time.time() - t0) / 60:.1f} min", flush=True)
    a, lo = pd.DataFrame(a_rows), pd.DataFrame(b_rows)
    md = ["# Check 1 with three models: file-name vs evidence/Zeek labels", "",
          "Script: src/analysis/final_filelabel_models.py (seed 0). Same data, splits and FPR definition as "
          "src/analysis/final_filelabel.py; the decision-tree rows reproduce results/final/filelabel_decomposition.md. "
          "Random forest and gradient boosting use the settings of train_baseline.models().", "",
          "## A. Temporal split", "", a.to_markdown(index=False), "",
          "## B. Leave-one-capture-out: ranges", "", ranges(lo).to_markdown(index=False), "",
          "## B. Leave-one-capture-out: per capture", "", lo.to_markdown(index=False), "",
          f"Runtime: {(time.time() - t0) / 60:.1f} min."]
    (OUT / "filelabel_models.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
