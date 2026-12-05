# مكتبة json_tricks للغة APL

مكتبة json_tricks للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `json_tricks`.

## التثبيت

```
عمار مكتبة تحميل json_tricks
```

أو من داخل مشروعك:

```apl
استورد json_tricks
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `json_tricks`، فلازم تكون متسطبة:

```
pip install json-tricks
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 64، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسون_تريكس_ديكوديرس_باثليب_هوك` | `json_tricks.decoders.pathlib_hook` | دالة |
| `جسون_تريكس_ديكوديرس_بانداس_هوك` | `json_tricks.decoders.pandas_hook` | دالة |
| `جسون_تريكس_ديكوديرس_تريكس_زوج_هوك` | `json_tricks.decoders.TricksPairHook` | دالة |
| `جسون_تريكس_ديكوديرس_جسون_بايتات_هوك` | `json_tricks.decoders.json_bytes_hook` | دالة |
| `جسون_تريكس_ديكوديرس_جسون_تاريخ_وقت_هوك` | `json_tricks.decoders.json_date_time_hook` | دالة |
| `جسون_تريكس_ديكوديرس_جسون_ضبط_هوك` | `json_tricks.decoders.json_set_hook` | دالة |
| `جسون_تريكس_ديكوديرس_جسون_كومبليكس_هوك` | `json_tricks.decoders.json_complex_hook` | دالة |
| `جسون_تريكس_ديكوديرس_جسون_نومبي_وبج_هوك` | `json_tricks.decoders.json_numpy_obj_hook` | دالة |
| `جسون_تريكس_ديكوديرس_جسون_نونومبي_وبج_هوك` | `json_tricks.decoders.json_nonumpy_obj_hook` | دالة |
| `جسون_تريكس_ديكوديرس_دوبليكات_جسون_مفتاح_استثناء` | `json_tricks.decoders.DuplicateJsonKeyException` | دالة |
| `جسون_تريكس_ديكوديرس_شريحة_هوك` | `json_tricks.decoders.slice_hook` | دالة |
| `جسون_تريكس_ديكوديرس_كلاس_ينستانك_هوك` | `json_tricks.decoders.ClassInstanceHook` | دالة |
| `جسون_تريكس_ديكوديرس_نوباثليب_هوك` | `json_tricks.decoders.nopathlib_hook` | دالة |
| `جسون_تريكس_ديكوديرس_نوبانداس_هوك` | `json_tricks.decoders.nopandas_hook` | دالة |
| `جسون_تريكس_ديكوديرس_نوميريك_أنواع_هوك` | `json_tricks.decoders.numeric_types_hook` | دالة |
| `جسون_تريكس_ديكوديرس_نوينوم_هوك` | `json_tricks.decoders.noenum_hook` | دالة |
| `جسون_تريكس_ديكوديرس_ينوم_ينستانك_هوك` | `json_tricks.decoders.EnumInstanceHook` | دالة |
| `جسون_تريكس_كومينت_ستريب_كومينت_سطر_ويث_سيمبول` | `json_tricks.comment.strip_comment_line_with_symbol` | دالة |
| `جسون_تريكس_كومينت_ستريب_كومينتس` | `json_tricks.comment.strip_comments` | دالة |
| `جسون_تريكس_نونب_حمّل` | `json_tricks.nonp.load` | دالة |
| `جسون_تريكس_نونب_دومبس` | `json_tricks.nonp.dumps` | دالة |
| `جسون_تريكس_نونب_فرّغ` | `json_tricks.nonp.dump` | دالة |
| `جسون_تريكس_نونب_لودس` | `json_tricks.nonp.loads` | دالة |
| `جسون_تريكس_وتيلس_جزيب_ديكومبريس` | `json_tricks.utils.gzip_decompress` | دالة |
| `جسون_تريكس_وتيلس_جزيب_كومبريس` | `json_tricks.utils.gzip_compress` | دالة |
| `جسون_تريكس_وتيلس_جسون_تريكس_ديبريكاتيون` | `json_tricks.utils.JsonTricksDeprecation` | دالة |
| `جسون_تريكس_وتيلس_جلب_ارج_ناميس` | `json_tricks.utils.get_arg_names` | دالة |
| `جسون_تريكس_وتيلس_جلب_سكالار_ريبر` | `json_tricks.utils.get_scalar_repr` | دالة |
| `جسون_تريكس_وتيلس_جلب_مودول_اسم_فروم_وبجيكت` | `json_tricks.utils.get_module_name_from_object` | دالة |
| `جسون_تريكس_وتيلس_فيلتيريد_غلاف` | `json_tricks.utils.filtered_wrapper` | دالة |
| `جسون_تريكس_وتيلس_قاموس_افتراضي` | `json_tricks.utils.dict_default` | دالة |
| `جسون_تريكس_وتيلس_كلاس_ينستانك_هوك_أساس` | `json_tricks.utils.ClassInstanceHookBase` | دالة |
| `جسون_تريكس_وتيلس_كلاس_ينستانك_هوك_أساس_جلب_كلس_فروم_ينستانك_نوع` | `json_tricks.utils.ClassInstanceHookBase.get_cls_from_instance_type` | دالة |
| `جسون_تريكس_وتيلس_نو_باثليب_استثناء` | `json_tricks.utils.NoPathlibException` | دالة |
| `جسون_تريكس_وتيلس_نو_بانداس_استثناء` | `json_tricks.utils.NoPandasException` | دالة |
| `جسون_تريكس_وتيلس_نو_نومبي_استثناء` | `json_tricks.utils.NoNumpyException` | دالة |
| `جسون_تريكس_وتيلس_نو_ينوم_استثناء` | `json_tricks.utils.NoEnumException` | دالة |
| `جسون_تريكس_وتيلس_نيستيد_فهرس` | `json_tricks.utils.nested_index` | دالة |
| `جسون_تريكس_وتيلس_هاشوديكت` | `json_tricks.utils.hashodict` | دالة |
| `جسون_تريكس_وتيلس_ينكود_سكالارس_ينبلاك` | `json_tricks.utils.encode_scalars_inplace` | دالة |
| `جسون_تريكس_وتيلس_ينكود_ينتينومس_ينبلاك` | `json_tricks.utils.encode_intenums_inplace` | دالة |
| `جسون_تريكس_ينكوديرس_باثليب_ينكود` | `json_tricks.encoders.pathlib_encode` | دالة |
| `جسون_تريكس_ينكوديرس_بانداس_ينكود` | `json_tricks.encoders.pandas_encode` | دالة |
| `جسون_تريكس_ينكوديرس_بايتات_ينكود` | `json_tricks.encoders.bytes_encode` | دالة |
| `جسون_تريكس_ينكوديرس_تريكس_ينكودير` | `json_tricks.encoders.TricksEncoder` | دالة |
| `جسون_تريكس_ينكوديرس_تريكس_ينكودير_افتراضي` | `json_tricks.encoders.TricksEncoder.default` | دالة |
| `جسون_تريكس_ينكوديرس_جسون_تاريخ_وقت_ينكود` | `json_tricks.encoders.json_date_time_encode` | دالة |
| `جسون_تريكس_ينكوديرس_جسون_ضبط_ينكود` | `json_tricks.encoders.json_set_encode` | دالة |
| `جسون_تريكس_ينكوديرس_جسون_كومبليكس_ينكود` | `json_tricks.encoders.json_complex_encode` | دالة |
| `جسون_تريكس_ينكوديرس_شريحة_ينكود` | `json_tricks.encoders.slice_encode` | دالة |
| `جسون_تريكس_ينكوديرس_فالباك_يجنور_ونكنون` | `json_tricks.encoders.fallback_ignore_unknown` | دالة |
| `جسون_تريكس_ينكوديرس_كلاس_ينستانك_ينكود` | `json_tricks.encoders.class_instance_encode` | دالة |
| `جسون_تريكس_ينكوديرس_كلاس_ينستانك_ينكودير` | `json_tricks.encoders.ClassInstanceEncoder` | دالة |
| `جسون_تريكس_ينكوديرس_كلاس_ينستانك_ينكودير_افتراضي` | `json_tricks.encoders.ClassInstanceEncoder.default` | دالة |
| `جسون_تريكس_ينكوديرس_نو_نومبي_ينكودير` | `json_tricks.encoders.NoNumpyEncoder` | دالة |
| `جسون_تريكس_ينكوديرس_نو_نومبي_ينكودير_افتراضي` | `json_tricks.encoders.NoNumpyEncoder.default` | دالة |
| `جسون_تريكس_ينكوديرس_نوبانداس_ينكود` | `json_tricks.encoders.nopandas_encode` | دالة |
| `جسون_تريكس_ينكوديرس_نومبي_ينكود` | `json_tricks.encoders.numpy_encode` | دالة |
| `جسون_تريكس_ينكوديرس_نومبي_ينكودير` | `json_tricks.encoders.NumpyEncoder` | دالة |
| `جسون_تريكس_ينكوديرس_نومبي_ينكودير_افتراضي` | `json_tricks.encoders.NumpyEncoder.default` | دالة |
| `جسون_تريكس_ينكوديرس_نوميريك_أنواع_ينكود` | `json_tricks.encoders.numeric_types_encode` | دالة |
| `جسون_تريكس_ينكوديرس_نونومبي_ينكود` | `json_tricks.encoders.nonumpy_encode` | دالة |
| `جسون_تريكس_ينكوديرس_نوينوم_ينستانك_ينكود` | `json_tricks.encoders.noenum_instance_encode` | دالة |
| `جسون_تريكس_ينكوديرس_ينوم_ينستانك_ينكود` | `json_tricks.encoders.enum_instance_encode` | دالة |
| `جسون_تريكس_NUMPY_MODE` | `json_tricks.NUMPY_MODE` | ثابت |
| `جسون_تريكس_فيرسيون` | `json_tricks.VERSION` | ثابت |
| `جسون_تريكس_نونب_ينكودينج` | `json_tricks.nonp.ENCODING` | ثابت |
| `جسون_تريكس_ينكوديرس_نومبي_ينكودير_SHOW_سكالار_وارنينج` | `json_tricks.encoders.NumpyEncoder.SHOW_SCALAR_WARNING` | ثابت |
