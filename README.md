# SpamScam

Tool buat ngebombing OTP. Tiap siklus ngirim request ke semua provider, terus nunggu cooldown 62 detik sebelum lanjut ke siklus berikutnya.

## Provider yang tersedia saat ini

- AdaKami
- Indosaku
- KrediOne
- RupiahCepat
- KreditNavigator

## Cara pakai

Install dulu dependensinya:

```
pip install -r requirements.txt
```

Jalankan:

```
python main.py
```

Nanti bakal diminta input nomor HP target dan berapa kali mau diresend. Masukkan nomor dengan format `08xxxxxxxxxx`.

## Mode web

`web.py` adalah API JSON di `127.0.0.1:8090`, diproksikan nginx lewat `/api/`. UI statis ada di `web/` dan disajikan nginx dari root yang sama, jadi tidak ada port publik tambahan.

Jalankan manual:

```
.venv/bin/python web.py
```

Endpoint: `POST /api/run {phone,count}`, `POST /api/stop`, `GET /api/status?since=N` (polling log).

## Struktur proyek

```
├── main.py          # CLI
├── web.py           # API web
├── web/             # UI (index.html, app.js, app.css, robots.txt)
├── requirements.txt
└── provider/
    ├── __init__.py
    ├── adakami_provider.py
    ├── indosaku_provider.py
    ├── kredione_provider.py
    ├── rc_provider.py
    └── kreditnavigator_provider.py
```