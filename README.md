# PythonPasswGen

مولّد كلمات مرور عشوائية بـ Python 3 (أحرف صغيرة وكبيرة وأرقام ورموز).
A Python 3 random password generator (lowercase, uppercase, digits, symbols).

## الاستخدام | Usage

```bash
python3 randPassword.py
```

- الطول الافتراضي **8** محدّد داخل الملف (`length`)؛ عدّله لزيادة الطول.
  Default length is **8**, set by `length` in the file; edit it for longer passwords.
- يستخدم الوحدة `random` وليس مخصصًا للأسرار الحساسة؛ لكلمات مرور عالية الأمان استخدم `secrets` أو مدير كلمات مرور.
  It uses the `random` module, which is not cryptographically secure; use `secrets` or a password manager for high-security needs.
