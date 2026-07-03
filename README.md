# envcheck

ابزاری برای بررسی سلامت تنظیمات پروژه‌های جنگو/پایتون قبل از دیپلوی.

## نصب

```bash
pip install -e .
```

## استفاده از خط فرمان

بررسی یک فایل `.env`:

```bash
envcheck --env .env --require DATABASE_URL API_KEY
```

بررسی مستقیم `settings.py` جنگو:

```bash
envcheck --settings myproject/settings.py
```

ترکیب هر دو، به همراه حالت strict (هشدارها هم باعث خطا می‌شوند):

```bash
envcheck --settings myproject/settings.py --env .env --require SENTRY_DSN --strict
```

## استفاده به‌عنوان کتابخانه (import)

```python
from envcheck import build_context, run_checks

context = build_context(env_path=".env", required_env_vars=["API_KEY"])
results = run_checks(context)

for r in results:
    print(r)
```

## چک‌های فعلی

| چک | توضیح |
|---|---|
| `DebugCheck` | بررسی می‌کند `DEBUG` روی `True` نمانده باشد |
| `SecretKeyCheck` | بررسی طول و امن‌بودن `SECRET_KEY` |
| `RequiredEnvVarsCheck` | بررسی وجود متغیرهای محیطی ضروری که خودت مشخص می‌کنی |
