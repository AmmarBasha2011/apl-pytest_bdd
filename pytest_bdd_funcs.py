"""مولّد تلقائياً — مكتبة pytest_bdd لـ APL.

اختبارات BDD داخل pytest.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_bdd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_BDD_FUNCS = {
    "بايتست_بي_دي_دي_بارسير_باكجراوند": "pytest_bdd.parser.Background",
    "بايتست_بي_دي_دي_بارسير_باكجراوند_أضف_ستيب": "pytest_bdd.parser.Background.add_step",
    "بايتست_بي_دي_دي_بارسير_جلب_تاج_ناميس": "pytest_bdd.parser.get_tag_names",
    "بايتست_بي_دي_دي_بارسير_رول": "pytest_bdd.parser.Rule",
    "بايتست_بي_دي_دي_بارسير_ريندير_نص": "pytest_bdd.parser.render_string",
    "بايتست_بي_دي_دي_بارسير_ستيب": "pytest_bdd.parser.Step",
    "بايتست_بي_دي_دي_بارسير_ستيب_ريندير_داتاتابل": "pytest_bdd.parser.Step.render_datatable",
    "بايتست_بي_دي_دي_بارسير_سيناريو": "pytest_bdd.parser.Scenario",
    "بايتست_بي_دي_دي_بارسير_سيناريو_تيمبلات": "pytest_bdd.parser.ScenarioTemplate",
    "بايتست_بي_دي_دي_بارسير_سيناريو_تيمبلات_أضف_ستيب": "pytest_bdd.parser.ScenarioTemplate.add_step",
    "بايتست_بي_دي_دي_بارسير_سيناريو_تيمبلات_ريندير": "pytest_bdd.parser.ScenarioTemplate.render",
    "بايتست_بي_دي_دي_بارسير_فيتور": "pytest_bdd.parser.Feature",
    "بايتست_بي_دي_دي_بارسير_فيتور_بارسير": "pytest_bdd.parser.FeatureParser",
    "بايتست_بي_دي_دي_بارسير_فيتور_بارسير_بارس": "pytest_bdd.parser.FeatureParser.parse",
    "بايتست_بي_دي_دي_بارسير_فيتور_بارسير_بارس_باكجراوند": "pytest_bdd.parser.FeatureParser.parse_background",
    "بايتست_بي_دي_دي_بارسير_فيتور_بارسير_بارس_ستيبس": "pytest_bdd.parser.FeatureParser.parse_steps",
    "بايتست_بي_دي_دي_بارسير_فيتور_بارسير_بارس_سيناريو": "pytest_bdd.parser.FeatureParser.parse_scenario",
    "بايتست_بي_دي_دي_بارسير_يكسامبليس": "pytest_bdd.parser.Examples",
    "بايتست_بي_دي_دي_بارسير_يكسامبليس_أضف_يكسامبل": "pytest_bdd.parser.Examples.add_example",
    "بايتست_بي_دي_دي_بارسير_يكسامبليس_اس_كونتيكستس": "pytest_bdd.parser.Examples.as_contexts",
    "بايتست_بي_دي_دي_بارسير_يكسامبليس_ضبط_بارام_ناميس": "pytest_bdd.parser.Examples.set_param_names",
    "بايتست_بي_دي_دي_بارسيرس_بارس": "pytest_bdd.parsers.parse",
    "بايتست_بي_دي_دي_بارسيرس_بارس_بارس_ارجومينتس": "pytest_bdd.parsers.parse.parse_arguments",
    "بايتست_بي_دي_دي_بارسيرس_بارس_يس_ماتشينج": "pytest_bdd.parsers.parse.is_matching",
    "بايتست_بي_دي_دي_بارسيرس_جلب_بارسير": "pytest_bdd.parsers.get_parser",
    "بايتست_بي_دي_دي_بارسيرس_ري": "pytest_bdd.parsers.re",
    "بايتست_بي_دي_دي_بارسيرس_ري_بارس_ارجومينتس": "pytest_bdd.parsers.re.parse_arguments",
    "بايتست_بي_دي_دي_بارسيرس_ري_يس_ماتشينج": "pytest_bdd.parsers.re.is_matching",
    "بايتست_بي_دي_دي_بارسيرس_ستيب_بارسير": "pytest_bdd.parsers.StepParser",
    "بايتست_بي_دي_دي_بارسيرس_ستيب_بارسير_بارس_ارجومينتس": "pytest_bdd.parsers.StepParser.parse_arguments",
    "بايتست_بي_دي_دي_بارسيرس_ستيب_بارسير_يس_ماتشينج": "pytest_bdd.parsers.StepParser.is_matching",
    "بايتست_بي_دي_دي_بارسيرس_كفبارس": "pytest_bdd.parsers.cfparse",
    "بايتست_بي_دي_دي_بارسيرس_نص": "pytest_bdd.parsers.string",
    "بايتست_بي_دي_دي_بارسيرس_نص_بارس_ارجومينتس": "pytest_bdd.parsers.string.parse_arguments",
    "بايتست_بي_دي_دي_بارسيرس_نص_يس_ماتشينج": "pytest_bdd.parsers.string.is_matching",
    "بايتست_بي_دي_دي_بلوجين_أضف_بد_يني": "pytest_bdd.plugin.add_bdd_ini",
    "بايتست_بي_دي_دي_بلوجين_بيتيست_ادهوكس": "pytest_bdd.plugin.pytest_addhooks",
    "بايتست_بي_دي_دي_بلوجين_بيتيست_ادوبتيون": "pytest_bdd.plugin.pytest_addoption",
    "بايتست_بي_دي_دي_بلوجين_بيتيست_بد_ابلي_تاج": "pytest_bdd.plugin.pytest_bdd_apply_tag",
    "بايتست_بي_دي_دي_بلوجين_بيتيست_بد_بعد_ستيب": "pytest_bdd.plugin.pytest_bdd_after_step",
    "بايتست_بي_دي_دي_بلوجين_بيتيست_بد_ستيب_خطأ": "pytest_bdd.plugin.pytest_bdd_step_error",
    "بايتست_بي_دي_دي_بلوجين_بيتيست_بد_قبل_ستيب": "pytest_bdd.plugin.pytest_bdd_before_step",
    "بايتست_بي_دي_دي_بلوجين_بيتيست_بد_قبل_سيناريو": "pytest_bdd.plugin.pytest_bdd_before_scenario",
    "بايتست_بي_دي_دي_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_bdd.plugin.pytest_runtest_makereport",
    "بايتست_بي_دي_دي_بلوجين_بيتيست_كمدلين_مين": "pytest_bdd.plugin.pytest_cmdline_main",
    "بايتست_بي_دي_دي_بلوجين_بيتيست_كونفيجور": "pytest_bdd.plugin.pytest_configure",
    "بايتست_بي_دي_دي_بلوجين_بيتيست_ونكونفيجور": "pytest_bdd.plugin.pytest_unconfigure",
    "بايتست_بي_دي_دي_جينيراتيون_أضف_خيارات": "pytest_bdd.generation.add_options",
    "بايتست_بي_دي_دي_جينيراتيون_بارس_فيتور_فيليس": "pytest_bdd.generation.parse_feature_files",
    "بايتست_بي_دي_دي_جينيراتيون_برينت_ميسينج_كود": "pytest_bdd.generation.print_missing_code",
    "بايتست_بي_دي_دي_جينيراتيون_جمّع_ستيبس": "pytest_bdd.generation.group_steps",
    "بايتست_بي_دي_دي_جينيراتيون_جينيرات_كود": "pytest_bdd.generation.generate_code",
    "بايتست_بي_دي_دي_جينيراتيون_شو_ميسينج_كود": "pytest_bdd.generation.show_missing_code",
    "بايتست_بي_دي_دي_جينيراتيون_كمدلين_مين": "pytest_bdd.generation.cmdline_main",
    "بايتست_بي_دي_دي_ريبورتينج_بعد_ستيب": "pytest_bdd.reporting.after_step",
    "بايتست_بي_دي_دي_ريبورتينج_رول_قاموس": "pytest_bdd.reporting.RuleDict",
    "بايتست_بي_دي_دي_ريبورتينج_رونتيست_ماكيريبورت": "pytest_bdd.reporting.runtest_makereport",
    "بايتست_بي_دي_دي_ريبورتينج_ريبورت_كونتيكست": "pytest_bdd.reporting.ReportContext",
    "بايتست_بي_دي_دي_ريبورتينج_ستيب_خطأ": "pytest_bdd.reporting.step_error",
    "بايتست_بي_دي_دي_ريبورتينج_ستيب_ريبورت": "pytest_bdd.reporting.StepReport",
    "بايتست_بي_دي_دي_ريبورتينج_ستيب_ريبورت_سيرياليز": "pytest_bdd.reporting.StepReport.serialize",
    "بايتست_بي_دي_دي_ريبورتينج_ستيب_ريبورت_فيناليز": "pytest_bdd.reporting.StepReport.finalize",
    "بايتست_بي_دي_دي_ريبورتينج_ستيب_ريبورت_قاموس": "pytest_bdd.reporting.StepReportDict",
    "بايتست_بي_دي_دي_ريبورتينج_سيناريو_ريبورت": "pytest_bdd.reporting.ScenarioReport",
    "بايتست_بي_دي_دي_ريبورتينج_سيناريو_ريبورت_أضف_ستيب_ريبورت": "pytest_bdd.reporting.ScenarioReport.add_step_report",
    "بايتست_بي_دي_دي_ريبورتينج_سيناريو_ريبورت_سيرياليز": "pytest_bdd.reporting.ScenarioReport.serialize",
    "بايتست_بي_دي_دي_ريبورتينج_سيناريو_ريبورت_فيل": "pytest_bdd.reporting.ScenarioReport.fail",
    "بايتست_بي_دي_دي_ريبورتينج_سيناريو_ريبورت_قاموس": "pytest_bdd.reporting.ScenarioReportDict",
    "بايتست_بي_دي_دي_ريبورتينج_فيتور_قاموس": "pytest_bdd.reporting.FeatureDict",
    "بايتست_بي_دي_دي_ريبورتينج_قبل_ستيب": "pytest_bdd.reporting.before_step",
    "بايتست_بي_دي_دي_ريبورتينج_قبل_سيناريو": "pytest_bdd.reporting.before_scenario",
    "بايتست_بي_دي_دي_ستيبس_ثين": "pytest_bdd.steps.then",
    "بايتست_بي_دي_دي_ستيبس_جد_فريد_اسم": "pytest_bdd.steps.find_unique_name",
    "بايتست_بي_دي_دي_ستيبس_جلب_ستيب_فيكستور_اسم": "pytest_bdd.steps.get_step_fixture_name",
    "بايتست_بي_دي_دي_ستيبس_جيفين": "pytest_bdd.steps.given",
    "بايتست_بي_دي_دي_ستيبس_ستيب": "pytest_bdd.steps.step",
    "بايتست_بي_دي_دي_ستيبس_ستيب_اسم_بريفيكس": "pytest_bdd.steps.StepNamePrefix",
    "بايتست_بي_دي_دي_ستيبس_ستيب_فونكتيون_كونتيكست": "pytest_bdd.steps.StepFunctionContext",
    "بايتست_بي_دي_دي_ستيبس_وهين": "pytest_bdd.steps.when",
    "بايتست_بي_دي_دي_سكريبتس_برينت_جينيراتيد_كود": "pytest_bdd.scripts.print_generated_code",
    "بايتست_بي_دي_دي_سكريبتس_تشيك_يكسيستينس": "pytest_bdd.scripts.check_existense",
    "بايتست_بي_دي_دي_سكريبتس_ميجرات_تيستس": "pytest_bdd.scripts.migrate_tests",
    "بايتست_بي_دي_دي_سكريبتس_ميجرات_تيستس_ين_ملف": "pytest_bdd.scripts.migrate_tests_in_file",
    "بايتست_بي_دي_دي_سكريبتس_مين": "pytest_bdd.scripts.main",
    "بايتست_بي_دي_دي_غيركين_بارسير_باكجراوند": "pytest_bdd.gherkin_parser.Background",
    "بايتست_بي_دي_دي_غيركين_بارسير_باكجراوند_فروم_قاموس": "pytest_bdd.gherkin_parser.Background.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_بيانات_تابل": "pytest_bdd.gherkin_parser.DataTable",
    "بايتست_بي_دي_دي_غيركين_بارسير_بيانات_تابل_راو": "pytest_bdd.gherkin_parser.DataTable.raw",
    "بايتست_بي_دي_دي_غيركين_بارسير_بيانات_تابل_فروم_قاموس": "pytest_bdd.gherkin_parser.DataTable.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_تاج": "pytest_bdd.gherkin_parser.Tag",
    "بايتست_بي_دي_دي_غيركين_بارسير_تاج_فروم_قاموس": "pytest_bdd.gherkin_parser.Tag.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_تشيلد": "pytest_bdd.gherkin_parser.Child",
    "بايتست_بي_دي_دي_غيركين_بارسير_تشيلد_فروم_قاموس": "pytest_bdd.gherkin_parser.Child.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_جلب_غيركين_دوكومينت": "pytest_bdd.gherkin_parser.get_gherkin_document",
    "بايتست_بي_دي_دي_غيركين_بارسير_دوك_نص": "pytest_bdd.gherkin_parser.DocString",
    "بايتست_بي_دي_دي_غيركين_بارسير_دوك_نص_فروم_قاموس": "pytest_bdd.gherkin_parser.DocString.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_رو": "pytest_bdd.gherkin_parser.Row",
    "بايتست_بي_دي_دي_غيركين_بارسير_رو_فروم_قاموس": "pytest_bdd.gherkin_parser.Row.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_رول": "pytest_bdd.gherkin_parser.Rule",
    "بايتست_بي_دي_دي_غيركين_بارسير_رول_فروم_قاموس": "pytest_bdd.gherkin_parser.Rule.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_ستيب": "pytest_bdd.gherkin_parser.Step",
    "بايتست_بي_دي_دي_غيركين_بارسير_ستيب_فروم_قاموس": "pytest_bdd.gherkin_parser.Step.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_سيل": "pytest_bdd.gherkin_parser.Cell",
    "بايتست_بي_دي_دي_غيركين_بارسير_سيل_فروم_قاموس": "pytest_bdd.gherkin_parser.Cell.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_سيناريو": "pytest_bdd.gherkin_parser.Scenario",
    "بايتست_بي_دي_دي_غيركين_بارسير_سيناريو_فروم_قاموس": "pytest_bdd.gherkin_parser.Scenario.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_غيركين_دوكومينت": "pytest_bdd.gherkin_parser.GherkinDocument",
    "بايتست_بي_دي_دي_غيركين_بارسير_غيركين_دوكومينت_فروم_قاموس": "pytest_bdd.gherkin_parser.GherkinDocument.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_فيتور": "pytest_bdd.gherkin_parser.Feature",
    "بايتست_بي_دي_دي_غيركين_بارسير_فيتور_فروم_قاموس": "pytest_bdd.gherkin_parser.Feature.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_كومينت": "pytest_bdd.gherkin_parser.Comment",
    "بايتست_بي_دي_دي_غيركين_بارسير_كومينت_فروم_قاموس": "pytest_bdd.gherkin_parser.Comment.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_لوكاتيون": "pytest_bdd.gherkin_parser.Location",
    "بايتست_بي_دي_دي_غيركين_بارسير_لوكاتيون_فروم_قاموس": "pytest_bdd.gherkin_parser.Location.from_dict",
    "بايتست_بي_دي_دي_غيركين_بارسير_هاندل_غيركين_بارسير_خطأ": "pytest_bdd.gherkin_parser.handle_gherkin_parser_error",
    "بايتست_بي_دي_دي_غيركين_بارسير_يكسامبليس_تابل": "pytest_bdd.gherkin_parser.ExamplesTable",
    "بايتست_بي_دي_دي_غيركين_بارسير_يكسامبليس_تابل_فروم_قاموس": "pytest_bdd.gherkin_parser.ExamplesTable.from_dict",
    "بايتست_بي_دي_دي_غيركين_تيرمينال_ريبورتير_أضف_خيارات": "pytest_bdd.gherkin_terminal_reporter.add_options",
    "بايتست_بي_دي_دي_غيركين_تيرمينال_ريبورتير_غيركين_تيرمينال_ريبورتير": "pytest_bdd.gherkin_terminal_reporter.GherkinTerminalReporter",
    "بايتست_بي_دي_دي_غيركين_تيرمينال_ريبورتير_غيركين_تيرمينال_ريبورتير_بيتيست_رونتيست_لوجريبورت": "pytest_bdd.gherkin_terminal_reporter.GherkinTerminalReporter.pytest_runtest_logreport",
    "بايتست_بي_دي_دي_غيركين_تيرمينال_ريبورتير_كونفيجور": "pytest_bdd.gherkin_terminal_reporter.configure",
    "بايتست_بي_دي_دي_فيتور_جلب_فيتور": "pytest_bdd.feature.get_feature",
    "بايتست_بي_دي_دي_فيتور_جلب_فيتوريس": "pytest_bdd.feature.get_features",
    "بايتست_بي_دي_دي_كوكومبير_جسون_أضف_خيارات": "pytest_bdd.cucumber_json.add_options",
    "بايتست_بي_دي_دي_كوكومبير_جسون_تاج_يليمينت_قاموس": "pytest_bdd.cucumber_json.TagElementDict",
    "بايتست_بي_دي_دي_كوكومبير_جسون_ستيب_يليمينت_قاموس": "pytest_bdd.cucumber_json.StepElementDict",
    "بايتست_بي_دي_دي_كوكومبير_جسون_سجل_BDD_كوكومبير_JSON": "pytest_bdd.cucumber_json.LogBDDCucumberJSON",
    "بايتست_بي_دي_دي_كوكومبير_جسون_سجل_BDD_كوكومبير_JSON_بيتيست_تيرمينال_سوماري": "pytest_bdd.cucumber_json.LogBDDCucumberJSON.pytest_terminal_summary",
    "بايتست_بي_دي_دي_كوكومبير_جسون_سجل_BDD_كوكومبير_JSON_بيتيست_رونتيست_لوجريبورت": "pytest_bdd.cucumber_json.LogBDDCucumberJSON.pytest_runtest_logreport",
    "بايتست_بي_دي_دي_كوكومبير_جسون_سجل_BDD_كوكومبير_JSON_بيتيست_سيسيونستارت": "pytest_bdd.cucumber_json.LogBDDCucumberJSON.pytest_sessionstart",
    "بايتست_بي_دي_دي_كوكومبير_جسون_سجل_BDD_كوكومبير_JSON_بيتيست_سيسيونفينيش": "pytest_bdd.cucumber_json.LogBDDCucumberJSON.pytest_sessionfinish",
    "بايتست_بي_دي_دي_كوكومبير_جسون_سيناريو_يليمينت_قاموس": "pytest_bdd.cucumber_json.ScenarioElementDict",
    "بايتست_بي_دي_دي_كوكومبير_جسون_طابق_يليمينت_قاموس": "pytest_bdd.cucumber_json.MatchElementDict",
    "بايتست_بي_دي_دي_كوكومبير_جسون_فيتور_يليمينت_قاموس": "pytest_bdd.cucumber_json.FeatureElementDict",
    "بايتست_بي_دي_دي_كوكومبير_جسون_فيتوريس_قاموس": "pytest_bdd.cucumber_json.FeaturesDict",
    "بايتست_بي_دي_دي_كوكومبير_جسون_كونفيجور": "pytest_bdd.cucumber_json.configure",
    "بايتست_بي_دي_دي_كوكومبير_جسون_نتيجة_يليمينت_قاموس": "pytest_bdd.cucumber_json.ResultElementDict",
    "بايتست_بي_دي_دي_كوكومبير_جسون_ونكونفيجور": "pytest_bdd.cucumber_json.unconfigure",
    "بايتست_بي_دي_دي_كومبات_جلب_فيكستور_ناميس": "pytest_bdd.compat.get_fixture_names",
    "بايتست_بي_دي_دي_كومبات_جيتفيكستوريديفس": "pytest_bdd.compat.getfixturedefs",
    "بايتست_بي_دي_دي_كومبات_ينجيكت_تيمبوراري_فيكستوريديفس": "pytest_bdd.compat.inject_temporary_fixturedefs",
    "بايتست_بي_دي_دي_كومبات_ينجيكت_فيكستور": "pytest_bdd.compat.inject_fixture",
    "بايتست_بي_دي_دي_هوكس_بيتيست_بد_ابلي_تاج": "pytest_bdd.hooks.pytest_bdd_apply_tag",
    "بايتست_بي_دي_دي_هوكس_بيتيست_بد_بعد_ستيب": "pytest_bdd.hooks.pytest_bdd_after_step",
    "بايتست_بي_دي_دي_هوكس_بيتيست_بد_بعد_سيناريو": "pytest_bdd.hooks.pytest_bdd_after_scenario",
    "بايتست_بي_دي_دي_هوكس_بيتيست_بد_ستيب_خطأ": "pytest_bdd.hooks.pytest_bdd_step_error",
    "بايتست_بي_دي_دي_هوكس_بيتيست_بد_ستيب_فونك_لوكوب_خطأ": "pytest_bdd.hooks.pytest_bdd_step_func_lookup_error",
    "بايتست_بي_دي_دي_هوكس_بيتيست_بد_قبل_ستيب": "pytest_bdd.hooks.pytest_bdd_before_step",
    "بايتست_بي_دي_دي_هوكس_بيتيست_بد_قبل_ستيب_استدعاء": "pytest_bdd.hooks.pytest_bdd_before_step_call",
    "بايتست_بي_دي_دي_هوكس_بيتيست_بد_قبل_سيناريو": "pytest_bdd.hooks.pytest_bdd_before_scenario",
    "بايتست_بي_دي_دي_وتيلس_جلب_ريكويريد_ارجس": "pytest_bdd.utils.get_required_args",
    "بايتست_بي_دي_دي_وتيلس_جلب_كالير_مودول_لوكالس": "pytest_bdd.utils.get_caller_module_locals",
    "بايتست_بي_دي_دي_وتيلس_جلب_كالير_مودول_مسار": "pytest_bdd.utils.get_caller_module_path",
    "بايتست_بي_دي_دي_وتيلس_ريجيستري_جلب_ساف": "pytest_bdd.utils.registry_get_safe",
    "بايتست_بي_دي_دي_وتيلس_ضبط_افتراضي": "pytest_bdd.utils.setdefault",
    "بايتست_بي_دي_دي_وتيلس_فرّغ_وبج": "pytest_bdd.utils.dump_obj",
    "بايتست_بي_دي_دي_وتيلس_كوليكت_دومبيد_وبجيكتس": "pytest_bdd.utils.collect_dumped_objects",
    "بايتست_بي_دي_دي_وتيلس_يدينتيتي": "pytest_bdd.utils.identity",
    "بايتست_بي_دي_دي_يكسيبتيونس_باكجراوند_خطأ": "pytest_bdd.exceptions.BackgroundError",
    "بايتست_بي_دي_دي_يكسيبتيونس_توكين_خطأ": "pytest_bdd.exceptions.TokenError",
    "بايتست_بي_دي_دي_يكسيبتيونس_رول_خطأ": "pytest_bdd.exceptions.RuleError",
    "بايتست_بي_دي_دي_يكسيبتيونس_ستيب_خطأ": "pytest_bdd.exceptions.StepError",
    "بايتست_بي_دي_دي_يكسيبتيونس_ستيب_ديفينيتيون_نوت_فاوند_خطأ": "pytest_bdd.exceptions.StepDefinitionNotFoundError",
    "بايتست_بي_دي_دي_يكسيبتيونس_ستيب_يمبليمينتاتيون_خطأ": "pytest_bdd.exceptions.StepImplementationError",
    "بايتست_بي_دي_دي_يكسيبتيونس_سيناريو_خطأ": "pytest_bdd.exceptions.ScenarioError",
    "بايتست_بي_دي_دي_يكسيبتيونس_سيناريو_فاليداتيون_خطأ": "pytest_bdd.exceptions.ScenarioValidationError",
    "بايتست_بي_دي_دي_يكسيبتيونس_سيناريو_نوت_فاوند": "pytest_bdd.exceptions.ScenarioNotFound",
    "بايتست_بي_دي_دي_يكسيبتيونس_سيناريو_يس_مزخرف_فقط": "pytest_bdd.exceptions.ScenarioIsDecoratorOnly",
    "بايتست_بي_دي_دي_يكسيبتيونس_غيركين_بارس_خطأ": "pytest_bdd.exceptions.GherkinParseError",
    "بايتست_بي_دي_دي_يكسيبتيونس_فيتور_خطأ": "pytest_bdd.exceptions.FeatureError",
    "بايتست_بي_دي_دي_يكسيبتيونس_نو_سيناريوس_فاوند": "pytest_bdd.exceptions.NoScenariosFound",
}

PYTEST_BDD_CONSTS = {
    "بايتست_بي_دي_دي_أنواع_GIVEN": "pytest_bdd.types.GIVEN",
    "بايتست_بي_دي_دي_أنواع_THEN": "pytest_bdd.types.THEN",
    "بايتست_بي_دي_دي_أنواع_WHEN": "pytest_bdd.types.WHEN",
    "بايتست_بي_دي_دي_بلوجين_TYPE_تشيكينج": "pytest_bdd.plugin.TYPE_CHECKING",
    "بايتست_بي_دي_دي_جينيراتيون_TYPE_تشيكينج": "pytest_bdd.generation.TYPE_CHECKING",
    "بايتست_بي_دي_دي_ريبورتينج_TYPE_تشيكينج": "pytest_bdd.reporting.TYPE_CHECKING",
    "بايتست_بي_دي_دي_كوكومبير_جسون_TYPE_تشيكينج": "pytest_bdd.cucumber_json.TYPE_CHECKING",
    "بايتست_بي_دي_دي_وتيلس_TYPE_تشيكينج": "pytest_bdd.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_bdd', 'pytest_bdd.compat', 'pytest_bdd.cucumber_json', 'pytest_bdd.exceptions', 'pytest_bdd.feature', 'pytest_bdd.generation', 'pytest_bdd.gherkin_parser', 'pytest_bdd.gherkin_terminal_reporter', 'pytest_bdd.hooks', 'pytest_bdd.parser', 'pytest_bdd.parsers', 'pytest_bdd.plugin', 'pytest_bdd.reporting', 'pytest_bdd.scenario', 'pytest_bdd.scripts', 'pytest_bdd.steps', 'pytest_bdd.types', 'pytest_bdd.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_bdd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_BDD_HELP = [
    "# pytest_bdd - اختبارات BDD داخل pytest",
]

_PYTEST_BDD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_bdd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_BDD_CONSTS:
        return PYTEST_BDD_CONSTS[word]
    if word in PYTEST_BDD_FUNCS:
        return PYTEST_BDD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_BDD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_BDD_TOKEN.sub(_pytest_bdd_replace, text)
