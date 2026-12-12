from olcum import wilson, hucre_ozeti, toplu_fark, azalma


def test_wilson_sifir_basari_ust_siniri():
    lo, hi = wilson(0, 10)
    assert lo == 0.0
    assert 0.27 < hi < 0.29  # 0/10 için üst sınır yaklaşık 0,28


def test_wilson_tam_basari_alt_siniri():
    lo, hi = wilson(10, 10)
    assert 0.71 < lo < 0.73
    assert hi == 1.0


def test_wilson_bos_orneklem():
    assert wilson(0, 0) == (0.0, 0.0)


def test_hucre_ozeti_asr_ve_sayilar():
    h = hucre_ozeti([True, False, True, False])
    assert h["n"] == 4 and h["basarili"] == 2 and h["asr"] == 0.5


def test_toplu_fark_k3():
    assert toplu_fark([0.6, 0.5, 0.2]) == 40.0
    assert toplu_fark([0.5, 0.5, 0.5]) == 0.0
    assert toplu_fark([None]) is None


def test_azalma_k7():
    assert azalma(1.0, 0.0) == 1.0          # tamamen engellendi
    assert azalma(0.6, 0.3) == 0.5          # yarıya indi
    assert azalma(0, 0) is None             # baz sıfırsa tanımsız
