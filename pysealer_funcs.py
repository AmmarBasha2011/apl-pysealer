"""مولّد تلقائياً — مكتبة pysealer لـ APL.

مكتبة pysealer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysealer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSEALER_FUNCS = {
    "بيسيلير_أضف_ديكوراتورس_أضف_ديكوراتورس": "pysealer.add_decorators.add_decorators",
    "بيسيلير_أضف_ديكوراتورس_أضف_ديكوراتورس_إلى_فولدير": "pysealer.add_decorators.add_decorators_to_folder",
    "بيسيلير_احذف_ديكوراتورس_احذف_ديكوراتورس": "pysealer.remove_decorators.remove_decorators",
    "بيسيلير_احذف_ديكوراتورس_احذف_ديكوراتورس_فروم_فولدير": "pysealer.remove_decorators.remove_decorators_from_folder",
    "بيسيلير_تشيك_ديكوراتورس_تشيك_ديكوراتورس": "pysealer.check_decorators.check_decorators",
    "بيسيلير_تشيك_ديكوراتورس_تشيك_ديكوراتورس_ين_فولدير": "pysealer.check_decorators.check_decorators_in_folder",
    "بيسيلير_جيت_بر_كوميت_إنشاء_هوك_سكريبت": "pysealer.git_pre_commit.create_hook_script",
    "بيسيلير_جيت_بر_كوميت_جلب_جيت_روت": "pysealer.git_pre_commit.get_git_root",
    "بيسيلير_جيت_بر_كوميت_جلب_هوك_ستاتوس": "pysealer.git_pre_commit.get_hook_status",
    "بيسيلير_جيت_بر_كوميت_هل_جيت_ريبوسيتوري": "pysealer.git_pre_commit.is_git_repository",
    "بيسيلير_جيت_بر_كوميت_ونينستال_هوك": "pysealer.git_pre_commit.uninstall_hook",
    "بيسيلير_جيت_بر_كوميت_ينستال_هوك": "pysealer.git_pre_commit.install_hook",
    "بيسيلير_جيت_ديف_جلب_فونكتيون_ديف": "pysealer.git_diff.get_function_diff",
    "بيسيلير_جيت_ديف_جلب_كانديدات_جيت_ريفس": "pysealer.git_diff.get_candidate_git_refs",
    "بيسيلير_جيت_ديف_جلب_ملف_فروم_جيت": "pysealer.git_diff.get_file_from_git",
    "بيسيلير_جيت_ديف_جينيرات_فونكتيون_ديف": "pysealer.git_diff.generate_function_diff",
    "بيسيلير_جيت_ديف_هل_جيت_افيلابل": "pysealer.git_diff.is_git_available",
    "بيسيلير_جيت_ديف_يكستراكت_فونكتيون_فروم_ساورك": "pysealer.git_diff.extract_function_from_source",
    "بيسيلير_جيثوب_سيكريتس_أضف_سيكريت_إلى_جيثوب": "pysealer.github_secrets.add_secret_to_github",
    "بيسيلير_جيثوب_سيكريتس_جلب_ريبو_معلومات": "pysealer.github_secrets.get_repo_info",
    "بيسيلير_جيثوب_سيكريتس_سيتوب_جيثوب_سيكريتس": "pysealer.github_secrets.setup_github_secrets",
    "بيسيلير_كلي_احذف": "pysealer.cli.remove",
    "بيسيلير_كلي_تشيك": "pysealer.cli.check",
    "بيسيلير_كلي_فيرسيون": "pysealer.cli.version",
    "بيسيلير_كلي_فيرسيون_رد_نداء": "pysealer.cli.version_callback",
    "بيسيلير_كلي_قفل": "pysealer.cli.lock",
    "بيسيلير_كلي_مين": "pysealer.cli.main",
    "بيسيلير_كلي_ينيت": "pysealer.cli.init",
}

PYSEALER_CONSTS = {
}

IMPORT_MODULES = ['pysealer', 'pysealer.add_decorators', 'pysealer.check_decorators', 'pysealer.cli', 'pysealer.git_diff', 'pysealer.git_pre_commit', 'pysealer.github_secrets', 'pysealer.remove_decorators']
IMPORT_CHECK = r"(?<![\w.])(?:pysealer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSEALER_HELP = [
    "# pysealer - مكتبة pysealer للغة APL",
]

_PYSEALER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysealer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSEALER_CONSTS:
        return PYSEALER_CONSTS[word]
    if word in PYSEALER_FUNCS:
        return PYSEALER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSEALER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSEALER_TOKEN.sub(_pysealer_replace, text)
