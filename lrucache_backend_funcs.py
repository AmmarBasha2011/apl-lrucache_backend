"""مولّد تلقائياً — مكتبة lrucache_backend لـ APL.

مكتبة lrucache_backend للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lrucache_backend، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LRUCACHE_BACKEND_FUNCS = {
    "إل_آر_يو_كاش_باكيند_LRU_وبجيكت_ذاكرة_مؤقتة": "lrucache_backend.backend.LRUObjectCache",
    "إل_آر_يو_كاش_باكيند_LRU_وبجيكت_ذاكرة_مؤقتة_أضف": "lrucache_backend.backend.LRUObjectCache.add",
    "إل_آر_يو_كاش_باكيند_LRU_وبجيكت_ذاكرة_مؤقتة_جلب": "lrucache_backend.backend.LRUObjectCache.get",
    "إل_آر_يو_كاش_باكيند_LRU_وبجيكت_ذاكرة_مؤقتة_ضبط": "lrucache_backend.backend.LRUObjectCache.set",
    "إل_آر_يو_كاش_باكيند_LRU_وبجيكت_ذاكرة_مؤقتة_فاليدات_مفتاح": "lrucache_backend.backend.LRUObjectCache.validate_key",
    "إل_آر_يو_كاش_باكيند_LRU_وبجيكت_ذاكرة_مؤقتة_ينكر": "lrucache_backend.backend.LRUObjectCache.incr",
}

LRUCACHE_BACKEND_CONSTS = {
}

IMPORT_MODULES = ['lrucache_backend', 'lrucache_backend.backend']
IMPORT_CHECK = r"(?<![\w.])(?:lrucache_backend)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LRUCACHE_BACKEND_HELP = [
    "# lrucache_backend - مكتبة lrucache_backend للغة APL",
]

_LRUCACHE_BACKEND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lrucache_backend_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LRUCACHE_BACKEND_CONSTS:
        return LRUCACHE_BACKEND_CONSTS[word]
    if word in LRUCACHE_BACKEND_FUNCS:
        return LRUCACHE_BACKEND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LRUCACHE_BACKEND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LRUCACHE_BACKEND_TOKEN.sub(_lrucache_backend_replace, text)
