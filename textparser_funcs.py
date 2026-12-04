"""مولّد تلقائياً — مكتبة textparser لـ APL.

مكتبة textparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTPARSER_FUNCS = {
    "تيكستبارسير_أي": "textparser.Any",
    "تيكستبارسير_أي_طابق": "textparser.Any.match",
    "تيكستبارسير_أي_ونتيل": "textparser.AnyUntil",
    "تيكستبارسير_أي_ونتيل_طابق": "textparser.AnyUntil.match",
    "تيكستبارسير_اند": "textparser.And",
    "تيكستبارسير_اند_طابق": "textparser.And.match",
    "تيكستبارسير_باتيرن": "textparser.Pattern",
    "تيكستبارسير_باتيرن_طابق": "textparser.Pattern.match",
    "تيكستبارسير_بارس_خطأ": "textparser.ParseError",
    "تيكستبارسير_بارسير": "textparser.Parser",
    "تيكستبارسير_بارسير_بارس": "textparser.Parser.parse",
    "تيكستبارسير_بارسير_توكين_سبيكس": "textparser.Parser.token_specs",
    "تيكستبارسير_بارسير_توكينيز": "textparser.Parser.tokenize",
    "تيكستبارسير_بارسير_جرامار": "textparser.Parser.grammar",
    "تيكستبارسير_بارسير_كيوردس": "textparser.Parser.keywords",
    "تيكستبارسير_تاج": "textparser.Tag",
    "تيكستبارسير_تاج_طابق": "textparser.Tag.match",
    "تيكستبارسير_تسلسل": "textparser.Sequence",
    "تيكستبارسير_تسلسل_طابق": "textparser.Sequence.match",
    "تيكستبارسير_تشويك": "textparser.Choice",
    "تيكستبارسير_تشويك_2": "textparser.choice",
    "تيكستبارسير_تشويك_طابق": "textparser.Choice.match",
    "تيكستبارسير_تشويك_قاموس": "textparser.ChoiceDict",
    "تيكستبارسير_تشويك_قاموس_طابق": "textparser.ChoiceDict.match",
    "تيكستبارسير_توكين": "textparser.Token",
    "تيكستبارسير_توكينيز_خطأ": "textparser.TokenizeError",
    "تيكستبارسير_توكينيز_ينيت": "textparser.tokenize_init",
    "تيكستبارسير_جرامار": "textparser.Grammar",
    "تيكستبارسير_جرامار_بارس": "textparser.Grammar.parse",
    "تيكستبارسير_جرامار_خطأ": "textparser.GrammarError",
    "تيكستبارسير_خطأ": "textparser.Error",
    "تيكستبارسير_ديليميتيد_قائمة": "textparser.DelimitedList",
    "تيكستبارسير_ديليميتيد_قائمة_طابق": "textparser.DelimitedList.match",
    "تيكستبارسير_ريبلاك_بلوكس": "textparser.replace_blocks",
    "تيكستبارسير_ريبيتيد": "textparser.Repeated",
    "تيكستبارسير_ريبيتيد_طابق": "textparser.Repeated.match",
    "تيكستبارسير_ريبيتيد_قاموس": "textparser.RepeatedDict",
    "تيكستبارسير_ريبيتيد_قاموس_طابق": "textparser.RepeatedDict.match",
    "تيكستبارسير_زيرو_ور_مور": "textparser.ZeroOrMore",
    "تيكستبارسير_زيرو_ور_مور_قاموس": "textparser.ZeroOrMoreDict",
    "تيكستبارسير_سطر": "textparser.line",
    "تيكستبارسير_فوروارد": "textparser.Forward",
    "تيكستبارسير_فوروارد_طابق": "textparser.Forward.match",
    "تيكستبارسير_كولومن": "textparser.column",
    "تيكستبارسير_ماركوب_سطر": "textparser.markup_line",
    "تيكستبارسير_نو_طابق": "textparser.NoMatch",
    "تيكستبارسير_نو_طابق_طابق": "textparser.NoMatch.match",
    "تيكستبارسير_نوت": "textparser.Not",
    "تيكستبارسير_نوت_طابق": "textparser.Not.match",
    "تيكستبارسير_واحد_ور_مور": "textparser.OneOrMore",
    "تيكستبارسير_واحد_ور_مور_قاموس": "textparser.OneOrMoreDict",
    "تيكستبارسير_وبتيونال": "textparser.Optional",
    "تيكستبارسير_وبتيونال_طابق": "textparser.Optional.match",
}

TEXTPARSER_CONSTS = {
}

IMPORT_MODULES = ['textparser']
IMPORT_CHECK = r"(?<![\w.])(?:textparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTPARSER_HELP = [
    "# textparser - مكتبة textparser للغة APL",
]

_TEXTPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTPARSER_CONSTS:
        return TEXTPARSER_CONSTS[word]
    if word in TEXTPARSER_FUNCS:
        return TEXTPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTPARSER_TOKEN.sub(_textparser_replace, text)
