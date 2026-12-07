"""مولّد تلقائياً — مكتبة kanasplit لـ APL.

مكتبة kanasplit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kanasplit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KANASPLIT_FUNCS = {
    "كاناسبليت_توكينيزير_توكينيز_نص_ويث_بوس": "kanasplit.tokenizer.tokenize_text_with_pos",
    "كاناسبليت_توكينيزير_فيتش_كلمات_باتش_فروم_جيشو": "kanasplit.tokenizer.fetch_words_batch_from_jisho",
    "كاناسبليت_توكينيزير_فيتش_كلمة_فروم_جيشو": "kanasplit.tokenizer.fetch_word_from_jisho",
    "كاناسبليت_توكينيزير_كلي": "kanasplit.tokenizer.cli",
    "كاناسبليت_توكينيزير_يكسبورت_ريسولتس_إلى_جسون": "kanasplit.tokenizer.export_results_to_json",
}

KANASPLIT_CONSTS = {
    "كاناسبليت_توكينيزير_MAX_CALLS": "kanasplit.tokenizer.MAX_CALLS",
    "كاناسبليت_توكينيزير_TEN_ثوانٍ": "kanasplit.tokenizer.TEN_SECONDS",
}

IMPORT_MODULES = ['kanasplit', 'kanasplit.tokenizer']
IMPORT_CHECK = r"(?<![\w.])(?:kanasplit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KANASPLIT_HELP = [
    "# kanasplit - مكتبة kanasplit للغة APL",
]

_KANASPLIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kanasplit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KANASPLIT_CONSTS:
        return KANASPLIT_CONSTS[word]
    if word in KANASPLIT_FUNCS:
        return KANASPLIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KANASPLIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KANASPLIT_TOKEN.sub(_kanasplit_replace, text)
