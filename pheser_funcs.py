"""مولّد تلقائياً — مكتبة pheser لـ APL.

مكتبة pheser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pheser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PHESER_FUNCS = {
    "فيسير_باتش_باتش_بروسيس": "pheser.batch.batch_process",
    "فيسير_ريداكتور_ريداكت": "pheser.redactor.redact",
    "فيسير_ريماكير_ريماك": "pheser.remaker.remake",
    "فيسير_سكانير_سكان": "pheser.scanner.scan",
    "فيسير_كلي_مين": "pheser.cli.main",
    "فيسير_كلينير_كلين": "pheser.cleaner.clean",
    "فيسير_كلينير_كلين_كل": "pheser.cleaner.clean_all",
    "فيسير_كومبار_كومبار": "pheser.compare.compare",
    "فيسير_وتيلس_اوتبوت_مسار": "pheser.utils.output_path",
    "فيسير_وتيلس_تيميستامب": "pheser.utils.timestamp",
    "فيسير_وتيلس_جبس_إلى_ديج": "pheser.utils.gps_to_deg",
    "فيسير_وتيلس_ديج_إلى_راتيونال": "pheser.utils.deg_to_rational",
    "فيسير_وتيلس_ديكود_قيمة": "pheser.utils.decode_value",
    "فيسير_وتيلس_راتيونال_إلى_عشري": "pheser.utils.rational_to_float",
    "فيسير_وتيلس_ملف_حجم_فمت": "pheser.utils.file_size_fmt",
    "فيسير_وتيلس_ملف_هاش": "pheser.utils.file_hash",
    "فيسير_وتيلس_هل_سوبورتيد": "pheser.utils.is_supported",
    "فيسير_يكسبورتير_يكسبورت_ريبورت": "pheser.exporter.export_report",
}

PHESER_CONSTS = {
}

IMPORT_MODULES = ['pheser', 'pheser.batch', 'pheser.cleaner', 'pheser.cli', 'pheser.compare', 'pheser.exporter', 'pheser.redactor', 'pheser.remaker', 'pheser.scanner', 'pheser.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pheser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PHESER_HELP = [
    "# pheser - مكتبة pheser للغة APL",
]

_PHESER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pheser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PHESER_CONSTS:
        return PHESER_CONSTS[word]
    if word in PHESER_FUNCS:
        return PHESER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PHESER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PHESER_TOKEN.sub(_pheser_replace, text)
