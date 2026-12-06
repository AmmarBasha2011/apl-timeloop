"""مولّد تلقائياً — مكتبة timeloop لـ APL.

مكتبة timeloop للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية timeloop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIMELOOP_FUNCS = {
    "تيميلوب_اب_تيميلوب": "timeloop.app.Timeloop",
    "تيميلوب_اب_تيميلوب_إيقاف": "timeloop.app.Timeloop.stop",
    "تيميلوب_اب_تيميلوب_بدء": "timeloop.app.Timeloop.start",
    "تيميلوب_اب_تيميلوب_جوب": "timeloop.app.Timeloop.job",
    "تيميلوب_جوب_جوب": "timeloop.job.Job",
    "تيميلوب_جوب_جوب_إيقاف": "timeloop.job.Job.stop",
    "تيميلوب_جوب_جوب_شغّل": "timeloop.job.Job.run",
    "تيميلوب_هيلبيرس_سيرفيك_شوتدون": "timeloop.helpers.service_shutdown",
    "تيميلوب_يكسيبتيونس_سيرفيك_يكسيت": "timeloop.exceptions.ServiceExit",
}

TIMELOOP_CONSTS = {
}

IMPORT_MODULES = ['timeloop', 'timeloop.app', 'timeloop.exceptions', 'timeloop.helpers', 'timeloop.job']
IMPORT_CHECK = r"(?<![\w.])(?:timeloop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIMELOOP_HELP = [
    "# timeloop - مكتبة timeloop للغة APL",
]

_TIMELOOP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _timeloop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIMELOOP_CONSTS:
        return TIMELOOP_CONSTS[word]
    if word in TIMELOOP_FUNCS:
        return TIMELOOP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIMELOOP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIMELOOP_TOKEN.sub(_timeloop_replace, text)
