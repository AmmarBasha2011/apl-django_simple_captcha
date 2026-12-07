"""مولّد تلقائياً — مكتبة django_simple_captcha لـ APL.

مكتبة captcha للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية captcha، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_SIMPLE_CAPTCHA_FUNCS = {
    "كابتشا_اوديو_إنشاء_سيلينك": "captcha.audio.create_silence",
    "كابتشا_اوديو_إنشاء_نويس": "captcha.audio.create_noise",
    "كابتشا_اوديو_اوديو_كابتشا": "captcha.audio.AudioCaptcha",
    "كابتشا_اوديو_اوديو_كابتشا_إنشاء_باكجراوند_نويس": "captcha.audio.AudioCaptcha.create_background_noise",
    "كابتشا_اوديو_اوديو_كابتشا_إنشاء_واف_بودي": "captcha.audio.AudioCaptcha.create_wave_body",
    "كابتشا_اوديو_اوديو_كابتشا_اكتب": "captcha.audio.AudioCaptcha.write",
    "كابتشا_اوديو_اوديو_كابتشا_جينيرات": "captcha.audio.AudioCaptcha.generate",
    "كابتشا_اوديو_اوديو_كابتشا_حمّل": "captcha.audio.AudioCaptcha.load",
    "كابتشا_اوديو_اوديو_كابتشا_عشوائي": "captcha.audio.AudioCaptcha.random",
    "كابتشا_اوديو_باتش_واف_هيدير": "captcha.audio.patch_wave_header",
    "كابتشا_اوديو_تشانج_ساوند": "captcha.audio.change_sound",
    "كابتشا_اوديو_تشانج_سبيد": "captcha.audio.change_speed",
    "كابتشا_اوديو_ميكس_واف": "captcha.audio.mix_wave",
    "كابتشا_جلب_فيرسيون": "captcha.get_version",
    "كابتشا_ماناجيمينت_كوماندس_كابتشا_كلين_كوماند": "captcha.management.commands.captcha_clean.Command",
    "كابتشا_ماناجيمينت_كوماندس_كابتشا_كلين_كوماند_هاندل": "captcha.management.commands.captcha_clean.Command.handle",
    "كابتشا_ميجراتيونس_0001_ينيتيال_ميجراتيون": "captcha.migrations.0001_initial.Migration",
    "كابتشا_ميجراتيونس_0002_التير_كابتشاستور_يد_ميجراتيون": "captcha.migrations.0002_alter_captchastore_id.Migration",
    "كابتشا_يماج_عشوائي_كولور": "captcha.image.random_color",
    "كابتشا_يماج_يماج_كابتشا": "captcha.image.ImageCaptcha",
    "كابتشا_يماج_يماج_كابتشا_إنشاء_كابتشا_يماج": "captcha.image.ImageCaptcha.create_captcha_image",
    "كابتشا_يماج_يماج_كابتشا_إنشاء_نويس_دوتس": "captcha.image.ImageCaptcha.create_noise_dots",
    "كابتشا_يماج_يماج_كابتشا_إنشاء_نويس_كورف": "captcha.image.ImageCaptcha.create_noise_curve",
    "كابتشا_يماج_يماج_كابتشا_اكتب": "captcha.image.ImageCaptcha.write",
    "كابتشا_يماج_يماج_كابتشا_جينيرات": "captcha.image.ImageCaptcha.generate",
    "كابتشا_يماج_يماج_كابتشا_جينيرات_يماج": "captcha.image.ImageCaptcha.generate_image",
}

DJANGO_SIMPLE_CAPTCHA_CONSTS = {
    "كابتشا_اوديو_DATA_DIR": "captcha.audio.DATA_DIR",
    "كابتشا_اوديو_WAVE_عينة_RATE": "captcha.audio.WAVE_SAMPLE_RATE",
    "كابتشا_اوديو_WAVE_هيدير_طول": "captcha.audio.WAVE_HEADER_LENGTH",
    "كابتشا_يماج_DATA_DIR": "captcha.image.DATA_DIR",
}

IMPORT_MODULES = ['captcha', 'captcha.audio', 'captcha.image', 'captcha.management.commands.captcha_clean', 'captcha.migrations.0001_initial', 'captcha.migrations.0002_alter_captchastore_id']
IMPORT_CHECK = r"(?<![\w.])(?:captcha)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_SIMPLE_CAPTCHA_HELP = [
    "# django_simple_captcha - مكتبة captcha للغة APL",
]

_DJANGO_SIMPLE_CAPTCHA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_simple_captcha_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_SIMPLE_CAPTCHA_CONSTS:
        return DJANGO_SIMPLE_CAPTCHA_CONSTS[word]
    if word in DJANGO_SIMPLE_CAPTCHA_FUNCS:
        return DJANGO_SIMPLE_CAPTCHA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_SIMPLE_CAPTCHA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_SIMPLE_CAPTCHA_TOKEN.sub(_django_simple_captcha_replace, text)
