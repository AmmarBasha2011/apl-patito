"""مولّد تلقائياً — مكتبة patito لـ APL.

مكتبة patito للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية patito، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATITO_FUNCS = {
    "باتيتو_بولارس_بيانات_فرام": "patito.polars.DataFrame",
    "باتيتو_بولارس_بيانات_فرام_أسقط": "patito.polars.DataFrame.drop",
    "باتيتو_بولارس_بيانات_فرام_اس_بولارس": "patito.polars.DataFrame.as_polars",
    "باتيتو_بولارس_بيانات_فرام_اقرأ_كسف": "patito.polars.DataFrame.read_csv",
    "باتيتو_بولارس_بيانات_فرام_تكرار_موديلس": "patito.polars.DataFrame.iter_models",
    "باتيتو_بولارس_بيانات_فرام_جلب": "patito.polars.DataFrame.get",
    "باتيتو_بولارس_بيانات_فرام_ديريف": "patito.polars.DataFrame.derive",
    "باتيتو_بولارس_بيانات_فرام_سيليكت": "patito.polars.DataFrame.select",
    "باتيتو_بولارس_بيانات_فرام_صفّي": "patito.polars.DataFrame.filter",
    "باتيتو_بولارس_بيانات_فرام_ضبط_موديل": "patito.polars.DataFrame.set_model",
    "باتيتو_بولارس_بيانات_فرام_فاليدات": "patito.polars.DataFrame.validate",
    "باتيتو_بولارس_بيانات_فرام_فيل_نول": "patito.polars.DataFrame.fill_null",
    "باتيتو_بولارس_بيانات_فرام_كاست": "patito.polars.DataFrame.cast",
    "باتيتو_بولارس_بيانات_فرام_كسول": "patito.polars.DataFrame.lazy",
    "باتيتو_بولارس_بيانات_فرام_ونالياس": "patito.polars.DataFrame.unalias",
    "باتيتو_بولارس_بيانات_فرام_ويث_كولومنس": "patito.polars.DataFrame.with_columns",
    "باتيتو_بولارس_كسول_فرام": "patito.polars.LazyFrame",
    "باتيتو_بولارس_كسول_فرام_ديريف": "patito.polars.LazyFrame.derive",
    "باتيتو_بولارس_كسول_فرام_ضبط_موديل": "patito.polars.LazyFrame.set_model",
    "باتيتو_بولارس_كسول_فرام_فروم_يكسيستينج": "patito.polars.LazyFrame.from_existing",
    "باتيتو_بولارس_كسول_فرام_كاست": "patito.polars.LazyFrame.cast",
    "باتيتو_بولارس_كسول_فرام_كوليكت": "patito.polars.LazyFrame.collect",
    "باتيتو_بولارس_كسول_فرام_ونالياس": "patito.polars.LazyFrame.unalias",
    "باتيتو_بولارس_موديل_جينيراتور": "patito.polars.ModelGenerator",
    "باتيتو_بولارس_موديل_جينيراتور_إلى_قائمة": "patito.polars.ModelGenerator.to_list",
    "باتيتو_بيدانتيك_فيلد": "patito.pydantic.Field",
    "باتيتو_بيدانتيك_موديل": "patito.pydantic.Model",
    "باتيتو_بيدانتيك_موديل_أسقط": "patito.pydantic.Model.drop",
    "باتيتو_بيدانتيك_موديل_اربط": "patito.pydantic.Model.join",
    "باتيتو_بيدانتيك_موديل_بانداس_يكسامبليس": "patito.pydantic.Model.pandas_examples",
    "باتيتو_بيدانتيك_موديل_بريفيكس": "patito.pydantic.Model.prefix",
    "باتيتو_بيدانتيك_موديل_تكرار_موديلس": "patito.pydantic.Model.iter_models",
    "باتيتو_بيدانتيك_موديل_رينام": "patito.pydantic.Model.rename",
    "باتيتو_بيدانتيك_موديل_سوفيكس": "patito.pydantic.Model.suffix",
    "باتيتو_بيدانتيك_موديل_سيليكت": "patito.pydantic.Model.select",
    "باتيتو_بيدانتيك_موديل_فاليدات": "patito.pydantic.Model.validate",
    "باتيتو_بيدانتيك_موديل_فاليدات_ستشيما": "patito.pydantic.Model.validate_schema",
    "باتيتو_بيدانتيك_موديل_فروم_رو": "patito.pydantic.Model.from_row",
    "باتيتو_بيدانتيك_موديل_ميتاكلاس": "patito.pydantic.ModelMetaclass",
    "باتيتو_بيدانتيك_موديل_ويث_فيلدس": "patito.pydantic.Model.with_fields",
    "باتيتو_بيدانتيك_موديل_يكسامبل": "patito.pydantic.Model.example",
    "باتيتو_بيدانتيك_موديل_يكسامبل_قيمة": "patito.pydantic.Model.example_value",
    "باتيتو_بيدانتيك_موديل_يكسامبليس": "patito.pydantic.Model.examples",
    "باتيتو_فاليداتورس_فاليدات": "patito.validators.validate",
    "باتيتو_يكسيبتيونس_بيانات_فرام_فاليداتيون_خطأ": "patito.exceptions.DataFrameValidationError",
    "باتيتو_يكسيبتيونس_بيانات_فرام_فاليداتيون_خطأ_يرورس": "patito.exceptions.DataFrameValidationError.errors",
    "باتيتو_يكسيبتيونس_جلب_يكسك_نوع": "patito.exceptions.get_exc_type",
    "باتيتو_يكسيبتيونس_خطأ_غلاف": "patito.exceptions.ErrorWrapper",
    "باتيتو_يكسيبتيونس_خطأ_غلاف_لوك_صف": "patito.exceptions.ErrorWrapper.loc_tuple",
    "باتيتو_يكسيبتيونس_خطأ_قاموس": "patito.exceptions.error_dict",
    "باتيتو_يكسيبتيونس_ديسبلي_يرورس": "patito.exceptions.display_errors",
    "باتيتو_يكسيبتيونس_رو_دويس_نوت_يكسيست": "patito.exceptions.RowDoesNotExist",
    "باتيتو_يكسيبتيونس_رو_قيمة_خطأ": "patito.exceptions.RowValueError",
    "باتيتو_يكسيبتيونس_سطّح_يرورس": "patito.exceptions.flatten_errors",
    "باتيتو_يكسيبتيونس_سوبيرفلواوس_كولومنس_خطأ": "patito.exceptions.SuperfluousColumnsError",
    "باتيتو_يكسيبتيونس_كولومن_D_نوع_خطأ": "patito.exceptions.ColumnDTypeError",
    "باتيتو_يكسيبتيونس_مولتيبل_روس_ريتورنيد": "patito.exceptions.MultipleRowsReturned",
    "باتيتو_يكسيبتيونس_ميسينج_قيم_خطأ": "patito.exceptions.MissingValuesError",
    "باتيتو_يكسيبتيونس_ميسينج_كولومنس_خطأ": "patito.exceptions.MissingColumnsError",
    "باتيتو_يكسيبتيونس_ورونج_كولومنس_خطأ": "patito.exceptions.WrongColumnsError",
}

PATITO_CONSTS = {
    "باتيتو_بولارس_TYPE_تشيكينج": "patito.polars.TYPE_CHECKING",
    "باتيتو_بيدانتيك_TYPE_تشيكينج": "patito.pydantic.TYPE_CHECKING",
    "باتيتو_فاليداتورس_TYPE_تشيكينج": "patito.validators.TYPE_CHECKING",
    "باتيتو_يكسيبتيونس_TYPE_تشيكينج": "patito.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['patito', 'patito.exceptions', 'patito.polars', 'patito.pydantic', 'patito.validators']
IMPORT_CHECK = r"(?<![\w.])(?:patito)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATITO_HELP = [
    "# patito - مكتبة patito للغة APL",
]

_PATITO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _patito_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATITO_CONSTS:
        return PATITO_CONSTS[word]
    if word in PATITO_FUNCS:
        return PATITO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATITO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATITO_TOKEN.sub(_patito_replace, text)
