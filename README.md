# مكتبة textparser للغة APL

مكتبة textparser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `textparser`.

## التثبيت

```
عمار مكتبة تحميل textparser
```

أو من داخل مشروعك:

```apl
استورد textparser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `textparser`، فلازم تكون متسطبة:

```
pip install textparser
```

## الكلمات اللي بتضيفها

**53 عنصراً عربياً** (الدوال: 53، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيكستبارسير_أي` | `textparser.Any` | دالة |
| `تيكستبارسير_أي_طابق` | `textparser.Any.match` | دالة |
| `تيكستبارسير_أي_ونتيل` | `textparser.AnyUntil` | دالة |
| `تيكستبارسير_أي_ونتيل_طابق` | `textparser.AnyUntil.match` | دالة |
| `تيكستبارسير_اند` | `textparser.And` | دالة |
| `تيكستبارسير_اند_طابق` | `textparser.And.match` | دالة |
| `تيكستبارسير_باتيرن` | `textparser.Pattern` | دالة |
| `تيكستبارسير_باتيرن_طابق` | `textparser.Pattern.match` | دالة |
| `تيكستبارسير_بارس_خطأ` | `textparser.ParseError` | دالة |
| `تيكستبارسير_بارسير` | `textparser.Parser` | دالة |
| `تيكستبارسير_بارسير_بارس` | `textparser.Parser.parse` | دالة |
| `تيكستبارسير_بارسير_توكين_سبيكس` | `textparser.Parser.token_specs` | دالة |
| `تيكستبارسير_بارسير_توكينيز` | `textparser.Parser.tokenize` | دالة |
| `تيكستبارسير_بارسير_جرامار` | `textparser.Parser.grammar` | دالة |
| `تيكستبارسير_بارسير_كيوردس` | `textparser.Parser.keywords` | دالة |
| `تيكستبارسير_تاج` | `textparser.Tag` | دالة |
| `تيكستبارسير_تاج_طابق` | `textparser.Tag.match` | دالة |
| `تيكستبارسير_تسلسل` | `textparser.Sequence` | دالة |
| `تيكستبارسير_تسلسل_طابق` | `textparser.Sequence.match` | دالة |
| `تيكستبارسير_تشويك` | `textparser.Choice` | دالة |
| `تيكستبارسير_تشويك_2` | `textparser.choice` | دالة |
| `تيكستبارسير_تشويك_طابق` | `textparser.Choice.match` | دالة |
| `تيكستبارسير_تشويك_قاموس` | `textparser.ChoiceDict` | دالة |
| `تيكستبارسير_تشويك_قاموس_طابق` | `textparser.ChoiceDict.match` | دالة |
| `تيكستبارسير_توكين` | `textparser.Token` | دالة |
| `تيكستبارسير_توكينيز_خطأ` | `textparser.TokenizeError` | دالة |
| `تيكستبارسير_توكينيز_ينيت` | `textparser.tokenize_init` | دالة |
| `تيكستبارسير_جرامار` | `textparser.Grammar` | دالة |
| `تيكستبارسير_جرامار_بارس` | `textparser.Grammar.parse` | دالة |
| `تيكستبارسير_جرامار_خطأ` | `textparser.GrammarError` | دالة |
| `تيكستبارسير_خطأ` | `textparser.Error` | دالة |
| `تيكستبارسير_ديليميتيد_قائمة` | `textparser.DelimitedList` | دالة |
| `تيكستبارسير_ديليميتيد_قائمة_طابق` | `textparser.DelimitedList.match` | دالة |
| `تيكستبارسير_ريبلاك_بلوكس` | `textparser.replace_blocks` | دالة |
| `تيكستبارسير_ريبيتيد` | `textparser.Repeated` | دالة |
| `تيكستبارسير_ريبيتيد_طابق` | `textparser.Repeated.match` | دالة |
| `تيكستبارسير_ريبيتيد_قاموس` | `textparser.RepeatedDict` | دالة |
| `تيكستبارسير_ريبيتيد_قاموس_طابق` | `textparser.RepeatedDict.match` | دالة |
| `تيكستبارسير_زيرو_ور_مور` | `textparser.ZeroOrMore` | دالة |
| `تيكستبارسير_زيرو_ور_مور_قاموس` | `textparser.ZeroOrMoreDict` | دالة |
| `تيكستبارسير_سطر` | `textparser.line` | دالة |
| `تيكستبارسير_فوروارد` | `textparser.Forward` | دالة |
| `تيكستبارسير_فوروارد_طابق` | `textparser.Forward.match` | دالة |
| `تيكستبارسير_كولومن` | `textparser.column` | دالة |
| `تيكستبارسير_ماركوب_سطر` | `textparser.markup_line` | دالة |
| `تيكستبارسير_نو_طابق` | `textparser.NoMatch` | دالة |
| `تيكستبارسير_نو_طابق_طابق` | `textparser.NoMatch.match` | دالة |
| `تيكستبارسير_نوت` | `textparser.Not` | دالة |
| `تيكستبارسير_نوت_طابق` | `textparser.Not.match` | دالة |
| `تيكستبارسير_واحد_ور_مور` | `textparser.OneOrMore` | دالة |
| `تيكستبارسير_واحد_ور_مور_قاموس` | `textparser.OneOrMoreDict` | دالة |
| `تيكستبارسير_وبتيونال` | `textparser.Optional` | دالة |
| `تيكستبارسير_وبتيونال_طابق` | `textparser.Optional.match` | دالة |
