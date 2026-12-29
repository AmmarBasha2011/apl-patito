Last updated: 2026-12-04

# مكتبة patito للغة APL

مكتبة patito للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `patito`.

## التثبيت

```
عمار مكتبة تحميل patito
```

أو من داخل مشروعك:

```apl
استورد patito
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `patito`، فلازم تكون متسطبة:

```
pip install patito
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 60، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باتيتو_بولارس_بيانات_فرام` | `patito.polars.DataFrame` | دالة |
| `باتيتو_بولارس_بيانات_فرام_أسقط` | `patito.polars.DataFrame.drop` | دالة |
| `باتيتو_بولارس_بيانات_فرام_اس_بولارس` | `patito.polars.DataFrame.as_polars` | دالة |
| `باتيتو_بولارس_بيانات_فرام_اقرأ_كسف` | `patito.polars.DataFrame.read_csv` | دالة |
| `باتيتو_بولارس_بيانات_فرام_تكرار_موديلس` | `patito.polars.DataFrame.iter_models` | دالة |
| `باتيتو_بولارس_بيانات_فرام_جلب` | `patito.polars.DataFrame.get` | دالة |
| `باتيتو_بولارس_بيانات_فرام_ديريف` | `patito.polars.DataFrame.derive` | دالة |
| `باتيتو_بولارس_بيانات_فرام_سيليكت` | `patito.polars.DataFrame.select` | دالة |
| `باتيتو_بولارس_بيانات_فرام_صفّي` | `patito.polars.DataFrame.filter` | دالة |
| `باتيتو_بولارس_بيانات_فرام_ضبط_موديل` | `patito.polars.DataFrame.set_model` | دالة |
| `باتيتو_بولارس_بيانات_فرام_فاليدات` | `patito.polars.DataFrame.validate` | دالة |
| `باتيتو_بولارس_بيانات_فرام_فيل_نول` | `patito.polars.DataFrame.fill_null` | دالة |
| `باتيتو_بولارس_بيانات_فرام_كاست` | `patito.polars.DataFrame.cast` | دالة |
| `باتيتو_بولارس_بيانات_فرام_كسول` | `patito.polars.DataFrame.lazy` | دالة |
| `باتيتو_بولارس_بيانات_فرام_ونالياس` | `patito.polars.DataFrame.unalias` | دالة |
| `باتيتو_بولارس_بيانات_فرام_ويث_كولومنس` | `patito.polars.DataFrame.with_columns` | دالة |
| `باتيتو_بولارس_كسول_فرام` | `patito.polars.LazyFrame` | دالة |
| `باتيتو_بولارس_كسول_فرام_ديريف` | `patito.polars.LazyFrame.derive` | دالة |
| `باتيتو_بولارس_كسول_فرام_ضبط_موديل` | `patito.polars.LazyFrame.set_model` | دالة |
| `باتيتو_بولارس_كسول_فرام_فروم_يكسيستينج` | `patito.polars.LazyFrame.from_existing` | دالة |
| `باتيتو_بولارس_كسول_فرام_كاست` | `patito.polars.LazyFrame.cast` | دالة |
| `باتيتو_بولارس_كسول_فرام_كوليكت` | `patito.polars.LazyFrame.collect` | دالة |
| `باتيتو_بولارس_كسول_فرام_ونالياس` | `patito.polars.LazyFrame.unalias` | دالة |
| `باتيتو_بولارس_موديل_جينيراتور` | `patito.polars.ModelGenerator` | دالة |
| `باتيتو_بولارس_موديل_جينيراتور_إلى_قائمة` | `patito.polars.ModelGenerator.to_list` | دالة |
| `باتيتو_بيدانتيك_فيلد` | `patito.pydantic.Field` | دالة |
| `باتيتو_بيدانتيك_موديل` | `patito.pydantic.Model` | دالة |
| `باتيتو_بيدانتيك_موديل_أسقط` | `patito.pydantic.Model.drop` | دالة |
| `باتيتو_بيدانتيك_موديل_اربط` | `patito.pydantic.Model.join` | دالة |
| `باتيتو_بيدانتيك_موديل_بانداس_يكسامبليس` | `patito.pydantic.Model.pandas_examples` | دالة |
| `باتيتو_بيدانتيك_موديل_بريفيكس` | `patito.pydantic.Model.prefix` | دالة |
| `باتيتو_بيدانتيك_موديل_تكرار_موديلس` | `patito.pydantic.Model.iter_models` | دالة |
| `باتيتو_بيدانتيك_موديل_رينام` | `patito.pydantic.Model.rename` | دالة |
| `باتيتو_بيدانتيك_موديل_سوفيكس` | `patito.pydantic.Model.suffix` | دالة |
| `باتيتو_بيدانتيك_موديل_سيليكت` | `patito.pydantic.Model.select` | دالة |
| `باتيتو_بيدانتيك_موديل_فاليدات` | `patito.pydantic.Model.validate` | دالة |
| `باتيتو_بيدانتيك_موديل_فاليدات_ستشيما` | `patito.pydantic.Model.validate_schema` | دالة |
| `باتيتو_بيدانتيك_موديل_فروم_رو` | `patito.pydantic.Model.from_row` | دالة |
| `باتيتو_بيدانتيك_موديل_ميتاكلاس` | `patito.pydantic.ModelMetaclass` | دالة |
| `باتيتو_بيدانتيك_موديل_ويث_فيلدس` | `patito.pydantic.Model.with_fields` | دالة |
| `باتيتو_بيدانتيك_موديل_يكسامبل` | `patito.pydantic.Model.example` | دالة |
| `باتيتو_بيدانتيك_موديل_يكسامبل_قيمة` | `patito.pydantic.Model.example_value` | دالة |
| `باتيتو_بيدانتيك_موديل_يكسامبليس` | `patito.pydantic.Model.examples` | دالة |
| `باتيتو_فاليداتورس_فاليدات` | `patito.validators.validate` | دالة |
| `باتيتو_يكسيبتيونس_بيانات_فرام_فاليداتيون_خطأ` | `patito.exceptions.DataFrameValidationError` | دالة |
| `باتيتو_يكسيبتيونس_بيانات_فرام_فاليداتيون_خطأ_يرورس` | `patito.exceptions.DataFrameValidationError.errors` | دالة |
| `باتيتو_يكسيبتيونس_جلب_يكسك_نوع` | `patito.exceptions.get_exc_type` | دالة |
| `باتيتو_يكسيبتيونس_خطأ_غلاف` | `patito.exceptions.ErrorWrapper` | دالة |
| `باتيتو_يكسيبتيونس_خطأ_غلاف_لوك_صف` | `patito.exceptions.ErrorWrapper.loc_tuple` | دالة |
| `باتيتو_يكسيبتيونس_خطأ_قاموس` | `patito.exceptions.error_dict` | دالة |
| `باتيتو_يكسيبتيونس_ديسبلي_يرورس` | `patito.exceptions.display_errors` | دالة |
| `باتيتو_يكسيبتيونس_رو_دويس_نوت_يكسيست` | `patito.exceptions.RowDoesNotExist` | دالة |
| `باتيتو_يكسيبتيونس_رو_قيمة_خطأ` | `patito.exceptions.RowValueError` | دالة |
| `باتيتو_يكسيبتيونس_سطّح_يرورس` | `patito.exceptions.flatten_errors` | دالة |
| `باتيتو_يكسيبتيونس_سوبيرفلواوس_كولومنس_خطأ` | `patito.exceptions.SuperfluousColumnsError` | دالة |
| `باتيتو_يكسيبتيونس_كولومن_D_نوع_خطأ` | `patito.exceptions.ColumnDTypeError` | دالة |
| `باتيتو_يكسيبتيونس_مولتيبل_روس_ريتورنيد` | `patito.exceptions.MultipleRowsReturned` | دالة |
| `باتيتو_يكسيبتيونس_ميسينج_قيم_خطأ` | `patito.exceptions.MissingValuesError` | دالة |
| `باتيتو_يكسيبتيونس_ميسينج_كولومنس_خطأ` | `patito.exceptions.MissingColumnsError` | دالة |
| `باتيتو_يكسيبتيونس_ورونج_كولومنس_خطأ` | `patito.exceptions.WrongColumnsError` | دالة |
| `باتيتو_بولارس_TYPE_تشيكينج` | `patito.polars.TYPE_CHECKING` | ثابت |
| `باتيتو_بيدانتيك_TYPE_تشيكينج` | `patito.pydantic.TYPE_CHECKING` | ثابت |
| `باتيتو_فاليداتورس_TYPE_تشيكينج` | `patito.validators.TYPE_CHECKING` | ثابت |
| `باتيتو_يكسيبتيونس_TYPE_تشيكينج` | `patito.exceptions.TYPE_CHECKING` | ثابت |
