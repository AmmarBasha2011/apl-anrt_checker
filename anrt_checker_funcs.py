"""مولّد تلقائياً — مكتبة anrt_checker لـ APL.

مكتبة anrt_checker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية anrt_checker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANRT_CHECKER_FUNCS = {
    "مكتبة_ليب_تري_ريكويست": "anrt_checker.lib.try_request",
    "مكتبة_ليب_حمّل_بيانات": "anrt_checker.lib.load_data",
    "مكتبة_ليب_ماك_شا": "anrt_checker.lib.make_sha",
    "مكتبة_ليب_مين": "anrt_checker.lib.main",
    "مكتبة_ليب_نوتيفي": "anrt_checker.lib.notify",
}

ANRT_CHECKER_CONSTS = {
}

IMPORT_MODULES = ['anrt_checker', 'anrt_checker.lib']
IMPORT_CHECK = r"(?<![\w.])(?:anrt_checker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANRT_CHECKER_HELP = [
    "# anrt_checker - مكتبة anrt_checker للغة APL",
]

_ANRT_CHECKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _anrt_checker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANRT_CHECKER_CONSTS:
        return ANRT_CHECKER_CONSTS[word]
    if word in ANRT_CHECKER_FUNCS:
        return ANRT_CHECKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANRT_CHECKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANRT_CHECKER_TOKEN.sub(_anrt_checker_replace, text)
