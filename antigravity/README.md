# Playwright Web Başlık Toplayıcı

Bu proje Playwright kullanarak web sitelerinin başlıklarını çekmektedir.

## Kurulum

### 1. Sanal Ortam

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac

```bash
python -m venv venv
source venv/bin/activate
```

### 2. Kütüphaneler

```bash
pip install -r requirements.txt
```

### 3. Playwright Browser Kurulumu

```bash
python -m playwright install
```

### 4. Sunucuyu Başlat

```bash
uvicorn server:app --reload
```

### 5. İstemciyi Çalıştır

```bash
python client.py
```

Örnek:

URL Giriniz:

```text
https://playwright.dev
```

Çıktı:

```json
{
  "url": "https://playwright.dev",
  "title": "Fast and reliable end-to-end testing for modern web apps | Playwright"
}
```

## Kullanılan Teknolojiler

- Python
- Playwright
- FastAPI
- Requests
