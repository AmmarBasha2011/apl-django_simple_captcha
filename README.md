Last updated: 2026-12-07

# مكتبة django_simple_captcha للغة APL

مكتبة captcha للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `captcha`.

## التثبيت

```
عمار مكتبة تحميل django_simple_captcha
```

أو من داخل مشروعك:

```apl
استورد captcha
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `captcha`، فلازم تكون متسطبة:

```
pip install django-simple-captcha
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 26، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كابتشا_اوديو_إنشاء_سيلينك` | `captcha.audio.create_silence` | دالة |
| `كابتشا_اوديو_إنشاء_نويس` | `captcha.audio.create_noise` | دالة |
| `كابتشا_اوديو_اوديو_كابتشا` | `captcha.audio.AudioCaptcha` | دالة |
| `كابتشا_اوديو_اوديو_كابتشا_إنشاء_باكجراوند_نويس` | `captcha.audio.AudioCaptcha.create_background_noise` | دالة |
| `كابتشا_اوديو_اوديو_كابتشا_إنشاء_واف_بودي` | `captcha.audio.AudioCaptcha.create_wave_body` | دالة |
| `كابتشا_اوديو_اوديو_كابتشا_اكتب` | `captcha.audio.AudioCaptcha.write` | دالة |
| `كابتشا_اوديو_اوديو_كابتشا_جينيرات` | `captcha.audio.AudioCaptcha.generate` | دالة |
| `كابتشا_اوديو_اوديو_كابتشا_حمّل` | `captcha.audio.AudioCaptcha.load` | دالة |
| `كابتشا_اوديو_اوديو_كابتشا_عشوائي` | `captcha.audio.AudioCaptcha.random` | دالة |
| `كابتشا_اوديو_باتش_واف_هيدير` | `captcha.audio.patch_wave_header` | دالة |
| `كابتشا_اوديو_تشانج_ساوند` | `captcha.audio.change_sound` | دالة |
| `كابتشا_اوديو_تشانج_سبيد` | `captcha.audio.change_speed` | دالة |
| `كابتشا_اوديو_ميكس_واف` | `captcha.audio.mix_wave` | دالة |
| `كابتشا_جلب_فيرسيون` | `captcha.get_version` | دالة |
| `كابتشا_ماناجيمينت_كوماندس_كابتشا_كلين_كوماند` | `captcha.management.commands.captcha_clean.Command` | دالة |
| `كابتشا_ماناجيمينت_كوماندس_كابتشا_كلين_كوماند_هاندل` | `captcha.management.commands.captcha_clean.Command.handle` | دالة |
| `كابتشا_ميجراتيونس_0001_ينيتيال_ميجراتيون` | `captcha.migrations.0001_initial.Migration` | دالة |
| `كابتشا_ميجراتيونس_0002_التير_كابتشاستور_يد_ميجراتيون` | `captcha.migrations.0002_alter_captchastore_id.Migration` | دالة |
| `كابتشا_يماج_عشوائي_كولور` | `captcha.image.random_color` | دالة |
| `كابتشا_يماج_يماج_كابتشا` | `captcha.image.ImageCaptcha` | دالة |
| `كابتشا_يماج_يماج_كابتشا_إنشاء_كابتشا_يماج` | `captcha.image.ImageCaptcha.create_captcha_image` | دالة |
| `كابتشا_يماج_يماج_كابتشا_إنشاء_نويس_دوتس` | `captcha.image.ImageCaptcha.create_noise_dots` | دالة |
| `كابتشا_يماج_يماج_كابتشا_إنشاء_نويس_كورف` | `captcha.image.ImageCaptcha.create_noise_curve` | دالة |
| `كابتشا_يماج_يماج_كابتشا_اكتب` | `captcha.image.ImageCaptcha.write` | دالة |
| `كابتشا_يماج_يماج_كابتشا_جينيرات` | `captcha.image.ImageCaptcha.generate` | دالة |
| `كابتشا_يماج_يماج_كابتشا_جينيرات_يماج` | `captcha.image.ImageCaptcha.generate_image` | دالة |
| `كابتشا_اوديو_DATA_DIR` | `captcha.audio.DATA_DIR` | ثابت |
| `كابتشا_اوديو_WAVE_عينة_RATE` | `captcha.audio.WAVE_SAMPLE_RATE` | ثابت |
| `كابتشا_اوديو_WAVE_هيدير_طول` | `captcha.audio.WAVE_HEADER_LENGTH` | ثابت |
| `كابتشا_يماج_DATA_DIR` | `captcha.image.DATA_DIR` | ثابت |
