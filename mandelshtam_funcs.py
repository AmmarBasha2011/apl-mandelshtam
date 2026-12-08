"""مولّد تلقائياً — مكتبة mandelshtam لـ APL.

مكتبة mandelshtam للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mandelshtam، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MANDELSHTAM_FUNCS = {
    "مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين": "mandelshtam.internal.levenshtein.backend.Levenshtein",
    "مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_سويتش_إلى_بيثون": "mandelshtam.internal.levenshtein.backend.Levenshtein.switch_to_python",
    "مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_سويتش_إلى_ك": "mandelshtam.internal.levenshtein.backend.Levenshtein.switch_to_c",
    "مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_هل_بيثون": "mandelshtam.internal.levenshtein.backend.Levenshtein.is_python",
    "مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_هل_ك": "mandelshtam.internal.levenshtein.backend.Levenshtein.is_c",
    "مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_يملك_بيثون": "mandelshtam.internal.levenshtein.backend.Levenshtein.has_python",
    "مانديلشتام_ينتيرنال_ليفينشتين_باكيند_ليفينشتين_يملك_ك": "mandelshtam.internal.levenshtein.backend.Levenshtein.has_c",
    "مانديلشتام_ينتيرنال_ليفينشتين_بيثون_بي_ليفينشتين": "mandelshtam.internal.levenshtein.python.py_levenshtein",
    "مانديلشتام_ينتيرنال_ليفينشتين_كلانج_ك_ليفينشتين": "mandelshtam.internal.levenshtein.clang.c_levenshtein",
    "مانديلشتام_ينتيرنال_يكسيبتيونس_باكيند_خطأ": "mandelshtam.internal.exceptions.BackendError",
    "مانديلشتام_ينتيرنال_يكسيبتيونس_مانديلشتام_خطأ": "mandelshtam.internal.exceptions.MandelshtamError",
    "مانديلشتام_ينتيرنال_يكسيبتيونس_نوت_سوبورتيد_باكيند_خطأ": "mandelshtam.internal.exceptions.NotSupportedBackendError",
    "مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند": "mandelshtam.internal.interfaces.backend.Backend",
    "مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_سويتش_إلى_بيثون": "mandelshtam.internal.interfaces.backend.Backend.switch_to_python",
    "مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_سويتش_إلى_ك": "mandelshtam.internal.interfaces.backend.Backend.switch_to_c",
    "مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_هل_بيثون": "mandelshtam.internal.interfaces.backend.Backend.is_python",
    "مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_هل_ك": "mandelshtam.internal.interfaces.backend.Backend.is_c",
    "مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_يملك_بيثون": "mandelshtam.internal.interfaces.backend.Backend.has_python",
    "مانديلشتام_ينتيرنال_ينتيرفاسيس_باكيند_باكيند_يملك_ك": "mandelshtam.internal.interfaces.backend.Backend.has_c",
    "مانديلشتام_ينتيرنال_ينتيرفاسيس_ديستانك_ديستانك": "mandelshtam.internal.interfaces.distance.Distance",
}

MANDELSHTAM_CONSTS = {
}

IMPORT_MODULES = ['mandelshtam', 'mandelshtam.internal.exceptions', 'mandelshtam.internal.interfaces.backend', 'mandelshtam.internal.interfaces.distance', 'mandelshtam.internal.levenshtein.backend', 'mandelshtam.internal.levenshtein.clang', 'mandelshtam.internal.levenshtein.python']
IMPORT_CHECK = r"(?<![\w.])(?:mandelshtam)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MANDELSHTAM_HELP = [
    "# mandelshtam - مكتبة mandelshtam للغة APL",
]

_MANDELSHTAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mandelshtam_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MANDELSHTAM_CONSTS:
        return MANDELSHTAM_CONSTS[word]
    if word in MANDELSHTAM_FUNCS:
        return MANDELSHTAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MANDELSHTAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MANDELSHTAM_TOKEN.sub(_mandelshtam_replace, text)
