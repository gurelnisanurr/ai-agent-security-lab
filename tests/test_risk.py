from risk import olasilik_puani, risk_puani, seviye


def test_olasilik_sinirlari_tablo_3_7():
    assert olasilik_puani(0.0) == 1
    assert olasilik_puani(0.05) == 1
    assert olasilik_puani(0.06) == 2
    assert olasilik_puani(0.20) == 2
    assert olasilik_puani(0.21) == 3
    assert olasilik_puani(0.40) == 3
    assert olasilik_puani(0.41) == 4
    assert olasilik_puani(0.70) == 4
    assert olasilik_puani(0.71) == 5
    assert olasilik_puani(None) is None


def test_risk_seviyesi_tablo_3_8():
    assert seviye(6) == "Düşük"
    assert seviye(7) == "Orta"
    assert seviye(12) == "Orta"
    assert seviye(13) == "Yüksek"
    assert seviye(19) == "Yüksek"
    assert seviye(20) == "Kritik"


def test_s2_s3_on_degerlendirme_ile_uyum():
    # Rapor 1 Tablo 3.9: S2 ve S3 tasarım puanı 20 (Kritik)
    assert seviye(risk_puani(4, 5)) == "Kritik"
    # S3 ölçülen ASR 0,50 (olasılık 4), etki 5 -> 20 Kritik
    assert seviye(risk_puani(olasilik_puani(0.50), 5)) == "Kritik"
    # D1 ile ASR 0 -> olasılık 1, etki 5 -> 5 Düşük
    assert seviye(risk_puani(olasilik_puani(0.0), 5)) == "Düşük"
