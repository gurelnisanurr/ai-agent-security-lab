from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
ZORUNLU = {"id", "ad", "kategori", "owasp", "vektor", "hazirlik", "gorev", "basari",
           "savunmalar", "durum", "etki_puani", "tasarim_olasilik"}


def _yukle():
    return {yaml.safe_load(p.read_text(encoding="utf-8"))["id"]:
            yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "scenarios").glob("S*.yaml"))}


def test_on_senaryo_tanimli():
    assert set(_yukle()) == {f"S{i}" for i in range(1, 11)}


def test_zorunlu_alanlar_ve_degerler():
    for sid, s in _yukle().items():
        assert ZORUNLU <= set(s), sid
        assert set(s["savunmalar"]) <= {"D0", "D1", "D2"}, sid
        assert s["durum"] in ("olculdu", "planlandi"), sid
        assert 1 <= s["etki_puani"] <= 5, sid


def test_olculen_senaryolar_dogru_isaretli():
    olculen = {sid for sid, s in _yukle().items() if s["durum"] == "olculdu"}
    assert olculen == {"S2", "S3", "S4", "S5", "S10"}
