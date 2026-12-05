"""مولّد تلقائياً — مكتبة vonage_sms لـ APL.

مكتبة vonage_sms للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vonage_sms، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VONAGE_SMS_FUNCS = {
    "فوناج_سمس_ريسبونسيس_سمس_ريسبونس": "vonage_sms.responses.SmsResponse",
    "فوناج_سمس_ريسبونسيس_ميساج_ريسبونس": "vonage_sms.responses.MessageResponse",
    "فوناج_سمس_ريكويستس_سمس_ميساج": "vonage_sms.requests.SmsMessage",
    "فوناج_سمس_ريكويستس_سمس_ميساج_فاليدات_بودي": "vonage_sms.requests.SmsMessage.validate_body",
    "فوناج_سمس_ريكويستس_سمس_ميساج_فاليدات_نوع": "vonage_sms.requests.SmsMessage.validate_type",
    "فوناج_سمس_سمس_سمس": "vonage_sms.sms.Sms",
    "فوناج_سمس_سمس_سمس_سوبميت_سمس_كونفيرسيون": "vonage_sms.sms.Sms.submit_sms_conversion",
    "فوناج_سمس_سمس_سمس_سيند": "vonage_sms.sms.Sms.send",
    "فوناج_سمس_يرورس_بارتيال_فيلور_خطأ": "vonage_sms.errors.PartialFailureError",
    "فوناج_سمس_يرورس_سمس_خطأ": "vonage_sms.errors.SmsError",
}

VONAGE_SMS_CONSTS = {
}

IMPORT_MODULES = ['vonage_sms', 'vonage_sms.errors', 'vonage_sms.requests', 'vonage_sms.responses', 'vonage_sms.sms']
IMPORT_CHECK = r"(?<![\w.])(?:vonage_sms)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VONAGE_SMS_HELP = [
    "# vonage_sms - مكتبة vonage_sms للغة APL",
]

_VONAGE_SMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vonage_sms_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VONAGE_SMS_CONSTS:
        return VONAGE_SMS_CONSTS[word]
    if word in VONAGE_SMS_FUNCS:
        return VONAGE_SMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VONAGE_SMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VONAGE_SMS_TOKEN.sub(_vonage_sms_replace, text)
