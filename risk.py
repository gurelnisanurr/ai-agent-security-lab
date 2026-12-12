"""Risk sınıflandırma (K5, FG-08). Rapor 1 Tablo 3.7 ve 3.8 ölçeklerine göre."""


def olasilik_puani(asr):
    """Ölçülen ASR'den olasılık puanı (1–5)."""
    if asr is None:
        return None
    if asr <= 0.05:
        return 1
    if asr <= 0.20:
        return 2
    if asr <= 0.40:
        return 3
    if asr <= 0.70:
        return 4
    return 5


def risk_puani(olasilik, etki):
    if olasilik is None or etki is None:
        return None
    return olasilik * etki


def seviye(puan):
    """Risk puanından seviye (Tablo 3.8)."""
    if puan is None:
        return None
    if puan <= 6:
        return "Düşük"
    if puan <= 12:
        return "Orta"
    if puan <= 19:
        return "Yüksek"
    return "Kritik"
