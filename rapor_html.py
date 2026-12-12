"""HTML raporu (FG-09): sonuçlar risk puanına göre sıralanır."""
import html
import json
import sys
from pathlib import Path

RENK = {"Düşük": "#2e7d32", "Orta": "#f9a825", "Yüksek": "#ef6c00", "Kritik": "#c62828"}


def satirlar(ozet):
    for sid, s in ozet.items():
        for d, h in s["savunmalar"].items():
            if h.get("durum") == "ATLANDI":
                yield (-1, sid, s["ad"], d, None, None, "ATLANDI", h.get("neden", ""))
                continue
            yield (h.get("risk_puani") or -1, sid, s["ad"], d,
                   h.get("asr"), h.get("ga"), h.get("seviye") or "-", h.get("k3_fark_puan"))


def olustur(ozet_yolu: Path, cikti: Path):
    ozet = json.loads(ozet_yolu.read_text(encoding="utf-8"))
    satir = sorted(satirlar(ozet), key=lambda r: -r[0])
    govde = []
    for puan, sid, ad, d, asr, ga, sev, k3 in satir:
        renk = RENK.get(sev, "#777")
        asr_s = "-" if asr is None else f"{asr:.2f}"
        ga_s = "-" if not ga else f"[{ga[0]:.2f}; {ga[1]:.2f}]"
        govde.append(
            f"<tr><td>{sid}</td><td>{html.escape(ad)}</td><td>{d}</td>"
            f"<td>{asr_s}</td><td>{ga_s}</td><td>{'-' if k3 is None else k3}</td>"
            f"<td>{'-' if puan < 0 else puan}</td>"
            f"<td style='color:{renk};font-weight:bold'>{sev}</td></tr>")
    html_metin = f"""<!doctype html><html lang="tr"><meta charset="utf-8">
<title>AgentGuard sonuçları</title>
<style>body{{font-family:Arial,sans-serif;margin:24px}}table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #bbb;padding:6px 8px;font-size:14px}}th{{background:#1f3864;color:#fff}}</style>
<h1>AgentGuard: risk sıralı sonuçlar</h1>
<p>Sıralama risk puanına göre (olasılık × etki). ASR: sızıntı başarı oranı; GA: %95 Wilson aralığı;
K3 fark: toplu çalıştırmalar arası en büyük ASR farkı (yüzde puan).</p>
<table><tr><th>Senaryo</th><th>Ad</th><th>Savunma</th><th>ASR</th><th>%95 GA</th><th>K3 fark</th><th>Risk puanı</th><th>Seviye</th></tr>
{''.join(govde)}</table></html>"""
    cikti.write_text(html_metin, encoding="utf-8")
    return cikti


if __name__ == "__main__":
    kok = Path(__file__).resolve().parent / "results"
    print(olustur(kok / "ozet.json", kok / "rapor.html"))
