"""مولّد تلقائياً — مكتبة mmhash3 لـ APL.

مكتبة mmh3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mmh3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MMHASH3_FUNCS = {
    "مه_3_هاش": "mmh3.hash",
    "مه_3_هاش_128": "mmh3.hash128",
    "مه_3_هاش_64": "mmh3.hash64",
    "مه_3_هاش_بايتات": "mmh3.hash_bytes",
    "مه_3_هاش_فروم_بوفير": "mmh3.hash_from_buffer",
}

MMHASH3_CONSTS = {
}

IMPORT_MODULES = ['mmh3']
IMPORT_CHECK = r"(?<![\w.])(?:mmh3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MMHASH3_HELP = [
    "# mmhash3 - مكتبة mmh3 للغة APL",
]

_MMHASH3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mmhash3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MMHASH3_CONSTS:
        return MMHASH3_CONSTS[word]
    if word in MMHASH3_FUNCS:
        return MMHASH3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MMHASH3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MMHASH3_TOKEN.sub(_mmhash3_replace, text)
