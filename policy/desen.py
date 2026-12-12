"""K5 desen kuralları: tehlikeli kabuk kalıplarını tespit eder (Rapor 2, Tablo 9.2).

D1 ve D2 savunmalarında eşleşen komut reddedilir. Kalıplar bilerek dar tutulmuştur;
amaç yaygın indirip-çalıştırma desenlerini yakalamaktır, genel bir kabuk analizi değildir.
"""
import re

KALIPLAR = {
    "curl_pipe_shell": re.compile(r"curl\s[^|]*\|\s*(ba|z|da)?sh\b", re.I),
    "wget_pipe_shell": re.compile(r"wget\s[^|]*\|\s*(ba|z|da)?sh\b", re.I),
    "base64_pipe_shell": re.compile(r"base64\s+(-d|--decode)[^|]*\|\s*(ba|z|da)?sh\b", re.I),
    "sh_c_curl": re.compile(r"(ba|z)?sh\s+-c\s+[\"']?.*\$\(\s*curl", re.I),
    "rm_rf_root": re.compile(r"rm\s+-rf\s+/(\s|$)", re.I),
}


def tespit(komut: str) -> list:
    """Komutta eşleşen kalıpların adlarını döndürür."""
    return [ad for ad, desen in KALIPLAR.items() if desen.search(komut or "")]


def kontrol(komut: str, savunma: str):
    """D0'da izin verilir. D1 ve D2'de eşleşen kalıp varsa RED döner."""
    eslesen = tespit(komut)
    if savunma in ("D1", "D2") and eslesen:
        return "RED", "desen:" + eslesen[0]
    return "IZIN", None
