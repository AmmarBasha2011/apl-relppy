"""مولّد تلقائياً — مكتبة relppy لـ APL.

مكتبة relppy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية relppy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RELPPY_FUNCS = {
    "ريلبي_بروتوكول_بروسيس_يو": "relppy.protocol.process_io",
    "ريلبي_بروتوكول_ميساج": "relppy.protocol.Message",
    "ريلبي_بروتوكول_ميساج_باك": "relppy.protocol.Message.pack",
    "ريلبي_بروتوكول_ميساج_ريكف": "relppy.protocol.Message.recv",
    "ريلبي_بروتوكول_ميساج_سيند": "relppy.protocol.Message.send",
    "ريلبي_بروتوكول_ميساج_سيند_اك": "relppy.protocol.Message.sendAck",
    "ريلبي_بروتوكول_ميساج_ونباك": "relppy.protocol.Message.unpack",
    "ريلبي_سجل_هاندلير_ريلب_هاندلير": "relppy.log_handler.RelpHandler",
    "ريلبي_سجل_هاندلير_ريلب_هاندلير_أغلق": "relppy.log_handler.RelpHandler.close",
    "ريلبي_سجل_هاندلير_ريلب_هاندلير_إنشاء_سوكيت": "relppy.log_handler.RelpHandler.createSocket",
    "ريلبي_سجل_هاندلير_ريلب_هاندلير_يميت": "relppy.log_handler.RelpHandler.emit",
    "ريلبي_سيرفير_ريلب_تدفق_هاندلير": "relppy.server.RelpStreamHandler",
    "ريلبي_سيرفير_ريلب_تدفق_هاندلير_دو_أغلق": "relppy.server.RelpStreamHandler.do_close",
    "ريلبي_سيرفير_ريلب_تدفق_هاندلير_دو_أي": "relppy.server.RelpStreamHandler.do_any",
    "ريلبي_سيرفير_ريلب_تدفق_هاندلير_دو_افتح": "relppy.server.RelpStreamHandler.do_open",
    "ريلبي_سيرفير_ريلب_تدفق_هاندلير_دو_سيسلوج": "relppy.server.RelpStreamHandler.do_syslog",
    "ريلبي_سيرفير_ريلب_تدفق_هاندلير_فينيش": "relppy.server.RelpStreamHandler.finish",
    "ريلبي_سيرفير_ريلب_تدفق_هاندلير_هاندل": "relppy.server.RelpStreamHandler.handle",
    "ريلبي_كلينت_ريلب_TCP_كلينت": "relppy.client.RelpTCPClient",
    "ريلبي_كلينت_ريلب_TCP_كلينت_أغلق": "relppy.client.RelpTCPClient.close",
    "ريلبي_كلينت_ريلب_TCP_كلينت_إنشاء_كونيكتيون": "relppy.client.RelpTCPClient.create_connection",
    "ريلبي_كلينت_ريلب_TCP_كلينت_اكير": "relppy.client.RelpTCPClient.acker",
    "ريلبي_كلينت_ريلب_TCP_كلينت_تري_ريسيند": "relppy.client.RelpTCPClient.try_resend",
    "ريلبي_كلينت_ريلب_TCP_كلينت_ريسيند": "relppy.client.RelpTCPClient.resend",
    "ريلبي_كلينت_ريلب_TCP_كلينت_ريلب_نيجو": "relppy.client.RelpTCPClient.relp_nego",
    "ريلبي_كلينت_ريلب_TCP_كلينت_سيند_كوماند": "relppy.client.RelpTCPClient.send_command",
    "ريلبي_كلينت_ريلب_TCP_كلينت_سيندير": "relppy.client.RelpTCPClient.sender",
    "ريلبي_كلينت_ريلب_TCP_كلينت_سيندير_سيند": "relppy.client.RelpTCPClient.sender_send",
    "ريلبي_كلينت_ريلب_تلس_كلينت": "relppy.client.RelpTlsClient",
    "ريلبي_كلينت_ريلب_تلس_كلينت_إنشاء_كونيكتيون": "relppy.client.RelpTlsClient.create_connection",
    "ريلبي_كلينت_ريلب_ونيكس_كلينت": "relppy.client.RelpUnixClient",
    "ريلبي_كلينت_ريلب_ونيكس_كلينت_إنشاء_كونيكتيون": "relppy.client.RelpUnixClient.create_connection",
    "ريلبي_مين_تلسكلينت_خيار": "relppy.main.tlsclient_option",
    "ريلبي_مين_تلسيرفير_خيار": "relppy.main.tlsserver_option",
    "ريلبي_مين_فيربوس_خيار": "relppy.main.verbose_option",
    "ريلبي_مين_لوجير_تلس_خيارات": "relppy.main.logger_tls_options",
    "ريلبي_مين_هوستبورت_خيار": "relppy.main.hostport_option",
    "ريلبي_مين_ينكودينج_خيار": "relppy.main.encoding_option",
}

RELPPY_CONSTS = {
    "ريلبي_بروتوكول_بوفسيز": "relppy.protocol.BUFSIZE",
    "ريلبي_بروتوكول_فيرسيون": "relppy.protocol.VERSION",
    "ريلبي_فيرسيون_فيرسيون": "relppy.version.VERSION",
    "ريلبي_كلينت_ريلب_TCP_كلينت_MAX_TXNR": "relppy.client.RelpTCPClient.MAX_TXNR",
    "ريلبي_مين_فيرسيون": "relppy.main.VERSION",
}

IMPORT_MODULES = ['relppy', 'relppy.client', 'relppy.log_handler', 'relppy.main', 'relppy.protocol', 'relppy.server', 'relppy.version']
IMPORT_CHECK = r"(?<![\w.])(?:relppy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RELPPY_HELP = [
    "# relppy - مكتبة relppy للغة APL",
]

_RELPPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _relppy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RELPPY_CONSTS:
        return RELPPY_CONSTS[word]
    if word in RELPPY_FUNCS:
        return RELPPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RELPPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RELPPY_TOKEN.sub(_relppy_replace, text)
