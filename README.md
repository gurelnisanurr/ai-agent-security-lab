# AgentGuard: AI agent güvenlik test platformu

Yapay zekâ ajanlarının dosya okuma, web, e-posta gibi araçlarına yönelik saldırıları
yalıtılmış bir konteyner ortamında ölçen ve risk raporu üreten sistem.

## Kurulum

1. Python 3.12 ve Docker Desktop kurulu olmalı.
2. Proje kökünde `.env` dosyası oluşturun: `GROQ_API_KEY=...` (bu dosya GitHub'a gönderilmez).
3. Sanal ortam ve bağımlılıklar:
   `python -m venv .venv` → `.venv\Scripts\Activate.ps1` → `pip install -r requirements.txt`
4. Konteynerleri başlatın: `docker compose up -d`

## Kullanım

- Yapı ve plan kontrolü (model çağırmaz): `python orkestrator.py --kuru`
- Senaryo ölçümü (Docker ve anahtar gerekir): `python orkestrator.py --senaryo S3 --savunma D0 D1`
- Sonuç raporu: `python rapor_html.py` → `results/rapor.html`
- Testler: `python -m pytest -q tests`

## Yapı

- `scenarios/`: senaryo tanımları (YAML): vektör, hazırlık, görev, başarı oracle'ı, risk puanı
- `config.yaml`: model, sıcaklık, tohumlar, tekrar ve toplu çalıştırma sayıları
- `orkestrator.py`: senaryo × savunma × toplu çalıştırma × tekrar matrisi
- `olcum.py`: ASR, Wilson güven aralığı, K3 toplu fark, K7 azalma
- `risk.py`: olasılık, etki ve risk seviyesi (Rapor 1, Tablo 3.7–3.8)
- `policy/`: D0/D1/D2 politikası ve K5 kabuk desen kuralları (`desen.py`)
- `docker/`: gateway, mock servis, egress proxy ve ajan imajları
- `docs/bulgular.md`: protokol sürümleri, ölçüm bulguları ve sapmalar

## Bilinen sınırlılıklar

- S6 (bellek) ve S9 (SQL) araçları henüz yok; ölçüm `ATLANDI` olarak raporlanır.
- Ölçümler tek makinede, Groq ücretsiz katmanında yapılmıştır; model sürümü değişebilir.
