"""مولّد تلقائياً — مكتبة fastapi_sqlalchemy_monitor لـ APL.

مكتبة fastapi_sqlalchemy_monitor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_sqlalchemy_monitor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_SQLALCHEMY_MONITOR_FUNCS = {
    "فاستابي_سقلالتشيمي_مونيتور_إحصاءات_التشيمي_إحصاءات": "fastapi_sqlalchemy_monitor.statistics.AlchemyStatistics",
    "فاستابي_سقلالتشيمي_مونيتور_إحصاءات_التشيمي_إحصاءات_أضف_كويري_حالة": "fastapi_sqlalchemy_monitor.statistics.AlchemyStatistics.add_query_stat",
    "فاستابي_سقلالتشيمي_مونيتور_إحصاءات_كويري_ستاتيستيك": "fastapi_sqlalchemy_monitor.statistics.QueryStatistic",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_أقصى_إجمالي_ينفوكاتيون_اكتيون": "fastapi_sqlalchemy_monitor.action.MaxTotalInvocationAction",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_اكتيون": "fastapi_sqlalchemy_monitor.action.Action",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_اكتيون_هاندل": "fastapi_sqlalchemy_monitor.action.Action.handle",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_برينت_إحصاءات": "fastapi_sqlalchemy_monitor.action.PrintStatistics",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_برينت_إحصاءات_هاندل": "fastapi_sqlalchemy_monitor.action.PrintStatistics.handle",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_خطأ_أقصى_إجمالي_ينفوكاتيون": "fastapi_sqlalchemy_monitor.action.ErrorMaxTotalInvocation",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_ريس_أقصى_إجمالي_ينفوكاتيون": "fastapi_sqlalchemy_monitor.action.RaiseMaxTotalInvocation",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_سجل_إحصاءات": "fastapi_sqlalchemy_monitor.action.LogStatistics",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_سجل_إحصاءات_هاندل": "fastapi_sqlalchemy_monitor.action.LogStatistics.handle",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_كونديتيونال_اكتيون": "fastapi_sqlalchemy_monitor.action.ConditionalAction",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_كونديتيونال_اكتيون_هاندل": "fastapi_sqlalchemy_monitor.action.ConditionalAction.handle",
    "فاستابي_سقلالتشيمي_مونيتور_اكتيون_وارن_أقصى_إجمالي_ينفوكاتيون": "fastapi_sqlalchemy_monitor.action.WarnMaxTotalInvocation",
    "فاستابي_سقلالتشيمي_مونيتور_ميدليوار_SQL_التشيمي_مونيتور": "fastapi_sqlalchemy_monitor.middleware.SQLAlchemyMonitor",
    "فاستابي_سقلالتشيمي_مونيتور_ميدليوار_SQL_التشيمي_مونيتور_بعد_كورسور_يكسيكوت": "fastapi_sqlalchemy_monitor.middleware.SQLAlchemyMonitor.after_cursor_execute",
    "فاستابي_سقلالتشيمي_مونيتور_ميدليوار_SQL_التشيمي_مونيتور_ديسباتش": "fastapi_sqlalchemy_monitor.middleware.SQLAlchemyMonitor.dispatch",
    "فاستابي_سقلالتشيمي_مونيتور_ميدليوار_SQL_التشيمي_مونيتور_عند_دو_ورم_يكسيكوت": "fastapi_sqlalchemy_monitor.middleware.SQLAlchemyMonitor.on_do_orm_execute",
    "فاستابي_سقلالتشيمي_مونيتور_ميدليوار_SQL_التشيمي_مونيتور_قبل_كورسور_يكسيكوت": "fastapi_sqlalchemy_monitor.middleware.SQLAlchemyMonitor.before_cursor_execute",
    "فاستابي_سقلالتشيمي_مونيتور_ميدليوار_SQL_التشيمي_مونيتور_ينيت_إحصاءات": "fastapi_sqlalchemy_monitor.middleware.SQLAlchemyMonitor.init_statistics",
}

FASTAPI_SQLALCHEMY_MONITOR_CONSTS = {
}

IMPORT_MODULES = ['fastapi_sqlalchemy_monitor', 'fastapi_sqlalchemy_monitor.action', 'fastapi_sqlalchemy_monitor.middleware', 'fastapi_sqlalchemy_monitor.statistics']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_sqlalchemy_monitor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_SQLALCHEMY_MONITOR_HELP = [
    "# fastapi_sqlalchemy_monitor - مكتبة fastapi_sqlalchemy_monitor للغة APL",
]

_FASTAPI_SQLALCHEMY_MONITOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_sqlalchemy_monitor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_SQLALCHEMY_MONITOR_CONSTS:
        return FASTAPI_SQLALCHEMY_MONITOR_CONSTS[word]
    if word in FASTAPI_SQLALCHEMY_MONITOR_FUNCS:
        return FASTAPI_SQLALCHEMY_MONITOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_SQLALCHEMY_MONITOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_SQLALCHEMY_MONITOR_TOKEN.sub(_fastapi_sqlalchemy_monitor_replace, text)
