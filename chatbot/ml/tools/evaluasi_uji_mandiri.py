#!/usr/bin/env python3
"""Evaluasi satu kali model tersimpan pada set uji mandiri (v5, v6, ...).

    python tools/evaluasi_uji_mandiri.py data/uji_akhir_v6.csv [--model-dir models] [--keluar results]

Skrip ini TIDAK mengubah data, model, maupun ambang. Sebelum menghitung, SHA-256 berkas dibandingkan dengan
berkas .sha256 di sampingnya (bila ada) supaya terbukti set uji tidak diubah setelah dibekukan.
Skenario A = hanya pertanyaan in-domain (10 intent); skenario B = 11 kelas (out_of_domain ikut dihitung).
"""
import argparse, hashlib, sys
from pathlib import Path
import joblib, pandas as pd
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ood, preprocessing  # noqa: F401

OOD = "out_of_domain"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv"); ap.add_argument("--model-dir", default="models"); ap.add_argument("--keluar", default="results")
    a = ap.parse_args()
    p = Path(a.csv); sha = p.with_suffix(".sha256")
    if sha.exists():
        tercatat = sha.read_text().split()[0]; nyata = hashlib.sha256(p.read_bytes()).hexdigest()
        if tercatat != nyata:
            sys.exit(f"SHA-256 {p.name} berbeda dari yang dibekukan ({tercatat[:12]} vs {nyata[:12]}). Dihentikan.")
        print(f"SHA-256 cocok: {nyata[:16]}...")
    d = pd.read_csv(p); d = d.rename(columns={"teks": "teks_pertanyaan", "label": "intent"})
    m = joblib.load(Path(a.model_dir) / "chatbot_model.joblib")
    rs = [m.predict_one(t) for t in d.teks_pertanyaan]
    d["prediksi"] = [OOD if r["fallback"] else r["intent"] for r in rs]
    d["probabilitas"] = [r["confidence"] for r in rs]
    ind = d.intent != OOD
    def met(y, yh):
        pr, rc, f1, _ = precision_recall_fscore_support(y, yh, average="macro", zero_division=0)
        return accuracy_score(y, yh), pr, rc, f1
    B = met(d.intent, d.prediksi)
    A = met(d.intent[ind], d.prediksi[ind].where(d.prediksi[ind] != OOD, "salah_tolak"))
    print(f"{p.name}: n={len(d)} (in-domain {ind.sum()}, OOD {(~ind).sum()})")
    print(f"  B (11 kelas): acc={B[0]:.4f} prec={B[1]:.4f} rec={B[2]:.4f} f1={B[3]:.4f}")
    print(f"  A (10 intent): acc={A[0]:.4f} prec={A[1]:.4f} rec={A[2]:.4f} f1={A[3]:.4f}")
    print(f"  in-domain diterima {(d.prediksi[ind] != OOD).sum()}/{ind.sum()} | OOD ditolak {(d.prediksi[~ind] == OOD).sum()}/{(~ind).sum()}")
    per = d.assign(ok=(d.intent == d.prediksi)).groupby("intent").ok.agg(n="size", benar="sum")
    per["recall"] = (per.benar / per.n).round(4); print(per.to_string())
    out = Path(a.keluar); out.mkdir(exist_ok=True)
    d[d.intent != d.prediksi].to_csv(out / f"{p.stem}_salah_prediksi.csv", index=False)
    per.to_csv(out / f"{p.stem}_per_intent.csv")
    pd.DataFrame([dict(skenario="B", acc=B[0], prec=B[1], rec=B[2], f1=B[3]), dict(skenario="A", acc=A[0], prec=A[1], rec=A[2], f1=A[3])]).to_csv(out / f"{p.stem}_ringkasan.csv", index=False)


if __name__ == "__main__":
    main()
