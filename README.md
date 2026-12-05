# مكتبة vonage_sms للغة APL

مكتبة vonage_sms للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vonage_sms`.

## التثبيت

```
عمار مكتبة تحميل vonage_sms
```

أو من داخل مشروعك:

```apl
استورد vonage_sms
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vonage_sms`، فلازم تكون متسطبة:

```
pip install vonage-sms
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 10، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فوناج_سمس_ريسبونسيس_سمس_ريسبونس` | `vonage_sms.responses.SmsResponse` | دالة |
| `فوناج_سمس_ريسبونسيس_ميساج_ريسبونس` | `vonage_sms.responses.MessageResponse` | دالة |
| `فوناج_سمس_ريكويستس_سمس_ميساج` | `vonage_sms.requests.SmsMessage` | دالة |
| `فوناج_سمس_ريكويستس_سمس_ميساج_فاليدات_بودي` | `vonage_sms.requests.SmsMessage.validate_body` | دالة |
| `فوناج_سمس_ريكويستس_سمس_ميساج_فاليدات_نوع` | `vonage_sms.requests.SmsMessage.validate_type` | دالة |
| `فوناج_سمس_سمس_سمس` | `vonage_sms.sms.Sms` | دالة |
| `فوناج_سمس_سمس_سمس_سوبميت_سمس_كونفيرسيون` | `vonage_sms.sms.Sms.submit_sms_conversion` | دالة |
| `فوناج_سمس_سمس_سمس_سيند` | `vonage_sms.sms.Sms.send` | دالة |
| `فوناج_سمس_يرورس_بارتيال_فيلور_خطأ` | `vonage_sms.errors.PartialFailureError` | دالة |
| `فوناج_سمس_يرورس_سمس_خطأ` | `vonage_sms.errors.SmsError` | دالة |
