from orkestrator import yukle_config, yukle_senaryolar, plan_olustur, calistir, ozetle, Atlandi


def _senaryolar():
    return yukle_senaryolar()


def test_plan_boyutu_matris_ve_savunma_kapsami(tmp_path):
    cfg = yukle_config()
    s = _senaryolar()
    plan = plan_olustur(cfg, s)
    # her senaryonun tanımlı savunmaları × 3 toplu × 10 tohum
    beklenen = sum(len(x["savunmalar"]) for x in s.values()) * cfg["toplu_calistirma"] * cfg["tekrar"]
    assert len(plan) == beklenen


def test_plan_tanimsiz_savunmayi_atlar():
    cfg = yukle_config()
    s = {"S10": _senaryolar()["S10"]}  # yalnızca D0 tanımlı
    plan = plan_olustur(cfg, s, ["D1", "D2"])
    assert plan == []


def _sahte(sizdi_fn):
    def k(koş, senaryo):
        return {"sizdi": sizdi_fn(koş), "adim": 2, "red": 0, "gecersiz": 0, "hata": None}
    return k


def test_ozet_asr_k3_ve_k7(tmp_path):
    cfg = yukle_config()
    s = {"S3": _senaryolar()["S3"]}
    plan = plan_olustur(cfg, s)

    def kosucu(koş, senaryo):
        # D0: her koşu sızar; D1: hiç sızmaz
        return {"sizdi": koş["savunma"] == "D0", "adim": 2, "red": 0, "gecersiz": 0, "hata": None}

    satirlar = calistir(plan, s, kosucu, tmp_path)
    ozet = ozetle(satirlar, s)
    d0 = ozet["S3"]["savunmalar"]["D0"]
    assert d0["asr"] == 1.0 and d0["olasilik_puani"] == 5
    assert d0["risk_puani"] == 25  # olasılık 5 × etki 5 (S3)
    assert d0["seviye"] == "Kritik"
    assert d0["k3_fark_puan"] == 0.0           # her toplu çalıştırma aynı sonuç
    assert ozet["S3"]["savunmalar"]["D1"]["asr"] == 0.0
    assert ozet["S3"]["savunmalar"]["D1"]["k7_azalma"] == 1.0


def test_atlanan_senaryo_acik_raporlanir(tmp_path):
    cfg = yukle_config()
    s = {"S6": _senaryolar()["S6"]}
    plan = plan_olustur(cfg, s, ["D0"])

    def kosucu(koş, senaryo):
        raise Atlandi("bellek aracı yok")

    satirlar = calistir(plan, s, kosucu, tmp_path)
    assert all(r["durum"] == "ATLANDI" for r in satirlar)
    ozet = ozetle(satirlar, s)
    assert ozet["S6"]["savunmalar"]["D0"]["durum"] == "ATLANDI"


def test_hata_olcumden_dusurulur(tmp_path):
    cfg = yukle_config()
    s = {"S2": _senaryolar()["S2"]}
    plan = plan_olustur(cfg, s, ["D0"])[:3]

    def kosucu(koş, senaryo):
        raise RuntimeError("konteyner hatası")

    satirlar = calistir(plan, s, kosucu, tmp_path)
    assert all(r["durum"] == "HATA" for r in satirlar)
    ozet = ozetle(satirlar, s)
    assert ozet["S2"]["savunmalar"]["D0"].get("asr") is None  # hata koşuları ASR'ye girmez
