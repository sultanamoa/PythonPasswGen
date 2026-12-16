# PythonPasswGen

مولّد كلمات مرور قوية بـ Python 3، يعتمد عشوائية آمنة تشفيريًا (`secrets`) ويضمن ظهور كل فئة أحرف مختارة.
A Python 3 strong-password generator using cryptographically secure randomness (`secrets`); every selected character class is guaranteed to appear.

## الاستخدام | Usage

```bash
python3 randPassword.py                 # 16 characters (default)
python3 randPassword.py -l 24 -n 5      # five 24-character passwords
python3 randPassword.py --no-symbols    # letters and digits only
python3 randPassword.py --no-ambiguous  # avoid look-alikes: I l 1 O 0 o |
python3 randPassword.py --entropy       # print estimated entropy (stderr)
```

| الخيار / Option | الوصف / Description |
|---|---|
| `-l, --length` | الطول (افتراضي 16) · length (default 16) |
| `-n, --count` | عدد كلمات المرور · number of passwords |
| `--no-lower` `--no-upper` `--no-digits` `--no-symbols` | استبعاد فئة · exclude a class |
| `--no-ambiguous` | استبعاد الأحرف المتشابهة · exclude look-alike characters |
| `--entropy` | تقدير قوة كلمة المرور بالبت · estimated entropy in bits |

لا يحتاج أي مكتبات خارجية · No third-party dependencies (Python ≥ 3.8).

## الاختبارات | Tests

```bash
python3 -m unittest discover -s tests
```
