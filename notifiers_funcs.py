"""مولّد تلقائياً — مكتبة notifiers لـ APL.

مكتبة notifiers للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية notifiers، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOTIFIERS_FUNCS = {
    "نوتيفيرس_بروفيديرس_اربط_اربط": "notifiers.providers.join.Join",
    "نوتيفيرس_بروفيديرس_اربط_اربط_ديفيسيس": "notifiers.providers.join.JoinDevices",
    "نوتيفيرس_بروفيديرس_اربط_اربط_ديفيسيس_ستشيما": "notifiers.providers.join.JoinDevicesSchema",
    "نوتيفيرس_بروفيديرس_اربط_اربط_ستشيما": "notifiers.providers.join.JoinSchema",
    "نوتيفيرس_بروفيديرس_اربط_اربط_ميكسين": "notifiers.providers.join.JoinMixin",
    "نوتيفيرس_بروفيديرس_باجيردوتي_باجير_دوتي": "notifiers.providers.pagerduty.PagerDuty",
    "نوتيفيرس_بروفيديرس_باجيردوتي_باجير_دوتي_ستشيما": "notifiers.providers.pagerduty.PagerDutySchema",
    "نوتيفيرس_بروفيديرس_باجيردوتي_باجير_دوتي_لينك": "notifiers.providers.pagerduty.PagerDutyLink",
    "نوتيفيرس_بروفيديرس_باجيردوتي_باجير_دوتي_يماج": "notifiers.providers.pagerduty.PagerDutyImage",
    "نوتيفيرس_بروفيديرس_بوشبوليت_بوشبوليت": "notifiers.providers.pushbullet.Pushbullet",
    "نوتيفيرس_بروفيديرس_بوشبوليت_بوشبوليت_ديفيسيس": "notifiers.providers.pushbullet.PushbulletDevices",
    "نوتيفيرس_بروفيديرس_بوشبوليت_بوشبوليت_ديفيسيس_ستشيما": "notifiers.providers.pushbullet.PushbulletDevicesSchema",
    "نوتيفيرس_بروفيديرس_بوشبوليت_بوشبوليت_ستشيما": "notifiers.providers.pushbullet.PushbulletSchema",
    "نوتيفيرس_بروفيديرس_بوشبوليت_بوشبوليت_ميكسين": "notifiers.providers.pushbullet.PushbulletMixin",
    "نوتيفيرس_بروفيديرس_بوشوفير_بوشوفير": "notifiers.providers.pushover.Pushover",
    "نوتيفيرس_بروفيديرس_بوشوفير_بوشوفير_ريساورك_ستشيما": "notifiers.providers.pushover.PushoverResourceSchema",
    "نوتيفيرس_بروفيديرس_بوشوفير_بوشوفير_ريساورك_ميكسين": "notifiers.providers.pushover.PushoverResourceMixin",
    "نوتيفيرس_بروفيديرس_بوشوفير_بوشوفير_ساوندس": "notifiers.providers.pushover.PushoverSounds",
    "نوتيفيرس_بروفيديرس_بوشوفير_بوشوفير_ستشيما": "notifiers.providers.pushover.PushoverSchema",
    "نوتيفيرس_بروفيديرس_بوشوفير_بوشوفير_ليميتس": "notifiers.providers.pushover.PushoverLimits",
    "نوتيفيرس_بروفيديرس_بوشوفير_بوشوفير_ميكسين": "notifiers.providers.pushover.PushoverMixin",
    "نوتيفيرس_بروفيديرس_تويليو_تويليو": "notifiers.providers.twilio.Twilio",
    "نوتيفيرس_بروفيديرس_تويليو_تويليو_ستشيما": "notifiers.providers.twilio.TwilioSchema",
    "نوتيفيرس_بروفيديرس_تيليجرام_تيليجرام": "notifiers.providers.telegram.Telegram",
    "نوتيفيرس_بروفيديرس_تيليجرام_تيليجرام_ستشيما": "notifiers.providers.telegram.TelegramSchema",
    "نوتيفيرس_بروفيديرس_تيليجرام_تيليجرام_ميكسين": "notifiers.providers.telegram.TelegramMixin",
    "نوتيفيرس_بروفيديرس_تيليجرام_تيليجرام_وبداتيس": "notifiers.providers.telegram.TelegramUpdates",
    "نوتيفيرس_بروفيديرس_تيليجرام_تيليجرام_وبداتيس_ستشيما": "notifiers.providers.telegram.TelegramUpdatesSchema",
    "نوتيفيرس_بروفيديرس_جميل_جميل": "notifiers.providers.gmail.Gmail",
    "نوتيفيرس_بروفيديرس_جميل_جميل_ستشيما": "notifiers.providers.gmail.GmailSchema",
    "نوتيفيرس_بروفيديرس_دينجتالك_دينج_تالك": "notifiers.providers.dingtalk.DingTalk",
    "نوتيفيرس_بروفيديرس_دينجتالك_دينج_تالك_اكتيون_كارد": "notifiers.providers.dingtalk.DingTalkActionCard",
    "نوتيفيرس_بروفيديرس_دينجتالك_دينج_تالك_ستشيما": "notifiers.providers.dingtalk.DingTalkSchema",
    "نوتيفيرس_بروفيديرس_دينجتالك_دينج_تالك_عند": "notifiers.providers.dingtalk.DingTalkAt",
    "نوتيفيرس_بروفيديرس_دينجتالك_دينج_تالك_لينك": "notifiers.providers.dingtalk.DingTalkLink",
    "نوتيفيرس_بروفيديرس_دينجتالك_دينج_تالك_ماركدون": "notifiers.providers.dingtalk.DingTalkMarkdown",
    "نوتيفيرس_بروفيديرس_دينجتالك_دينج_تالك_ميساج": "notifiers.providers.dingtalk.DingTalkMessage",
    "نوتيفيرس_بروفيديرس_دينجتالك_دينج_تالك_نص": "notifiers.providers.dingtalk.DingTalkText",
    "نوتيفيرس_بروفيديرس_زوليب_زوليب": "notifiers.providers.zulip.Zulip",
    "نوتيفيرس_بروفيديرس_زوليب_زوليب_ستشيما": "notifiers.providers.zulip.ZulipSchema",
    "نوتيفيرس_بروفيديرس_ستاتوسباج_ستاتوسباج": "notifiers.providers.statuspage.Statuspage",
    "نوتيفيرس_بروفيديرس_ستاتوسباج_ستاتوسباج_ستشيما": "notifiers.providers.statuspage.StatuspageSchema",
    "نوتيفيرس_بروفيديرس_ستاتوسباج_ستاتوسباج_كومبونينتس": "notifiers.providers.statuspage.StatuspageComponents",
    "نوتيفيرس_بروفيديرس_ستاتوسباج_ستاتوسباج_كومبونينتس_ستشيما": "notifiers.providers.statuspage.StatuspageComponentsSchema",
    "نوتيفيرس_بروفيديرس_ستاتوسباج_ستاتوسباج_ميكسين": "notifiers.providers.statuspage.StatuspageMixin",
    "نوتيفيرس_بروفيديرس_سلاك_سلاك": "notifiers.providers.slack.Slack",
    "نوتيفيرس_بروفيديرس_سلاك_سلاك_اتاتشمينت": "notifiers.providers.slack.SlackAttachment",
    "نوتيفيرس_بروفيديرس_سلاك_سلاك_اتاتشمينت_فيلد": "notifiers.providers.slack.SlackAttachmentField",
    "نوتيفيرس_بروفيديرس_سلاك_سلاك_ستشيما": "notifiers.providers.slack.SlackSchema",
    "نوتيفيرس_بروفيديرس_سيمبليبوش_سيمبل_بوش": "notifiers.providers.simplepush.SimplePush",
    "نوتيفيرس_بروفيديرس_سيمبليبوش_سيمبل_بوش_ستشيما": "notifiers.providers.simplepush.SimplePushSchema",
    "نوتيفيرس_بروفيديرس_فيكتوروبس_فيكتور_وبس": "notifiers.providers.victorops.VictorOps",
    "نوتيفيرس_بروفيديرس_فيكتوروبس_فيكتور_وبس_ستشيما": "notifiers.providers.victorops.VictorOpsSchema",
    "نوتيفيرس_بروفيديرس_ميلجون_ميل_جون": "notifiers.providers.mailgun.MailGun",
    "نوتيفيرس_بروفيديرس_ميلجون_ميل_جون_ستشيما": "notifiers.providers.mailgun.MailGunSchema",
    "نوتيفيرس_بروفيديرس_نوتيفي_نوتيفي": "notifiers.providers.notify.Notify",
    "نوتيفيرس_بروفيديرس_نوتيفي_نوتيفي_ستشيما": "notifiers.providers.notify.NotifySchema",
    "نوتيفيرس_بروفيديرس_نوتيفي_نوتيفي_ميكسين": "notifiers.providers.notify.NotifyMixin",
    "نوتيفيرس_بروفيديرس_يكلاود_ي_كلاود": "notifiers.providers.icloud.iCloud",
    "نوتيفيرس_بروفيديرس_يكلاود_ي_كلاود_ستشيما": "notifiers.providers.icloud.iCloudSchema",
    "نوتيفيرس_بروفيديرس_يميل_SMTP": "notifiers.providers.email.SMTP",
    "نوتيفيرس_بروفيديرس_يميل_SMTP_ستشيما": "notifiers.providers.email.SMTPSchema",
    "نوتيفيرس_تسجيل_نوتيفيكاتيون_هاندلير": "notifiers.logging.NotificationHandler",
    "نوتيفيرس_تسجيل_نوتيفيكاتيون_هاندلير_هاندل_خطأ": "notifiers.logging.NotificationHandler.handleError",
    "نوتيفيرس_تسجيل_نوتيفيكاتيون_هاندلير_يميت": "notifiers.logging.NotificationHandler.emit",
    "نوتيفيرس_تسجيل_نوتيفيكاتيون_هاندلير_ينيت_بروفيديرس": "notifiers.logging.NotificationHandler.init_providers",
    "نوتيفيرس_كور_بروفيدير": "notifiers.core.Provider",
    "نوتيفيرس_كور_بروفيدير_ريساورك": "notifiers.core.ProviderResource",
    "نوتيفيرس_كور_بروفيدير_نوتيفي": "notifiers.core.Provider.notify",
    "نوتيفيرس_كور_جلب_بروفيديرس_فروم_ينتري_بوينتس": "notifiers.core.get_providers_from_entry_points",
    "نوتيفيرس_كور_جلب_كل_بروفيديرس": "notifiers.core.get_all_providers",
    "نوتيفيرس_كور_جلب_نوتيفير": "notifiers.core.get_notifier",
    "نوتيفيرس_كور_حمّل_بروفيدير_فروم_بوينتس": "notifiers.core.load_provider_from_points",
    "نوتيفيرس_كور_ريسبونس": "notifiers.core.Response",
    "نوتيفيرس_كور_ريسبونس_ريس_عند_يرورس": "notifiers.core.Response.raise_on_errors",
    "نوتيفيرس_كور_ستشيما_ريساورك": "notifiers.core.SchemaResource",
    "نوتيفيرس_كور_ستشيما_ريساورك_إنشاء_ريسبونس": "notifiers.core.SchemaResource.create_response",
    "نوتيفيرس_كور_كل_بروفيديرس": "notifiers.core.all_providers",
    "نوتيفيرس_كور_نوتيفي": "notifiers.core.notify",
    "نوتيفيرس_موديلس_أساس_ارجومينت_اسم": "notifiers.models.base.argument_name",
    "نوتيفيرس_موديلس_أساس_ريكويريد_فيلدس": "notifiers.models.base.required_fields",
    "نوتيفيرس_موديلس_أساس_ستشيما_موديل": "notifiers.models.base.SchemaModel",
    "نوتيفيرس_موديلس_أساس_ستشيما_موديل_ريكوير_ديبيندينسيس": "notifiers.models.base.SchemaModel.require_dependencies",
    "نوتيفيرس_موديلس_أساس_ستشيما_موديل_هل_ضبط": "notifiers.models.base.SchemaModel.is_set",
    "نوتيفيرس_موديلس_أساس_فاليداتيون_يرورس": "notifiers.models.base.validation_errors",
    "نوتيفيرس_موديلس_أساس_فورمات_فاليداتيون_خطأ": "notifiers.models.base.format_validation_error",
    "نوتيفيرس_موديلس_أساس_فيلد_مفتاح": "notifiers.models.base.field_key",
    "نوتيفيرس_موديلس_أساس_فيلد_ناميس": "notifiers.models.base.field_names",
    "نوتيفيرس_موديلس_أساس_موديل_ديفاولتس": "notifiers.models.base.model_defaults",
    "نوتيفيرس_موديلس_أنواع_واحد_ور_مور": "notifiers.models.types.OneOrMore",
    "نوتيفيرس_موديلس_أنواع_واحد_ور_مور_2": "notifiers.models.types.one_or_more",
    "نوتيفيرس_وتيلس_ريكويستس_بوست": "notifiers.utils.requests.post",
    "نوتيفيرس_وتيلس_ريكويستس_جلب": "notifiers.utils.requests.get",
    "نوتيفيرس_وتيلس_ريكويستس_ريكويستس_هيلبير": "notifiers.utils.requests.RequestsHelper",
    "نوتيفيرس_وتيلس_ريكويستس_ريكويستس_هيلبير_ريكويست": "notifiers.utils.requests.RequestsHelper.request",
    "نوتيفيرس_وتيلس_ريكويستس_ملف_قائمة_فور_ريكويست": "notifiers.utils.requests.file_list_for_request",
    "نوتيفيرس_وتيلس_هيلبيرس_سناك_إلى_كاميل_كاس": "notifiers.utils.helpers.snake_to_camel_case",
    "نوتيفيرس_وتيلس_هيلبيرس_فاليد_ملف": "notifiers.utils.helpers.valid_file",
    "نوتيفيرس_وتيلس_هيلبيرس_قائمة_إلى_كوماس": "notifiers.utils.helpers.list_to_commas",
    "نوتيفيرس_وتيلس_هيلبيرس_قاموس_فروم_ينفيرونس": "notifiers.utils.helpers.dict_from_environs",
    "نوتيفيرس_وتيلس_هيلبيرس_ميرج_ديكتس": "notifiers.utils.helpers.merge_dicts",
    "نوتيفيرس_وتيلس_هيلبيرس_نص_إلى_منطقي": "notifiers.utils.helpers.text_to_bool",
    "نوتيفيرس_يكسيبتيونس_باد_ارجومينتس": "notifiers.exceptions.BadArguments",
    "نوتيفيرس_يكسيبتيونس_ريساورك_خطأ": "notifiers.exceptions.ResourceError",
    "نوتيفيرس_يكسيبتيونس_ستشيما_خطأ": "notifiers.exceptions.SchemaError",
    "نوتيفيرس_يكسيبتيونس_نو_سوتش_نوتيفير_خطأ": "notifiers.exceptions.NoSuchNotifierError",
    "نوتيفيرس_يكسيبتيونس_نوتيفير_استثناء": "notifiers.exceptions.NotifierException",
    "نوتيفيرس_يكسيبتيونس_نوتيفيكاتيون_خطأ": "notifiers.exceptions.NotificationError",
}

NOTIFIERS_CONSTS = {
    "نوتيفيرس_بروفيديرس_يميل_افتراضي_SMTP_HOST": "notifiers.providers.email.DEFAULT_SMTP_HOST",
    "نوتيفيرس_بروفيديرس_يميل_افتراضي_سوبجيكت": "notifiers.providers.email.DEFAULT_SUBJECT",
    "نوتيفيرس_كور_افتراضي_ينفيرون_بريفيكس": "notifiers.core.DEFAULT_ENVIRON_PREFIX",
    "نوتيفيرس_كور_سوكسيس_ستاتوس": "notifiers.core.SUCCESS_STATUS",
    "نوتيفيرس_كور_فيلور_ستاتوس": "notifiers.core.FAILURE_STATUS",
}

IMPORT_MODULES = ['notifiers', 'notifiers.core', 'notifiers.exceptions', 'notifiers.logging', 'notifiers.models.base', 'notifiers.models.types', 'notifiers.providers.dingtalk', 'notifiers.providers.email', 'notifiers.providers.gmail', 'notifiers.providers.icloud', 'notifiers.providers.join', 'notifiers.providers.mailgun', 'notifiers.providers.notify', 'notifiers.providers.pagerduty', 'notifiers.providers.pushbullet', 'notifiers.providers.pushover', 'notifiers.providers.simplepush', 'notifiers.providers.slack', 'notifiers.providers.statuspage', 'notifiers.providers.telegram', 'notifiers.providers.twilio', 'notifiers.providers.victorops', 'notifiers.providers.zulip', 'notifiers.utils.helpers', 'notifiers.utils.requests']
IMPORT_CHECK = r"(?<![\w.])(?:notifiers)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOTIFIERS_HELP = [
    "# notifiers - مكتبة notifiers للغة APL",
]

_NOTIFIERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _notifiers_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOTIFIERS_CONSTS:
        return NOTIFIERS_CONSTS[word]
    if word in NOTIFIERS_FUNCS:
        return NOTIFIERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOTIFIERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOTIFIERS_TOKEN.sub(_notifiers_replace, text)
