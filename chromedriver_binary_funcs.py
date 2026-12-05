"""مولّد تلقائياً — مكتبة chromedriver_binary لـ APL.

مكتبة chromedriver_binary للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chromedriver_binary، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHROMEDRIVER_BINARY_FUNCS = {
    "تشروميدريفير_بيناري_أضف_تشروميدريفير_إلى_مسار": "chromedriver_binary.add_chromedriver_to_path",
    "تشروميدريفير_بيناري_وتيلس_برينت_تشروميدريفير_مسار": "chromedriver_binary.utils.print_chromedriver_path",
    "تشروميدريفير_بيناري_وتيلس_تشيك_فيرسيون": "chromedriver_binary.utils.check_version",
    "تشروميدريفير_بيناري_وتيلس_جد_بيناري_ين_مسار": "chromedriver_binary.utils.find_binary_in_path",
    "تشروميدريفير_بيناري_وتيلس_جلب_تشروم_ماجور_فيرسيون": "chromedriver_binary.utils.get_chrome_major_version",
    "تشروميدريفير_بيناري_وتيلس_جلب_تشروميدريفير_فيلينام": "chromedriver_binary.utils.get_chromedriver_filename",
    "تشروميدريفير_بيناري_وتيلس_جلب_تشروميدريفير_مسار": "chromedriver_binary.utils.get_chromedriver_path",
    "تشروميدريفير_بيناري_وتيلس_جلب_تشروميدريفير_ورل": "chromedriver_binary.utils.get_chromedriver_url",
    "تشروميدريفير_بيناري_وتيلس_جلب_فاريابل_سيباراتور": "chromedriver_binary.utils.get_variable_separator",
    "تشروميدريفير_بيناري_وتيلس_جلب_لاتيست_ريليس_فور_فيرسيون": "chromedriver_binary.utils.get_latest_release_for_version",
    "تشروميدريفير_بيناري_وتيلس_جلب_لاتيست_ليجاسي_ريليس_فور_فيرسيون": "chromedriver_binary.utils.get_latest_legacy_release_for_version",
    "تشروميدريفير_بيناري_وتيلس_جلب_ليجاسي_تشروميدريفير_ورل": "chromedriver_binary.utils.get_legacy_chromedriver_url",
}

CHROMEDRIVER_BINARY_CONSTS = {
}

IMPORT_MODULES = ['chromedriver_binary', 'chromedriver_binary.utils']
IMPORT_CHECK = r"(?<![\w.])(?:chromedriver_binary)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHROMEDRIVER_BINARY_HELP = [
    "# chromedriver_binary - مكتبة chromedriver_binary للغة APL",
]

_CHROMEDRIVER_BINARY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chromedriver_binary_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHROMEDRIVER_BINARY_CONSTS:
        return CHROMEDRIVER_BINARY_CONSTS[word]
    if word in CHROMEDRIVER_BINARY_FUNCS:
        return CHROMEDRIVER_BINARY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHROMEDRIVER_BINARY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHROMEDRIVER_BINARY_TOKEN.sub(_chromedriver_binary_replace, text)
