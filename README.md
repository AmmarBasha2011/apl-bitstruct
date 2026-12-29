Last updated: 2026-12-04

# مكتبة bitstruct للغة APL

مكتبة bitstruct للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bitstruct`.

## التثبيت

```
عمار مكتبة تحميل bitstruct
```

أو من داخل مشروعك:

```apl
استورد bitstruct
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bitstruct`، فلازم تكون متسطبة:

```
pip install bitstruct
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 45، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتستروكت_باك` | `bitstruct.pack` | دالة |
| `بيتستروكت_باك_قاموس` | `bitstruct.pack_dict` | دالة |
| `بيتستروكت_باك_ينتو` | `bitstruct.pack_into` | دالة |
| `بيتستروكت_باك_ينتو_قاموس` | `bitstruct.pack_into_dict` | دالة |
| `بيتستروكت_بيتيسواب` | `bitstruct.byteswap` | دالة |
| `بيتستروكت_خطأ` | `bitstruct.Error` | دالة |
| `بيتستروكت_ك_باك` | `bitstruct.c.pack` | دالة |
| `بيتستروكت_ك_باك_قاموس` | `bitstruct.c.pack_dict` | دالة |
| `بيتستروكت_ك_باك_ينتو` | `bitstruct.c.pack_into` | دالة |
| `بيتستروكت_ك_باك_ينتو_قاموس` | `bitstruct.c.pack_into_dict` | دالة |
| `بيتستروكت_ك_بيتيسواب` | `bitstruct.c.byteswap` | دالة |
| `بيتستروكت_ك_كالكسيز` | `bitstruct.c.calcsize` | دالة |
| `بيتستروكت_ك_كومبيل` | `bitstruct.c.compile` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات` | `bitstruct.c.CompiledFormat` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات_باك` | `bitstruct.c.CompiledFormat.pack` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات_باك_ينتو` | `bitstruct.c.CompiledFormat.pack_into` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات_قاموس` | `bitstruct.c.CompiledFormatDict` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات_قاموس_باك` | `bitstruct.c.CompiledFormatDict.pack` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات_قاموس_باك_ينتو` | `bitstruct.c.CompiledFormatDict.pack_into` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات_قاموس_كالكسيز` | `bitstruct.c.CompiledFormatDict.calcsize` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات_قاموس_ونباك` | `bitstruct.c.CompiledFormatDict.unpack` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات_قاموس_ونباك_فروم` | `bitstruct.c.CompiledFormatDict.unpack_from` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات_كالكسيز` | `bitstruct.c.CompiledFormat.calcsize` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات_ونباك` | `bitstruct.c.CompiledFormat.unpack` | دالة |
| `بيتستروكت_ك_كومبيليد_فورمات_ونباك_فروم` | `bitstruct.c.CompiledFormat.unpack_from` | دالة |
| `بيتستروكت_ك_ونباك` | `bitstruct.c.unpack` | دالة |
| `بيتستروكت_ك_ونباك_فروم` | `bitstruct.c.unpack_from` | دالة |
| `بيتستروكت_ك_ونباك_فروم_قاموس` | `bitstruct.c.unpack_from_dict` | دالة |
| `بيتستروكت_ك_ونباك_قاموس` | `bitstruct.c.unpack_dict` | دالة |
| `بيتستروكت_كالكسيز` | `bitstruct.calcsize` | دالة |
| `بيتستروكت_كومبيل` | `bitstruct.compile` | دالة |
| `بيتستروكت_كومبيليد_فورمات` | `bitstruct.CompiledFormat` | دالة |
| `بيتستروكت_كومبيليد_فورمات_باك` | `bitstruct.CompiledFormat.pack` | دالة |
| `بيتستروكت_كومبيليد_فورمات_باك_ينتو` | `bitstruct.CompiledFormat.pack_into` | دالة |
| `بيتستروكت_كومبيليد_فورمات_قاموس` | `bitstruct.CompiledFormatDict` | دالة |
| `بيتستروكت_كومبيليد_فورمات_قاموس_باك` | `bitstruct.CompiledFormatDict.pack` | دالة |
| `بيتستروكت_كومبيليد_فورمات_قاموس_باك_ينتو` | `bitstruct.CompiledFormatDict.pack_into` | دالة |
| `بيتستروكت_كومبيليد_فورمات_قاموس_ونباك` | `bitstruct.CompiledFormatDict.unpack` | دالة |
| `بيتستروكت_كومبيليد_فورمات_قاموس_ونباك_فروم` | `bitstruct.CompiledFormatDict.unpack_from` | دالة |
| `بيتستروكت_كومبيليد_فورمات_ونباك` | `bitstruct.CompiledFormat.unpack` | دالة |
| `بيتستروكت_كومبيليد_فورمات_ونباك_فروم` | `bitstruct.CompiledFormat.unpack_from` | دالة |
| `بيتستروكت_ونباك` | `bitstruct.unpack` | دالة |
| `بيتستروكت_ونباك_فروم` | `bitstruct.unpack_from` | دالة |
| `بيتستروكت_ونباك_فروم_قاموس` | `bitstruct.unpack_from_dict` | دالة |
| `بيتستروكت_ونباك_قاموس` | `bitstruct.unpack_dict` | دالة |
