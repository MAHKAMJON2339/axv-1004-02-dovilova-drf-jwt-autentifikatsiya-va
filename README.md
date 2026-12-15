# DRF JWT Autentifikatsiya va Profil Boshqaruvi API — Dovilova Gulzoda Akrom qizi

> **Al-Xorazmiy Vorislari • 10-sinf (1004-guruh) Choraklik Loyiha**

- **Muallif (O'quvchi):** Dovilova Gulzoda Akrom qizi
- **Yo'nalish:** Advanced Python Back-end va Prompt Engineering (`axvhub.uz/10-sinf-python`)
- **Mavzu:** I-bob · DRF — Identifikatsiya, Autentifikatsiya, Token va JWT
- **Loyiha turi:** `DYNAMIC`

## Loyiha tavsifi
SimpleJWT asosida foydalanuvchi ro'yxatdan o'tishi, Access/Refresh tokenlar, profil tahrirlash, Swagger hujjatlari va Docker muhiti.

## Fayllar tuzilmasi
- `.env.example`
- `.gitignore`
- `Dockerfile`
- `api/__init__.py`
- `api/models.py`
- `api/permissions.py`
- `api/serializers.py`
- `api/urls.py`
- `api/views.py`
- `config/__init__.py`
- `config/settings.py`
- `config/urls.py`
- `docker-compose.yml`
- `manage.py`
- `requirements.txt`
- `static/index.html`
- `tests/test_api.py`

## Ishga tushirish (Lokal)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Docker orqali ishga tushirish
```bash
docker compose up --build
```
