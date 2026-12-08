# مكتبة mandelshtam للغة APL

مكتبة mandelshtam للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mandelshtam`.

## التثبيت

```
عمار مكتبة تحميل mandelshtam
```

أو من داخل مشروعك:

```apl
استورد mandelshtam
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mandelshtam`، فلازم تكون متسطبة:

```
pip install mandelshtam
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 20، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين` | `mandelshtam.internal.levenshtein.backend.Levenshtein` | دالة |
| `مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_سويتش_إلى_بيثون` | `mandelshtam.internal.levenshtein.backend.Levenshtein.switch_to_python` | دالة |
| `مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_سويتش_إلى_ك` | `mandelshtam.internal.levenshtein.backend.Levenshtein.switch_to_c` | دالة |
| `مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_هل_بيثون` | `mandelshtam.internal.levenshtein.backend.Levenshtein.is_python` | دالة |
| `مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_هل_ك` | `mandelshtam.internal.levenshtein.backend.Levenshtein.is_c` | دالة |
| `مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_يملك_بيثون` | `mandelshtam.internal.levenshtein.backend.Levenshtein.has_python` | دالة |
| `مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_يملك_ك` | `mandelshtam.internal.levenshtein.backend.Levenshtein.has_c` | دالة |
| `مانديلشتام_ينتيرنال_ليفينشتين_بيثون_بي_ليفينشتين` | `mandelshtam.internal.levenshtein.python.py_levenshtein` | دالة |
| `مانديلشتام_ينتيرنال_ليفينشتين_كلانج_ك_ليفينشتين` | `mandelshtam.internal.levenshtein.clang.c_levenshtein` | دالة |
| `مانديلشتام_ينتيرنال_يكسيبتيونس_باكيند_خطأ` | `mandelshtam.internal.exceptions.BackendError` | دالة |
| `مانديلشتام_ينتيرنال_يكسيبتيونس_مانديلشتام_خطأ` | `mandelshtam.internal.exceptions.MandelshtamError` | دالة |
| `مانديلشتام_ينتيرنال_يكسيبتيونس_نوت_سوبورتيد_باكيند_خطأ` | `mandelshtam.internal.exceptions.NotSupportedBackendError` | دالة |
| `مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند` | `mandelshtam.internal.interfaces.backend.Backend` | دالة |
| `مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_سويتش_إلى_بيثون` | `mandelshtam.internal.interfaces.backend.Backend.switch_to_python` | دالة |
| `مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_سويتش_إلى_ك` | `mandelshtam.internal.interfaces.backend.Backend.switch_to_c` | دالة |
| `مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_هل_بيثون` | `mandelshtam.internal.interfaces.backend.Backend.is_python` | دالة |
| `مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_هل_ك` | `mandelshtam.internal.interfaces.backend.Backend.is_c` | دالة |
| `مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_يملك_بيثون` | `mandelshtam.internal.interfaces.backend.Backend.has_python` | دالة |
| `مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_يملك_ك` | `mandelshtam.internal.interfaces.backend.Backend.has_c` | دالة |
| `مانديلشتام_ينتيرنال_ينتيرفاسيس_ديستانك_ديستانك` | `mandelshtam.internal.interfaces.distance.Distance` | دالة |
