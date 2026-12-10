"""مولّد تلقائياً — مكتبة django_stubs_ext لـ APL.

مكتبة django_stubs_ext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_stubs_ext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_STUBS_EXT_FUNCS = {
    "دجانجو_ستوبس_يكست_أنواع_أي_اتر_الويد": "django_stubs_ext.types.AnyAttrAllowed",
    "دجانجو_ستوبس_يكست_انوتاتيونس_انوتاتيونس": "django_stubs_ext.annotations.Annotations",
    "دجانجو_ستوبس_يكست_باتش_MP_جينيريك": "django_stubs_ext.patch.MPGeneric",
    "دجانجو_ستوبس_يكست_باتش_مونكيباتش": "django_stubs_ext.patch.monkeypatch",
    "دجانجو_ستوبس_يكست_دب_موديلس_ماناجير_ريلاتيد_ماناجير": "django_stubs_ext.db.models.manager.RelatedManager",
    "دجانجو_ستوبس_يكست_دب_موديلس_ماناجير_كثير_ريلاتيد_ماناجير": "django_stubs_ext.db.models.manager.ManyRelatedManager",
}

DJANGO_STUBS_EXT_CONSTS = {
    "دجانجو_ستوبس_يكست_أنواع_TYPE_تشيكينج": "django_stubs_ext.types.TYPE_CHECKING",
    "دجانجو_ستوبس_يكست_باتش_TYPE_تشيكينج": "django_stubs_ext.patch.TYPE_CHECKING",
    "دجانجو_ستوبس_يكست_دب_راوتير_TYPE_تشيكينج": "django_stubs_ext.db.router.TYPE_CHECKING",
    "دجانجو_ستوبس_يكست_دب_موديلس_TYPE_تشيكينج": "django_stubs_ext.db.models.TYPE_CHECKING",
    "دجانجو_ستوبس_يكست_دب_موديلس_ماناجير_TYPE_تشيكينج": "django_stubs_ext.db.models.manager.TYPE_CHECKING",
}

IMPORT_MODULES = ['django_stubs_ext', 'django_stubs_ext.annotations', 'django_stubs_ext.db.models', 'django_stubs_ext.db.models.manager', 'django_stubs_ext.db.router', 'django_stubs_ext.patch', 'django_stubs_ext.types']
IMPORT_CHECK = r"(?<![\w.])(?:django_stubs_ext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_STUBS_EXT_HELP = [
    "# django_stubs_ext - مكتبة django_stubs_ext للغة APL",
]

_DJANGO_STUBS_EXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_stubs_ext_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_STUBS_EXT_CONSTS:
        return DJANGO_STUBS_EXT_CONSTS[word]
    if word in DJANGO_STUBS_EXT_FUNCS:
        return DJANGO_STUBS_EXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_STUBS_EXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_STUBS_EXT_TOKEN.sub(_django_stubs_ext_replace, text)
