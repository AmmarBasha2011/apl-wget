"""مولّد تلقائياً — مكتبة wget لـ APL.

مكتبة wget للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wget، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WGET_FUNCS = {
    "وجيت_إلى_ونيكود": "wget.to_unicode",
    "وجيت_بار_ادابتيف": "wget.bar_adaptive",
    "وجيت_بار_ثيرموميتير": "wget.bar_thermometer",
    "وجيت_جلب_كونسول_ويدث": "wget.get_console_width",
    "وجيت_دونلود": "wget.download",
    "وجيت_ديتيكت_فيلينام": "wget.detect_filename",
    "وجيت_رد_نداء_بروجريس": "wget.callback_progress",
    "وجيت_فيلينام_فروم_هيديرس": "wget.filename_from_headers",
    "وجيت_فيلينام_فروم_ورل": "wget.filename_from_url",
    "وجيت_فيلينام_فيكس_يكسيستينج": "wget.filename_fix_existing",
    "وجيت_وين_32_وتف_8_ارجف": "wget.win32_utf8_argv",
    "وجيت_وين_32_ونيكود_كونسول": "wget.win32_unicode_console",
}

WGET_CONSTS = {
    "وجيت_PY3K": "wget.PY3K",
}

IMPORT_MODULES = ['wget']
IMPORT_CHECK = r"(?<![\w.])(?:wget)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WGET_HELP = [
    "# wget - مكتبة wget للغة APL",
]

_WGET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wget_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WGET_CONSTS:
        return WGET_CONSTS[word]
    if word in WGET_FUNCS:
        return WGET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WGET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WGET_TOKEN.sub(_wget_replace, text)
