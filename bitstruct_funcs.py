"""مولّد تلقائياً — مكتبة bitstruct لـ APL.

مكتبة bitstruct للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bitstruct، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BITSTRUCT_FUNCS = {
    "بيتستروكت_باك": "bitstruct.pack",
    "بيتستروكت_باك_قاموس": "bitstruct.pack_dict",
    "بيتستروكت_باك_ينتو": "bitstruct.pack_into",
    "بيتستروكت_باك_ينتو_قاموس": "bitstruct.pack_into_dict",
    "بيتستروكت_بيتيسواب": "bitstruct.byteswap",
    "بيتستروكت_خطأ": "bitstruct.Error",
    "بيتستروكت_ك_باك": "bitstruct.c.pack",
    "بيتستروكت_ك_باك_قاموس": "bitstruct.c.pack_dict",
    "بيتستروكت_ك_باك_ينتو": "bitstruct.c.pack_into",
    "بيتستروكت_ك_باك_ينتو_قاموس": "bitstruct.c.pack_into_dict",
    "بيتستروكت_ك_بيتيسواب": "bitstruct.c.byteswap",
    "بيتستروكت_ك_كالكسيز": "bitstruct.c.calcsize",
    "بيتستروكت_ك_كومبيل": "bitstruct.c.compile",
    "بيتستروكت_ك_كومبيليد_فورمات": "bitstruct.c.CompiledFormat",
    "بيتستروكت_ك_كومبيليد_فورمات_باك": "bitstruct.c.CompiledFormat.pack",
    "بيتستروكت_ك_كومبيليد_فورمات_باك_ينتو": "bitstruct.c.CompiledFormat.pack_into",
    "بيتستروكت_ك_كومبيليد_فورمات_قاموس": "bitstruct.c.CompiledFormatDict",
    "بيتستروكت_ك_كومبيليد_فورمات_قاموس_باك": "bitstruct.c.CompiledFormatDict.pack",
    "بيتستروكت_ك_كومبيليد_فورمات_قاموس_باك_ينتو": "bitstruct.c.CompiledFormatDict.pack_into",
    "بيتستروكت_ك_كومبيليد_فورمات_قاموس_كالكسيز": "bitstruct.c.CompiledFormatDict.calcsize",
    "بيتستروكت_ك_كومبيليد_فورمات_قاموس_ونباك": "bitstruct.c.CompiledFormatDict.unpack",
    "بيتستروكت_ك_كومبيليد_فورمات_قاموس_ونباك_فروم": "bitstruct.c.CompiledFormatDict.unpack_from",
    "بيتستروكت_ك_كومبيليد_فورمات_كالكسيز": "bitstruct.c.CompiledFormat.calcsize",
    "بيتستروكت_ك_كومبيليد_فورمات_ونباك": "bitstruct.c.CompiledFormat.unpack",
    "بيتستروكت_ك_كومبيليد_فورمات_ونباك_فروم": "bitstruct.c.CompiledFormat.unpack_from",
    "بيتستروكت_ك_ونباك": "bitstruct.c.unpack",
    "بيتستروكت_ك_ونباك_فروم": "bitstruct.c.unpack_from",
    "بيتستروكت_ك_ونباك_فروم_قاموس": "bitstruct.c.unpack_from_dict",
    "بيتستروكت_ك_ونباك_قاموس": "bitstruct.c.unpack_dict",
    "بيتستروكت_كالكسيز": "bitstruct.calcsize",
    "بيتستروكت_كومبيل": "bitstruct.compile",
    "بيتستروكت_كومبيليد_فورمات": "bitstruct.CompiledFormat",
    "بيتستروكت_كومبيليد_فورمات_باك": "bitstruct.CompiledFormat.pack",
    "بيتستروكت_كومبيليد_فورمات_باك_ينتو": "bitstruct.CompiledFormat.pack_into",
    "بيتستروكت_كومبيليد_فورمات_قاموس": "bitstruct.CompiledFormatDict",
    "بيتستروكت_كومبيليد_فورمات_قاموس_باك": "bitstruct.CompiledFormatDict.pack",
    "بيتستروكت_كومبيليد_فورمات_قاموس_باك_ينتو": "bitstruct.CompiledFormatDict.pack_into",
    "بيتستروكت_كومبيليد_فورمات_قاموس_ونباك": "bitstruct.CompiledFormatDict.unpack",
    "بيتستروكت_كومبيليد_فورمات_قاموس_ونباك_فروم": "bitstruct.CompiledFormatDict.unpack_from",
    "بيتستروكت_كومبيليد_فورمات_ونباك": "bitstruct.CompiledFormat.unpack",
    "بيتستروكت_كومبيليد_فورمات_ونباك_فروم": "bitstruct.CompiledFormat.unpack_from",
    "بيتستروكت_ونباك": "bitstruct.unpack",
    "بيتستروكت_ونباك_فروم": "bitstruct.unpack_from",
    "بيتستروكت_ونباك_فروم_قاموس": "bitstruct.unpack_from_dict",
    "بيتستروكت_ونباك_قاموس": "bitstruct.unpack_dict",
}

BITSTRUCT_CONSTS = {
}

IMPORT_MODULES = ['bitstruct', 'bitstruct.c']
IMPORT_CHECK = r"(?<![\w.])(?:bitstruct)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BITSTRUCT_HELP = [
    "# bitstruct - مكتبة bitstruct للغة APL",
]

_BITSTRUCT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bitstruct_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BITSTRUCT_CONSTS:
        return BITSTRUCT_CONSTS[word]
    if word in BITSTRUCT_FUNCS:
        return BITSTRUCT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BITSTRUCT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BITSTRUCT_TOKEN.sub(_bitstruct_replace, text)
