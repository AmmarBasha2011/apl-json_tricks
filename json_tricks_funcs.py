"""مولّد تلقائياً — مكتبة json_tricks لـ APL.

مكتبة json_tricks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_tricks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_TRICKS_FUNCS = {
    "جسون_تريكس_ديكوديرس_باثليب_هوك": "json_tricks.decoders.pathlib_hook",
    "جسون_تريكس_ديكوديرس_بانداس_هوك": "json_tricks.decoders.pandas_hook",
    "جسون_تريكس_ديكوديرس_تريكس_زوج_هوك": "json_tricks.decoders.TricksPairHook",
    "جسون_تريكس_ديكوديرس_جسون_بايتات_هوك": "json_tricks.decoders.json_bytes_hook",
    "جسون_تريكس_ديكوديرس_جسون_تاريخ_وقت_هوك": "json_tricks.decoders.json_date_time_hook",
    "جسون_تريكس_ديكوديرس_جسون_ضبط_هوك": "json_tricks.decoders.json_set_hook",
    "جسون_تريكس_ديكوديرس_جسون_كومبليكس_هوك": "json_tricks.decoders.json_complex_hook",
    "جسون_تريكس_ديكوديرس_جسون_نومبي_وبج_هوك": "json_tricks.decoders.json_numpy_obj_hook",
    "جسون_تريكس_ديكوديرس_جسون_نونومبي_وبج_هوك": "json_tricks.decoders.json_nonumpy_obj_hook",
    "جسون_تريكس_ديكوديرس_دوبليكات_جسون_مفتاح_استثناء": "json_tricks.decoders.DuplicateJsonKeyException",
    "جسون_تريكس_ديكوديرس_شريحة_هوك": "json_tricks.decoders.slice_hook",
    "جسون_تريكس_ديكوديرس_كلاس_ينستانك_هوك": "json_tricks.decoders.ClassInstanceHook",
    "جسون_تريكس_ديكوديرس_نوباثليب_هوك": "json_tricks.decoders.nopathlib_hook",
    "جسون_تريكس_ديكوديرس_نوبانداس_هوك": "json_tricks.decoders.nopandas_hook",
    "جسون_تريكس_ديكوديرس_نوميريك_أنواع_هوك": "json_tricks.decoders.numeric_types_hook",
    "جسون_تريكس_ديكوديرس_نوينوم_هوك": "json_tricks.decoders.noenum_hook",
    "جسون_تريكس_ديكوديرس_ينوم_ينستانك_هوك": "json_tricks.decoders.EnumInstanceHook",
    "جسون_تريكس_كومينت_ستريب_كومينت_سطر_ويث_سيمبول": "json_tricks.comment.strip_comment_line_with_symbol",
    "جسون_تريكس_كومينت_ستريب_كومينتس": "json_tricks.comment.strip_comments",
    "جسون_تريكس_نونب_حمّل": "json_tricks.nonp.load",
    "جسون_تريكس_نونب_دومبس": "json_tricks.nonp.dumps",
    "جسون_تريكس_نونب_فرّغ": "json_tricks.nonp.dump",
    "جسون_تريكس_نونب_لودس": "json_tricks.nonp.loads",
    "جسون_تريكس_وتيلس_جزيب_ديكومبريس": "json_tricks.utils.gzip_decompress",
    "جسون_تريكس_وتيلس_جزيب_كومبريس": "json_tricks.utils.gzip_compress",
    "جسون_تريكس_وتيلس_جسون_تريكس_ديبريكاتيون": "json_tricks.utils.JsonTricksDeprecation",
    "جسون_تريكس_وتيلس_جلب_ارج_ناميس": "json_tricks.utils.get_arg_names",
    "جسون_تريكس_وتيلس_جلب_سكالار_ريبر": "json_tricks.utils.get_scalar_repr",
    "جسون_تريكس_وتيلس_جلب_مودول_اسم_فروم_وبجيكت": "json_tricks.utils.get_module_name_from_object",
    "جسون_تريكس_وتيلس_فيلتيريد_غلاف": "json_tricks.utils.filtered_wrapper",
    "جسون_تريكس_وتيلس_قاموس_افتراضي": "json_tricks.utils.dict_default",
    "جسون_تريكس_وتيلس_كلاس_ينستانك_هوك_أساس": "json_tricks.utils.ClassInstanceHookBase",
    "جسون_تريكس_وتيلس_كلاس_ينستانك_هوك_أساس_جلب_كلس_فروم_ينستانك_نوع": "json_tricks.utils.ClassInstanceHookBase.get_cls_from_instance_type",
    "جسون_تريكس_وتيلس_نو_باثليب_استثناء": "json_tricks.utils.NoPathlibException",
    "جسون_تريكس_وتيلس_نو_بانداس_استثناء": "json_tricks.utils.NoPandasException",
    "جسون_تريكس_وتيلس_نو_نومبي_استثناء": "json_tricks.utils.NoNumpyException",
    "جسون_تريكس_وتيلس_نو_ينوم_استثناء": "json_tricks.utils.NoEnumException",
    "جسون_تريكس_وتيلس_نيستيد_فهرس": "json_tricks.utils.nested_index",
    "جسون_تريكس_وتيلس_هاشوديكت": "json_tricks.utils.hashodict",
    "جسون_تريكس_وتيلس_ينكود_سكالارس_ينبلاك": "json_tricks.utils.encode_scalars_inplace",
    "جسون_تريكس_وتيلس_ينكود_ينتينومس_ينبلاك": "json_tricks.utils.encode_intenums_inplace",
    "جسون_تريكس_ينكوديرس_باثليب_ينكود": "json_tricks.encoders.pathlib_encode",
    "جسون_تريكس_ينكوديرس_بانداس_ينكود": "json_tricks.encoders.pandas_encode",
    "جسون_تريكس_ينكوديرس_بايتات_ينكود": "json_tricks.encoders.bytes_encode",
    "جسون_تريكس_ينكوديرس_تريكس_ينكودير": "json_tricks.encoders.TricksEncoder",
    "جسون_تريكس_ينكوديرس_تريكس_ينكودير_افتراضي": "json_tricks.encoders.TricksEncoder.default",
    "جسون_تريكس_ينكوديرس_جسون_تاريخ_وقت_ينكود": "json_tricks.encoders.json_date_time_encode",
    "جسون_تريكس_ينكوديرس_جسون_ضبط_ينكود": "json_tricks.encoders.json_set_encode",
    "جسون_تريكس_ينكوديرس_جسون_كومبليكس_ينكود": "json_tricks.encoders.json_complex_encode",
    "جسون_تريكس_ينكوديرس_شريحة_ينكود": "json_tricks.encoders.slice_encode",
    "جسون_تريكس_ينكوديرس_فالباك_يجنور_ونكنون": "json_tricks.encoders.fallback_ignore_unknown",
    "جسون_تريكس_ينكوديرس_كلاس_ينستانك_ينكود": "json_tricks.encoders.class_instance_encode",
    "جسون_تريكس_ينكوديرس_كلاس_ينستانك_ينكودير": "json_tricks.encoders.ClassInstanceEncoder",
    "جسون_تريكس_ينكوديرس_كلاس_ينستانك_ينكودير_افتراضي": "json_tricks.encoders.ClassInstanceEncoder.default",
    "جسون_تريكس_ينكوديرس_نو_نومبي_ينكودير": "json_tricks.encoders.NoNumpyEncoder",
    "جسون_تريكس_ينكوديرس_نو_نومبي_ينكودير_افتراضي": "json_tricks.encoders.NoNumpyEncoder.default",
    "جسون_تريكس_ينكوديرس_نوبانداس_ينكود": "json_tricks.encoders.nopandas_encode",
    "جسون_تريكس_ينكوديرس_نومبي_ينكود": "json_tricks.encoders.numpy_encode",
    "جسون_تريكس_ينكوديرس_نومبي_ينكودير": "json_tricks.encoders.NumpyEncoder",
    "جسون_تريكس_ينكوديرس_نومبي_ينكودير_افتراضي": "json_tricks.encoders.NumpyEncoder.default",
    "جسون_تريكس_ينكوديرس_نوميريك_أنواع_ينكود": "json_tricks.encoders.numeric_types_encode",
    "جسون_تريكس_ينكوديرس_نونومبي_ينكود": "json_tricks.encoders.nonumpy_encode",
    "جسون_تريكس_ينكوديرس_نوينوم_ينستانك_ينكود": "json_tricks.encoders.noenum_instance_encode",
    "جسون_تريكس_ينكوديرس_ينوم_ينستانك_ينكود": "json_tricks.encoders.enum_instance_encode",
}

JSON_TRICKS_CONSTS = {
    "جسون_تريكس_NUMPY_MODE": "json_tricks.NUMPY_MODE",
    "جسون_تريكس_فيرسيون": "json_tricks.VERSION",
    "جسون_تريكس_نونب_ينكودينج": "json_tricks.nonp.ENCODING",
    "جسون_تريكس_ينكوديرس_نومبي_ينكودير_SHOW_سكالار_وارنينج": "json_tricks.encoders.NumpyEncoder.SHOW_SCALAR_WARNING",
}

IMPORT_MODULES = ['json_tricks', 'json_tricks.comment', 'json_tricks.decoders', 'json_tricks.encoders', 'json_tricks.nonp', 'json_tricks.utils']
IMPORT_CHECK = r"(?<![\w.])(?:json_tricks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_TRICKS_HELP = [
    "# json_tricks - مكتبة json_tricks للغة APL",
]

_JSON_TRICKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_tricks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_TRICKS_CONSTS:
        return JSON_TRICKS_CONSTS[word]
    if word in JSON_TRICKS_FUNCS:
        return JSON_TRICKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_TRICKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_TRICKS_TOKEN.sub(_json_tricks_replace, text)
