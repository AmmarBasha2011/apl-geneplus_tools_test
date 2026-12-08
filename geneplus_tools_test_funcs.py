"""مولّد تلقائياً — مكتبة geneplus_tools_test لـ APL.

مكتبة geneplus_tools_test للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geneplus_tools_test، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GENEPLUS_TOOLS_TEST_FUNCS = {
    "جينيبلوس_تولس_تيست_جلب_كلينت": "geneplus_tools_test.get_client",
    "جينيبلوس_تولس_تيست_جين_زائد_API_خطأ": "geneplus_tools_test.GenePlusAPIError",
    "جينيبلوس_تولس_تيست_جين_زائد_إعداد_خطأ": "geneplus_tools_test.GenePlusConfigError",
    "جينيبلوس_تولس_تيست_جين_زائد_اوث_خطأ": "geneplus_tools_test.GenePlusAuthError",
    "جينيبلوس_تولس_تيست_جين_زائد_خطأ": "geneplus_tools_test.GenePlusError",
    "جينيبلوس_تولس_تيست_جين_زائد_كلينت": "geneplus_tools_test.GenePlusClient",
    "جينيبلوس_تولس_تيست_جين_زائد_كلينت_بينج": "geneplus_tools_test.GenePlusClient.ping",
    "جينيبلوس_تولس_تيست_جين_زائد_كلينت_جلب_معلومات": "geneplus_tools_test.GenePlusClient.get_info",
    "جينيبلوس_تولس_تيست_جين_زائد_كونيكتيون_خطأ": "geneplus_tools_test.GenePlusConnectionError",
    "جينيبلوس_تولس_تيست_كلي_مين": "geneplus_tools_test.cli.main",
}

GENEPLUS_TOOLS_TEST_CONSTS = {
    "جينيبلوس_تولس_تيست_جين_زائد_كلينت_افتراضي_BASE_URL": "geneplus_tools_test.GenePlusClient.DEFAULT_BASE_URL",
}

IMPORT_MODULES = ['geneplus_tools_test', 'geneplus_tools_test.cli']
IMPORT_CHECK = r"(?<![\w.])(?:geneplus_tools_test)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GENEPLUS_TOOLS_TEST_HELP = [
    "# geneplus_tools_test - مكتبة geneplus_tools_test للغة APL",
]

_GENEPLUS_TOOLS_TEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geneplus_tools_test_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GENEPLUS_TOOLS_TEST_CONSTS:
        return GENEPLUS_TOOLS_TEST_CONSTS[word]
    if word in GENEPLUS_TOOLS_TEST_FUNCS:
        return GENEPLUS_TOOLS_TEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GENEPLUS_TOOLS_TEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GENEPLUS_TOOLS_TEST_TOKEN.sub(_geneplus_tools_test_replace, text)
