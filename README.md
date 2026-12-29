Last updated: 2026-12-02

# مكتبة pytest_bdd للغة APL

اختبارات BDD داخل pytest. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_bdd`.

## التثبيت

```
عمار مكتبة تحميل pytest_bdd
```

أو من داخل مشروعك:

```apl
استورد pytest_bdd
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_bdd`، فلازم تكون متسطبة:

```
pip install pytest-bdd
```

## الكلمات اللي بتضيفها

**179 عنصراً عربياً** (الدوال: 171، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بايتست_بي_دي_دي_بارسير_باكجراوند` | `pytest_bdd.parser.Background` | دالة |
| `بايتست_بي_دي_دي_بارسير_باكجراوند_أضف_ستيب` | `pytest_bdd.parser.Background.add_step` | دالة |
| `بايتست_بي_دي_دي_بارسير_جلب_تاج_ناميس` | `pytest_bdd.parser.get_tag_names` | دالة |
| `بايتست_بي_دي_دي_بارسير_رول` | `pytest_bdd.parser.Rule` | دالة |
| `بايتست_بي_دي_دي_بارسير_ريندير_نص` | `pytest_bdd.parser.render_string` | دالة |
| `بايتست_بي_دي_دي_بارسير_ستيب` | `pytest_bdd.parser.Step` | دالة |
| `بايتست_بي_دي_دي_بارسير_ستيب_ريندير_داتاتابل` | `pytest_bdd.parser.Step.render_datatable` | دالة |
| `بايتست_بي_دي_دي_بارسير_سيناريو` | `pytest_bdd.parser.Scenario` | دالة |
| `بايتست_بي_دي_دي_بارسير_سيناريو_تيمبلات` | `pytest_bdd.parser.ScenarioTemplate` | دالة |
| `بايتست_بي_دي_دي_بارسير_سيناريو_تيمبلات_أضف_ستيب` | `pytest_bdd.parser.ScenarioTemplate.add_step` | دالة |
| `بايتست_بي_دي_دي_بارسير_سيناريو_تيمبلات_ريندير` | `pytest_bdd.parser.ScenarioTemplate.render` | دالة |
| `بايتست_بي_دي_دي_بارسير_فيتور` | `pytest_bdd.parser.Feature` | دالة |
| `بايتست_بي_دي_دي_بارسير_فيتور_بارسير` | `pytest_bdd.parser.FeatureParser` | دالة |
| `بايتست_بي_دي_دي_بارسير_فيتور_بارسير_بارس` | `pytest_bdd.parser.FeatureParser.parse` | دالة |
| `بايتست_بي_دي_دي_بارسير_فيتور_بارسير_بارس_باكجراوند` | `pytest_bdd.parser.FeatureParser.parse_background` | دالة |
| `بايتست_بي_دي_دي_بارسير_فيتور_بارسير_بارس_ستيبس` | `pytest_bdd.parser.FeatureParser.parse_steps` | دالة |
| `بايتست_بي_دي_دي_بارسير_فيتور_بارسير_بارس_سيناريو` | `pytest_bdd.parser.FeatureParser.parse_scenario` | دالة |
| `بايتست_بي_دي_دي_بارسير_يكسامبليس` | `pytest_bdd.parser.Examples` | دالة |
| `بايتست_بي_دي_دي_بارسير_يكسامبليس_أضف_يكسامبل` | `pytest_bdd.parser.Examples.add_example` | دالة |
| `بايتست_بي_دي_دي_بارسير_يكسامبليس_اس_كونتيكستس` | `pytest_bdd.parser.Examples.as_contexts` | دالة |
| `بايتست_بي_دي_دي_بارسير_يكسامبليس_ضبط_بارام_ناميس` | `pytest_bdd.parser.Examples.set_param_names` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_بارس` | `pytest_bdd.parsers.parse` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_بارس_بارس_ارجومينتس` | `pytest_bdd.parsers.parse.parse_arguments` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_بارس_يس_ماتشينج` | `pytest_bdd.parsers.parse.is_matching` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_جلب_بارسير` | `pytest_bdd.parsers.get_parser` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_ري` | `pytest_bdd.parsers.re` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_ري_بارس_ارجومينتس` | `pytest_bdd.parsers.re.parse_arguments` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_ري_يس_ماتشينج` | `pytest_bdd.parsers.re.is_matching` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_ستيب_بارسير` | `pytest_bdd.parsers.StepParser` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_ستيب_بارسير_بارس_ارجومينتس` | `pytest_bdd.parsers.StepParser.parse_arguments` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_ستيب_بارسير_يس_ماتشينج` | `pytest_bdd.parsers.StepParser.is_matching` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_كفبارس` | `pytest_bdd.parsers.cfparse` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_نص` | `pytest_bdd.parsers.string` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_نص_بارس_ارجومينتس` | `pytest_bdd.parsers.string.parse_arguments` | دالة |
| `بايتست_بي_دي_دي_بارسيرس_نص_يس_ماتشينج` | `pytest_bdd.parsers.string.is_matching` | دالة |
| `بايتست_بي_دي_دي_بلوجين_أضف_بد_يني` | `pytest_bdd.plugin.add_bdd_ini` | دالة |
| `بايتست_بي_دي_دي_بلوجين_بيتيست_ادهوكس` | `pytest_bdd.plugin.pytest_addhooks` | دالة |
| `بايتست_بي_دي_دي_بلوجين_بيتيست_ادوبتيون` | `pytest_bdd.plugin.pytest_addoption` | دالة |
| `بايتست_بي_دي_دي_بلوجين_بيتيست_بد_ابلي_تاج` | `pytest_bdd.plugin.pytest_bdd_apply_tag` | دالة |
| `بايتست_بي_دي_دي_بلوجين_بيتيست_بد_بعد_ستيب` | `pytest_bdd.plugin.pytest_bdd_after_step` | دالة |
| `بايتست_بي_دي_دي_بلوجين_بيتيست_بد_ستيب_خطأ` | `pytest_bdd.plugin.pytest_bdd_step_error` | دالة |
| `بايتست_بي_دي_دي_بلوجين_بيتيست_بد_قبل_ستيب` | `pytest_bdd.plugin.pytest_bdd_before_step` | دالة |
| `بايتست_بي_دي_دي_بلوجين_بيتيست_بد_قبل_سيناريو` | `pytest_bdd.plugin.pytest_bdd_before_scenario` | دالة |
| `بايتست_بي_دي_دي_بلوجين_بيتيست_رونتيست_ماكيريبورت` | `pytest_bdd.plugin.pytest_runtest_makereport` | دالة |
| `بايتست_بي_دي_دي_بلوجين_بيتيست_كمدلين_مين` | `pytest_bdd.plugin.pytest_cmdline_main` | دالة |
| `بايتست_بي_دي_دي_بلوجين_بيتيست_كونفيجور` | `pytest_bdd.plugin.pytest_configure` | دالة |
| `بايتست_بي_دي_دي_بلوجين_بيتيست_ونكونفيجور` | `pytest_bdd.plugin.pytest_unconfigure` | دالة |
| `بايتست_بي_دي_دي_جينيراتيون_أضف_خيارات` | `pytest_bdd.generation.add_options` | دالة |
| `بايتست_بي_دي_دي_جينيراتيون_بارس_فيتور_فيليس` | `pytest_bdd.generation.parse_feature_files` | دالة |
| `بايتست_بي_دي_دي_جينيراتيون_برينت_ميسينج_كود` | `pytest_bdd.generation.print_missing_code` | دالة |
| `بايتست_بي_دي_دي_جينيراتيون_جمّع_ستيبس` | `pytest_bdd.generation.group_steps` | دالة |
| `بايتست_بي_دي_دي_جينيراتيون_جينيرات_كود` | `pytest_bdd.generation.generate_code` | دالة |
| `بايتست_بي_دي_دي_جينيراتيون_شو_ميسينج_كود` | `pytest_bdd.generation.show_missing_code` | دالة |
| `بايتست_بي_دي_دي_جينيراتيون_كمدلين_مين` | `pytest_bdd.generation.cmdline_main` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_بعد_ستيب` | `pytest_bdd.reporting.after_step` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_رول_قاموس` | `pytest_bdd.reporting.RuleDict` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_رونتيست_ماكيريبورت` | `pytest_bdd.reporting.runtest_makereport` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_ريبورت_كونتيكست` | `pytest_bdd.reporting.ReportContext` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_ستيب_خطأ` | `pytest_bdd.reporting.step_error` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_ستيب_ريبورت` | `pytest_bdd.reporting.StepReport` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_ستيب_ريبورت_سيرياليز` | `pytest_bdd.reporting.StepReport.serialize` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_ستيب_ريبورت_فيناليز` | `pytest_bdd.reporting.StepReport.finalize` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_ستيب_ريبورت_قاموس` | `pytest_bdd.reporting.StepReportDict` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_سيناريو_ريبورت` | `pytest_bdd.reporting.ScenarioReport` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_سيناريو_ريبورت_أضف_ستيب_ريبورت` | `pytest_bdd.reporting.ScenarioReport.add_step_report` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_سيناريو_ريبورت_سيرياليز` | `pytest_bdd.reporting.ScenarioReport.serialize` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_سيناريو_ريبورت_فيل` | `pytest_bdd.reporting.ScenarioReport.fail` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_سيناريو_ريبورت_قاموس` | `pytest_bdd.reporting.ScenarioReportDict` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_فيتور_قاموس` | `pytest_bdd.reporting.FeatureDict` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_قبل_ستيب` | `pytest_bdd.reporting.before_step` | دالة |
| `بايتست_بي_دي_دي_ريبورتينج_قبل_سيناريو` | `pytest_bdd.reporting.before_scenario` | دالة |
| `بايتست_بي_دي_دي_ستيبس_ثين` | `pytest_bdd.steps.then` | دالة |
| `بايتست_بي_دي_دي_ستيبس_جد_فريد_اسم` | `pytest_bdd.steps.find_unique_name` | دالة |
| `بايتست_بي_دي_دي_ستيبس_جلب_ستيب_فيكستور_اسم` | `pytest_bdd.steps.get_step_fixture_name` | دالة |
| `بايتست_بي_دي_دي_ستيبس_جيفين` | `pytest_bdd.steps.given` | دالة |
| `بايتست_بي_دي_دي_ستيبس_ستيب` | `pytest_bdd.steps.step` | دالة |
| `بايتست_بي_دي_دي_ستيبس_ستيب_اسم_بريفيكس` | `pytest_bdd.steps.StepNamePrefix` | دالة |
| `بايتست_بي_دي_دي_ستيبس_ستيب_فونكتيون_كونتيكست` | `pytest_bdd.steps.StepFunctionContext` | دالة |
| `بايتست_بي_دي_دي_ستيبس_وهين` | `pytest_bdd.steps.when` | دالة |
| `بايتست_بي_دي_دي_سكريبتس_برينت_جينيراتيد_كود` | `pytest_bdd.scripts.print_generated_code` | دالة |
| `بايتست_بي_دي_دي_سكريبتس_تشيك_يكسيستينس` | `pytest_bdd.scripts.check_existense` | دالة |
| `بايتست_بي_دي_دي_سكريبتس_ميجرات_تيستس` | `pytest_bdd.scripts.migrate_tests` | دالة |
| `بايتست_بي_دي_دي_سكريبتس_ميجرات_تيستس_ين_ملف` | `pytest_bdd.scripts.migrate_tests_in_file` | دالة |
| `بايتست_بي_دي_دي_سكريبتس_مين` | `pytest_bdd.scripts.main` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_باكجراوند` | `pytest_bdd.gherkin_parser.Background` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_باكجراوند_فروم_قاموس` | `pytest_bdd.gherkin_parser.Background.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_بيانات_تابل` | `pytest_bdd.gherkin_parser.DataTable` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_بيانات_تابل_راو` | `pytest_bdd.gherkin_parser.DataTable.raw` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_بيانات_تابل_فروم_قاموس` | `pytest_bdd.gherkin_parser.DataTable.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_تاج` | `pytest_bdd.gherkin_parser.Tag` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_تاج_فروم_قاموس` | `pytest_bdd.gherkin_parser.Tag.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_تشيلد` | `pytest_bdd.gherkin_parser.Child` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_تشيلد_فروم_قاموس` | `pytest_bdd.gherkin_parser.Child.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_جلب_غيركين_دوكومينت` | `pytest_bdd.gherkin_parser.get_gherkin_document` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_دوك_نص` | `pytest_bdd.gherkin_parser.DocString` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_دوك_نص_فروم_قاموس` | `pytest_bdd.gherkin_parser.DocString.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_رو` | `pytest_bdd.gherkin_parser.Row` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_رو_فروم_قاموس` | `pytest_bdd.gherkin_parser.Row.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_رول` | `pytest_bdd.gherkin_parser.Rule` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_رول_فروم_قاموس` | `pytest_bdd.gherkin_parser.Rule.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_ستيب` | `pytest_bdd.gherkin_parser.Step` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_ستيب_فروم_قاموس` | `pytest_bdd.gherkin_parser.Step.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_سيل` | `pytest_bdd.gherkin_parser.Cell` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_سيل_فروم_قاموس` | `pytest_bdd.gherkin_parser.Cell.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_سيناريو` | `pytest_bdd.gherkin_parser.Scenario` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_سيناريو_فروم_قاموس` | `pytest_bdd.gherkin_parser.Scenario.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_غيركين_دوكومينت` | `pytest_bdd.gherkin_parser.GherkinDocument` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_غيركين_دوكومينت_فروم_قاموس` | `pytest_bdd.gherkin_parser.GherkinDocument.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_فيتور` | `pytest_bdd.gherkin_parser.Feature` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_فيتور_فروم_قاموس` | `pytest_bdd.gherkin_parser.Feature.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_كومينت` | `pytest_bdd.gherkin_parser.Comment` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_كومينت_فروم_قاموس` | `pytest_bdd.gherkin_parser.Comment.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_لوكاتيون` | `pytest_bdd.gherkin_parser.Location` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_لوكاتيون_فروم_قاموس` | `pytest_bdd.gherkin_parser.Location.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_هاندل_غيركين_بارسير_خطأ` | `pytest_bdd.gherkin_parser.handle_gherkin_parser_error` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_يكسامبليس_تابل` | `pytest_bdd.gherkin_parser.ExamplesTable` | دالة |
| `بايتست_بي_دي_دي_غيركين_بارسير_يكسامبليس_تابل_فروم_قاموس` | `pytest_bdd.gherkin_parser.ExamplesTable.from_dict` | دالة |
| `بايتست_بي_دي_دي_غيركين_تيرمينال_ريبورتير_أضف_خيارات` | `pytest_bdd.gherkin_terminal_reporter.add_options` | دالة |
| `بايتست_بي_دي_دي_غيركين_تيرمينال_ريبورتير_غيركين_تيرمينال_ريبورتير` | `pytest_bdd.gherkin_terminal_reporter.GherkinTerminalReporter` | دالة |
| `بايتست_بي_دي_دي_غيركين_تيرمينال_ريبورتير_غيركين_تيرمينال_ريبورتير_بيتيست_رونتيست_لوجريبورت` | `pytest_bdd.gherkin_terminal_reporter.GherkinTerminalReporter.pytest_runtest_logreport` | دالة |
| `بايتست_بي_دي_دي_غيركين_تيرمينال_ريبورتير_كونفيجور` | `pytest_bdd.gherkin_terminal_reporter.configure` | دالة |
| `بايتست_بي_دي_دي_فيتور_جلب_فيتور` | `pytest_bdd.feature.get_feature` | دالة |
| `بايتست_بي_دي_دي_فيتور_جلب_فيتوريس` | `pytest_bdd.feature.get_features` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_أضف_خيارات` | `pytest_bdd.cucumber_json.add_options` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_تاج_يليمينت_قاموس` | `pytest_bdd.cucumber_json.TagElementDict` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_ستيب_يليمينت_قاموس` | `pytest_bdd.cucumber_json.StepElementDict` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_سجل_BDD_كوكومبير_JSON` | `pytest_bdd.cucumber_json.LogBDDCucumberJSON` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_سجل_BDD_كوكومبير_JSON_بيتيست_تيرمينال_سوماري` | `pytest_bdd.cucumber_json.LogBDDCucumberJSON.pytest_terminal_summary` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_سجل_BDD_كوكومبير_JSON_بيتيست_رونتيست_لوجريبورت` | `pytest_bdd.cucumber_json.LogBDDCucumberJSON.pytest_runtest_logreport` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_سجل_BDD_كوكومبير_JSON_بيتيست_سيسيونستارت` | `pytest_bdd.cucumber_json.LogBDDCucumberJSON.pytest_sessionstart` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_سجل_BDD_كوكومبير_JSON_بيتيست_سيسيونفينيش` | `pytest_bdd.cucumber_json.LogBDDCucumberJSON.pytest_sessionfinish` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_سيناريو_يليمينت_قاموس` | `pytest_bdd.cucumber_json.ScenarioElementDict` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_طابق_يليمينت_قاموس` | `pytest_bdd.cucumber_json.MatchElementDict` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_فيتور_يليمينت_قاموس` | `pytest_bdd.cucumber_json.FeatureElementDict` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_فيتوريس_قاموس` | `pytest_bdd.cucumber_json.FeaturesDict` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_كونفيجور` | `pytest_bdd.cucumber_json.configure` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_نتيجة_يليمينت_قاموس` | `pytest_bdd.cucumber_json.ResultElementDict` | دالة |
| `بايتست_بي_دي_دي_كوكومبير_جسون_ونكونفيجور` | `pytest_bdd.cucumber_json.unconfigure` | دالة |
| `بايتست_بي_دي_دي_كومبات_جلب_فيكستور_ناميس` | `pytest_bdd.compat.get_fixture_names` | دالة |
| `بايتست_بي_دي_دي_كومبات_جيتفيكستوريديفس` | `pytest_bdd.compat.getfixturedefs` | دالة |
| `بايتست_بي_دي_دي_كومبات_ينجيكت_تيمبوراري_فيكستوريديفس` | `pytest_bdd.compat.inject_temporary_fixturedefs` | دالة |
| `بايتست_بي_دي_دي_كومبات_ينجيكت_فيكستور` | `pytest_bdd.compat.inject_fixture` | دالة |
| `بايتست_بي_دي_دي_هوكس_بيتيست_بد_ابلي_تاج` | `pytest_bdd.hooks.pytest_bdd_apply_tag` | دالة |
| `بايتست_بي_دي_دي_هوكس_بيتيست_بد_بعد_ستيب` | `pytest_bdd.hooks.pytest_bdd_after_step` | دالة |
| `بايتست_بي_دي_دي_هوكس_بيتيست_بد_بعد_سيناريو` | `pytest_bdd.hooks.pytest_bdd_after_scenario` | دالة |
| `بايتست_بي_دي_دي_هوكس_بيتيست_بد_ستيب_خطأ` | `pytest_bdd.hooks.pytest_bdd_step_error` | دالة |
| `بايتست_بي_دي_دي_هوكس_بيتيست_بد_ستيب_فونك_لوكوب_خطأ` | `pytest_bdd.hooks.pytest_bdd_step_func_lookup_error` | دالة |
| `بايتست_بي_دي_دي_هوكس_بيتيست_بد_قبل_ستيب` | `pytest_bdd.hooks.pytest_bdd_before_step` | دالة |
| `بايتست_بي_دي_دي_هوكس_بيتيست_بد_قبل_ستيب_استدعاء` | `pytest_bdd.hooks.pytest_bdd_before_step_call` | دالة |
| `بايتست_بي_دي_دي_هوكس_بيتيست_بد_قبل_سيناريو` | `pytest_bdd.hooks.pytest_bdd_before_scenario` | دالة |
| `بايتست_بي_دي_دي_وتيلس_جلب_ريكويريد_ارجس` | `pytest_bdd.utils.get_required_args` | دالة |
| `بايتست_بي_دي_دي_وتيلس_جلب_كالير_مودول_لوكالس` | `pytest_bdd.utils.get_caller_module_locals` | دالة |
| `بايتست_بي_دي_دي_وتيلس_جلب_كالير_مودول_مسار` | `pytest_bdd.utils.get_caller_module_path` | دالة |
| `بايتست_بي_دي_دي_وتيلس_ريجيستري_جلب_ساف` | `pytest_bdd.utils.registry_get_safe` | دالة |
| `بايتست_بي_دي_دي_وتيلس_ضبط_افتراضي` | `pytest_bdd.utils.setdefault` | دالة |
| `بايتست_بي_دي_دي_وتيلس_فرّغ_وبج` | `pytest_bdd.utils.dump_obj` | دالة |
| `بايتست_بي_دي_دي_وتيلس_كوليكت_دومبيد_وبجيكتس` | `pytest_bdd.utils.collect_dumped_objects` | دالة |
| `بايتست_بي_دي_دي_وتيلس_يدينتيتي` | `pytest_bdd.utils.identity` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_باكجراوند_خطأ` | `pytest_bdd.exceptions.BackgroundError` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_توكين_خطأ` | `pytest_bdd.exceptions.TokenError` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_رول_خطأ` | `pytest_bdd.exceptions.RuleError` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_ستيب_خطأ` | `pytest_bdd.exceptions.StepError` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_ستيب_ديفينيتيون_نوت_فاوند_خطأ` | `pytest_bdd.exceptions.StepDefinitionNotFoundError` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_ستيب_يمبليمينتاتيون_خطأ` | `pytest_bdd.exceptions.StepImplementationError` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_سيناريو_خطأ` | `pytest_bdd.exceptions.ScenarioError` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_سيناريو_فاليداتيون_خطأ` | `pytest_bdd.exceptions.ScenarioValidationError` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_سيناريو_نوت_فاوند` | `pytest_bdd.exceptions.ScenarioNotFound` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_سيناريو_يس_مزخرف_فقط` | `pytest_bdd.exceptions.ScenarioIsDecoratorOnly` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_غيركين_بارس_خطأ` | `pytest_bdd.exceptions.GherkinParseError` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_فيتور_خطأ` | `pytest_bdd.exceptions.FeatureError` | دالة |
| `بايتست_بي_دي_دي_يكسيبتيونس_نو_سيناريوس_فاوند` | `pytest_bdd.exceptions.NoScenariosFound` | دالة |
| `بايتست_بي_دي_دي_أنواع_GIVEN` | `pytest_bdd.types.GIVEN` | ثابت |
| `بايتست_بي_دي_دي_أنواع_THEN` | `pytest_bdd.types.THEN` | ثابت |
| `بايتست_بي_دي_دي_أنواع_WHEN` | `pytest_bdd.types.WHEN` | ثابت |
| `بايتست_بي_دي_دي_بلوجين_TYPE_تشيكينج` | `pytest_bdd.plugin.TYPE_CHECKING` | ثابت |
| `بايتست_بي_دي_دي_جينيراتيون_TYPE_تشيكينج` | `pytest_bdd.generation.TYPE_CHECKING` | ثابت |
| `بايتست_بي_دي_دي_ريبورتينج_TYPE_تشيكينج` | `pytest_bdd.reporting.TYPE_CHECKING` | ثابت |
| `بايتست_بي_دي_دي_كوكومبير_جسون_TYPE_تشيكينج` | `pytest_bdd.cucumber_json.TYPE_CHECKING` | ثابت |
| `بايتست_بي_دي_دي_وتيلس_TYPE_تشيكينج` | `pytest_bdd.utils.TYPE_CHECKING` | ثابت |
