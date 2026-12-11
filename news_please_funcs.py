"""مولّد تلقائياً — مكتبة news_please لـ APL.

مكتبة newsplease للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية newsplease، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEWS_PLEASE_FUNCS = {
    "نيوسبليس_إعداد_جسون_إعداد": "newsplease.config.JsonConfig",
    "نيوسبليس_إعداد_جسون_إعداد_إعداد": "newsplease.config.JsonConfig.config",
    "نيوسبليس_إعداد_جسون_إعداد_جلب_سيت_وبجيكتس": "newsplease.config.JsonConfig.get_site_objects",
    "نيوسبليس_إعداد_جسون_إعداد_جلب_ورل_اري": "newsplease.config.JsonConfig.get_url_array",
    "نيوسبليس_إعداد_جسون_إعداد_حمّل_جسون": "newsplease.config.JsonConfig.load_json",
    "نيوسبليس_إعداد_جسون_إعداد_سيتوب": "newsplease.config.JsonConfig.setup",
    "نيوسبليس_إعداد_كراولير_إعداد": "newsplease.config.CrawlerConfig",
    "نيوسبليس_إعداد_كراولير_إعداد_إعداد": "newsplease.config.CrawlerConfig.config",
    "نيوسبليس_إعداد_كراولير_إعداد_جلب_سكرابي_خيارات": "newsplease.config.CrawlerConfig.get_scrapy_options",
    "نيوسبليس_إعداد_كراولير_إعداد_جلب_وركينج_مسار": "newsplease.config.CrawlerConfig.get_working_path",
    "نيوسبليس_إعداد_كراولير_إعداد_حمّل_إعداد": "newsplease.config.CrawlerConfig.load_config",
    "نيوسبليس_إعداد_كراولير_إعداد_خيار": "newsplease.config.CrawlerConfig.option",
    "نيوسبليس_إعداد_كراولير_إعداد_سيتوب": "newsplease.config.CrawlerConfig.setup",
    "نيوسبليس_إعداد_كراولير_إعداد_سيكتيون": "newsplease.config.CrawlerConfig.section",
    "نيوسبليس_إعداد_كراولير_إعداد_ضبط_سيكتيون": "newsplease.config.CrawlerConfig.set_section",
    "نيوسبليس_إعداد_كراولير_إعداد_هاندل_تسجيل": "newsplease.config.CrawlerConfig.handle_logging",
    "نيوسبليس_بيبيلين_بيبيلينيس_HTML_كود_هاندلينج": "newsplease.pipeline.pipelines.HTMLCodeHandling",
    "نيوسبليس_بيبيلين_بيبيلينيس_HTML_كود_هاندلينج_بروسيس_عنصر": "newsplease.pipeline.pipelines.HTMLCodeHandling.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_RSS_كراول_كومبار": "newsplease.pipeline.pipelines.RSSCrawlCompare",
    "نيوسبليس_بيبيلين_بيبيلينيس_RSS_كراول_كومبار_أغلق_سبيدير": "newsplease.pipeline.pipelines.RSSCrawlCompare.close_spider",
    "نيوسبليس_بيبيلين_بيبيلينيس_RSS_كراول_كومبار_بروسيس_عنصر": "newsplease.pipeline.pipelines.RSSCrawlCompare.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_ارتيكل_ماستير_يكستراكتور": "newsplease.pipeline.pipelines.ArticleMasterExtractor",
    "نيوسبليس_بيبيلين_بيبيلينيس_ارتيكل_ماستير_يكستراكتور_بروسيس_عنصر": "newsplease.pipeline.pipelines.ArticleMasterExtractor.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_بانداس_ستوراج": "newsplease.pipeline.pipelines.PandasStorage",
    "نيوسبليس_بيبيلين_بيبيلينيس_بانداس_ستوراج_أغلق_سبيدير": "newsplease.pipeline.pipelines.PandasStorage.close_spider",
    "نيوسبليس_بيبيلين_بيبيلينيس_بانداس_ستوراج_بروسيس_عنصر": "newsplease.pipeline.pipelines.PandasStorage.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_بوستجريسقل_ستوراج": "newsplease.pipeline.pipelines.PostgresqlStorage",
    "نيوسبليس_بيبيلين_بيبيلينيس_بوستجريسقل_ستوراج_أغلق_سبيدير": "newsplease.pipeline.pipelines.PostgresqlStorage.close_spider",
    "نيوسبليس_بيبيلين_بيبيلينيس_بوستجريسقل_ستوراج_بروسيس_عنصر": "newsplease.pipeline.pipelines.PostgresqlStorage.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_تاريخ_صفّي": "newsplease.pipeline.pipelines.DateFilter",
    "نيوسبليس_بيبيلين_بيبيلينيس_تاريخ_صفّي_بروسيس_عنصر": "newsplease.pipeline.pipelines.DateFilter.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_جسون_ملف_ستوراج": "newsplease.pipeline.pipelines.JsonFileStorage",
    "نيوسبليس_بيبيلين_بيبيلينيس_جسون_ملف_ستوراج_بروسيس_عنصر": "newsplease.pipeline.pipelines.JsonFileStorage.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج": "newsplease.pipeline.pipelines.RedisStorage",
    "نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_أغلق_سبيدير": "newsplease.pipeline.pipelines.RedisStorage.close_spider",
    "نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_بروسيس_عنصر": "newsplease.pipeline.pipelines.RedisStorage.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت": "newsplease.pipeline.pipelines.RedisStorageClient",
    "نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت_بورج": "newsplease.pipeline.pipelines.RedisStorageClient.purge",
    "نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت_جلب_كورينت_فيرسيون": "newsplease.pipeline.pipelines.RedisStorageClient.get_current_version",
    "نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت_ساف_عنصر": "newsplease.pipeline.pipelines.RedisStorageClient.save_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت_صارم_ريديس_يكسبيكتيد_بارامس": "newsplease.pipeline.pipelines.RedisStorageClient.strict_redis_expected_params",
    "نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت_فروم_إعداد_بارسير": "newsplease.pipeline.pipelines.RedisStorageClient.from_config_parser",
    "نيوسبليس_بيبيلين_بيبيلينيس_كوليكتيونس": "newsplease.pipeline.pipelines.Collections",
    "نيوسبليس_بيبيلين_بيبيلينيس_مي_SQL_ستوراج": "newsplease.pipeline.pipelines.MySQLStorage",
    "نيوسبليس_بيبيلين_بيبيلينيس_مي_SQL_ستوراج_أغلق_سبيدير": "newsplease.pipeline.pipelines.MySQLStorage.close_spider",
    "نيوسبليس_بيبيلين_بيبيلينيس_مي_SQL_ستوراج_بروسيس_عنصر": "newsplease.pipeline.pipelines.MySQLStorage.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_هتمل_ملف_ستوراج": "newsplease.pipeline.pipelines.HtmlFileStorage",
    "نيوسبليس_بيبيلين_بيبيلينيس_هتمل_ملف_ستوراج_بروسيس_عنصر": "newsplease.pipeline.pipelines.HtmlFileStorage.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_يكستراكتيد_ينفورماتيون_ستوراج": "newsplease.pipeline.pipelines.ExtractedInformationStorage",
    "نيوسبليس_بيبيلين_بيبيلينيس_يكستراكتيد_ينفورماتيون_ستوراج_داتيسترينج_إلى_تاريخ": "newsplease.pipeline.pipelines.ExtractedInformationStorage.datestring_to_date",
    "نيوسبليس_بيبيلين_بيبيلينيس_يكستراكتيد_ينفورماتيون_ستوراج_كونفيرت_إلى_كلاس": "newsplease.pipeline.pipelines.ExtractedInformationStorage.convert_to_class",
    "نيوسبليس_بيبيلين_بيبيلينيس_يكستراكتيد_ينفورماتيون_ستوراج_يكستراكت_ريليفانت_معلومات": "newsplease.pipeline.pipelines.ExtractedInformationStorage.extract_relevant_info",
    "نيوسبليس_بيبيلين_بيبيلينيس_يكستراكتيد_ينفورماتيون_ستوراج_ينسور_نص": "newsplease.pipeline.pipelines.ExtractedInformationStorage.ensure_str",
    "نيوسبليس_بيبيلين_بيبيلينيس_يلاستيكسيرتش_ستوراج": "newsplease.pipeline.pipelines.ElasticsearchStorage",
    "نيوسبليس_بيبيلين_بيبيلينيس_يلاستيكسيرتش_ستوراج_بروسيس_عنصر": "newsplease.pipeline.pipelines.ElasticsearchStorage.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_ين_ميموري_ستوراج": "newsplease.pipeline.pipelines.InMemoryStorage",
    "نيوسبليس_بيبيلين_بيبيلينيس_ين_ميموري_ستوراج_بروسيس_عنصر": "newsplease.pipeline.pipelines.InMemoryStorage.process_item",
    "نيوسبليس_بيبيلين_بيبيلينيس_ين_ميموري_ستوراج_جلب_ريسولتس": "newsplease.pipeline.pipelines.InMemoryStorage.get_results",
    "نيوسبليس_بيبيلين_يكستراكتور_ارتيكل_كانديدات_ارتيكل_كانديدات": "newsplease.pipeline.extractor.article_candidate.ArticleCandidate",
    "نيوسبليس_بيبيلين_يكستراكتور_ارتيكل_يكستراكتور_يكستراكتور": "newsplease.pipeline.extractor.article_extractor.Extractor",
    "نيوسبليس_بيبيلين_يكستراكتور_ارتيكل_يكستراكتور_يكستراكتور_يكستراكت": "newsplease.pipeline.extractor.article_extractor.Extractor.extract",
    "نيوسبليس_بيبيلين_يكستراكتور_كلينير_كلينير": "newsplease.pipeline.extractor.cleaner.Cleaner",
    "نيوسبليس_بيبيلين_يكستراكتور_كلينير_كلينير_احذف_تاجس": "newsplease.pipeline.extractor.cleaner.Cleaner.delete_tags",
    "نيوسبليس_بيبيلين_يكستراكتور_كلينير_كلينير_احذف_وهيتيسباسيس": "newsplease.pipeline.extractor.cleaner.Cleaner.delete_whitespaces",
    "نيوسبليس_بيبيلين_يكستراكتور_كلينير_كلينير_دو_كلينينج": "newsplease.pipeline.extractor.cleaner.Cleaner.do_cleaning",
    "نيوسبليس_بيبيلين_يكستراكتور_كلينير_كلينير_كلين": "newsplease.pipeline.extractor.cleaner.Cleaner.clean",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_اوثور_كومبارير_اوثور": "newsplease.pipeline.extractor.comparer.comparer_author.ComparerAuthor",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_اوثور_كومبارير_اوثور_يكستراكت": "newsplease.pipeline.extractor.comparer.comparer_author.ComparerAuthor.extract",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تاريخ_كومبارير_تاريخ": "newsplease.pipeline.extractor.comparer.comparer_date.ComparerDate",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تاريخ_كومبارير_تاريخ_يكستراكت": "newsplease.pipeline.extractor.comparer.comparer_date.ComparerDate.extract",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_توبيماج_كومبارير_توبيماج": "newsplease.pipeline.extractor.comparer.comparer_topimage.ComparerTopimage",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_توبيماج_كومبارير_توبيماج_يكستراكت": "newsplease.pipeline.extractor.comparer.comparer_topimage.ComparerTopimage.extract",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_توبيماج_كومبارير_توبيماج_يماج_ابساولت_مسار": "newsplease.pipeline.extractor.comparer.comparer_topimage.ComparerTopimage.image_absoulte_path",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تيتل_كومبارير_تيتل": "newsplease.pipeline.extractor.comparer.comparer_title.ComparerTitle",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تيتل_كومبارير_تيتل_تشوس_الأقصر_تيتل": "newsplease.pipeline.extractor.comparer.comparer_title.ComparerTitle.choose_shortest_title",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تيتل_كومبارير_تيتل_جد_مطابقات": "newsplease.pipeline.extractor.comparer.comparer_title.ComparerTitle.find_matches",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تيتل_كومبارير_تيتل_يكستراكت": "newsplease.pipeline.extractor.comparer.comparer_title.ComparerTitle.extract",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تيتل_كومبارير_تيتل_يكستراكت_طابق": "newsplease.pipeline.extractor.comparer.comparer_title.ComparerTitle.extract_match",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_ديسكريبتيون_كومبارير_ديسكريبتيون": "newsplease.pipeline.extractor.comparer.comparer_description.ComparerDescription",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_ديسكريبتيون_كومبارير_ديسكريبتيون_يكستراكت": "newsplease.pipeline.extractor.comparer.comparer_description.ComparerDescription.extract",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_كومبارير": "newsplease.pipeline.extractor.comparer.comparer.Comparer",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_كومبارير_كومبار": "newsplease.pipeline.extractor.comparer.comparer.Comparer.compare",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_لانجواج_كومبارير_لانجواج": "newsplease.pipeline.extractor.comparer.comparer_Language.ComparerLanguage",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_لانجواج_كومبارير_لانجواج_يكستراكت": "newsplease.pipeline.extractor.comparer.comparer_Language.ComparerLanguage.extract",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_نص_كومبارير_نص": "newsplease.pipeline.extractor.comparer.comparer_text.ComparerText",
    "نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_نص_كومبارير_نص_يكستراكت": "newsplease.pipeline.extractor.comparer.comparer_text.ComparerText.extract",
    "نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_تاريخ_يكستراكتور_تاريخ_يكستراكتور": "newsplease.pipeline.extractor.extractors.date_extractor.DateExtractor",
    "نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_تاريخ_يكستراكتور_تاريخ_يكستراكتور_بارس_تاريخ_نص": "newsplease.pipeline.extractor.extractors.date_extractor.DateExtractor.parse_date_str",
    "نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_ريدابيليتي_يكستراكتور_ريدابيليتي_يكستراكتور": "newsplease.pipeline.extractor.extractors.readability_extractor.ReadabilityExtractor",
    "نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_ريدابيليتي_يكستراكتور_ريدابيليتي_يكستراكتور_يكستراكت": "newsplease.pipeline.extractor.extractors.readability_extractor.ReadabilityExtractor.extract",
    "نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_لانج_ديتيكت_يكستراكتور_لانج_يكستراكتور": "newsplease.pipeline.extractor.extractors.lang_detect_extractor.LangExtractor",
    "نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_مجرد_يكستراكتور_مجرد_يكستراكتور": "newsplease.pipeline.extractor.extractors.abstract_extractor.AbstractExtractor",
    "نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_مجرد_يكستراكتور_مجرد_يكستراكتور_يكستراكت": "newsplease.pipeline.extractor.extractors.abstract_extractor.AbstractExtractor.extract",
    "نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_نيوسبابير_يكستراكتور_نو_يماجيس_نيوسبابير_يكستراكتور_نو_يماجيس": "newsplease.pipeline.extractor.extractors.newspaper_extractor_no_images.NewspaperExtractorNoImages",
    "نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_نيوسبابير_يكستراكتور_نيوسبابير_يكستراكتور": "newsplease.pipeline.extractor.extractors.newspaper_extractor.NewspaperExtractor",
    "نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_نيوسبابير_يكستراكتور_نيوسبابير_يكستراكتور_يكستراكت": "newsplease.pipeline.extractor.extractors.newspaper_extractor.NewspaperExtractor.extract",
    "نيوسبليس_سينجل_كراولير_بدء_بروسيس": "newsplease.single_crawler.start_process",
    "نيوسبليس_سينجل_كراولير_سينجل_كراولير": "newsplease.single_crawler.SingleCrawler",
    "نيوسبليس_سينجل_كراولير_سينجل_كراولير_إنشاء_اس_ليبراري": "newsplease.single_crawler.SingleCrawler.create_as_library",
    "نيوسبليس_سينجل_كراولير_سينجل_كراولير_احذف_جوبدير_يف_نوت_ريسوم": "newsplease.single_crawler.SingleCrawler.remove_jobdir_if_not_resume",
    "نيوسبليس_سينجل_كراولير_سينجل_كراولير_جلب_كراولير": "newsplease.single_crawler.SingleCrawler.get_crawler",
    "نيوسبليس_سينجل_كراولير_سينجل_كراولير_جلب_كراولير_كلاس": "newsplease.single_crawler.SingleCrawler.get_crawler_class",
    "نيوسبليس_سينجل_كراولير_سينجل_كراولير_حدّث_جوبدير": "newsplease.single_crawler.SingleCrawler.update_jobdir",
    "نيوسبليس_سينجل_كراولير_سينجل_كراولير_حمّل_كراولير": "newsplease.single_crawler.SingleCrawler.load_crawler",
    "نيوسبليس_كراولير_ريسبونس_ديكودير_ديتيكت_ينكودينج": "newsplease.crawler.response_decoder.detect_encoding",
    "نيوسبليس_كراولير_ريسبونس_ديكودير_ديكود_ريسبونس": "newsplease.crawler.response_decoder.decode_response",
    "نيوسبليس_كراولير_ريسبونس_ديكودير_يسوتف_8": "newsplease.crawler.response_decoder.isutf8",
    "نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير": "newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler",
    "نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير_ارتيكل_بارس": "newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler.article_parse",
    "نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير_بارس": "newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler.parse",
    "نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير_رس_بارس": "newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler.rss_parse",
    "نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير_سوبورتس_سيت": "newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler.supports_site",
    "نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير_فقط_يكستراكتس_ارتيكليس": "newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler.only_extracts_articles",
    "نيوسبليس_كراولير_سبيديرس_دونلود_كراولير_دونلود": "newsplease.crawler.spiders.download_crawler.Download",
    "نيوسبليس_كراولير_سبيديرس_دونلود_كراولير_دونلود_بارس": "newsplease.crawler.spiders.download_crawler.Download.parse",
    "نيوسبليس_كراولير_سبيديرس_دونلود_كراولير_دونلود_سوبورتس_سيت": "newsplease.crawler.spiders.download_crawler.Download.supports_site",
    "نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير": "newsplease.crawler.spiders.rss_crawler.RssCrawler",
    "نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_ارتيكل_بارس": "newsplease.crawler.spiders.rss_crawler.RssCrawler.article_parse",
    "نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_بارس": "newsplease.crawler.spiders.rss_crawler.RssCrawler.parse",
    "نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_رس_بارس": "newsplease.crawler.spiders.rss_crawler.RssCrawler.rss_parse",
    "نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_سوبورتس_سيت": "newsplease.crawler.spiders.rss_crawler.RssCrawler.supports_site",
    "نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_فقط_يكستراكتس_ارتيكليس": "newsplease.crawler.spiders.rss_crawler.RssCrawler.only_extracts_articles",
    "نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_يملك_ورلس_إلى_سكان": "newsplease.crawler.spiders.rss_crawler.RssCrawler.has_urls_to_scan",
    "نيوسبليس_كراولير_سبيديرس_ريكورسيف_سيتيماب_كراولير_ريكورسيف_سيتيماب_كراولير": "newsplease.crawler.spiders.recursive_sitemap_crawler.RecursiveSitemapCrawler",
    "نيوسبليس_كراولير_سبيديرس_ريكورسيف_سيتيماب_كراولير_ريكورسيف_سيتيماب_كراولير_بارس": "newsplease.crawler.spiders.recursive_sitemap_crawler.RecursiveSitemapCrawler.parse",
    "نيوسبليس_كراولير_سبيديرس_ريكورسيف_سيتيماب_كراولير_ريكورسيف_سيتيماب_كراولير_سوبورتس_سيت": "newsplease.crawler.spiders.recursive_sitemap_crawler.RecursiveSitemapCrawler.supports_site",
    "نيوسبليس_كراولير_سبيديرس_ريكورسيف_كراولير_ريكورسيف_كراولير": "newsplease.crawler.spiders.recursive_crawler.RecursiveCrawler",
    "نيوسبليس_كراولير_سبيديرس_ريكورسيف_كراولير_ريكورسيف_كراولير_بارس": "newsplease.crawler.spiders.recursive_crawler.RecursiveCrawler.parse",
    "نيوسبليس_كراولير_سبيديرس_ريكورسيف_كراولير_ريكورسيف_كراولير_سوبورتس_سيت": "newsplease.crawler.spiders.recursive_crawler.RecursiveCrawler.supports_site",
    "نيوسبليس_كراولير_سبيديرس_سيتيماب_كراولير_سيتيماب_كراولير": "newsplease.crawler.spiders.sitemap_crawler.SitemapCrawler",
    "نيوسبليس_كراولير_سبيديرس_سيتيماب_كراولير_سيتيماب_كراولير_بارس": "newsplease.crawler.spiders.sitemap_crawler.SitemapCrawler.parse",
    "نيوسبليس_كراولير_سبيديرس_سيتيماب_كراولير_سيتيماب_كراولير_سوبورتس_سيت": "newsplease.crawler.spiders.sitemap_crawler.SitemapCrawler.supports_site",
    "نيوسبليس_كراولير_سبيديرس_سيتيماب_كراولير_سيتيماب_كراولير_فقط_يكستراكتس_ارتيكليس": "newsplease.crawler.spiders.sitemap_crawler.SitemapCrawler.only_extracts_articles",
    "نيوسبليس_كراولير_سبيديرس_نيوسبليس_سبيدير_نيوسبليس_سبيدير": "newsplease.crawler.spiders.newsplease_spider.NewspleaseSpider",
    "نيوسبليس_كراولير_سبيديرس_نيوسبليس_سبيدير_نيوسبليس_سبيدير_سوبورتس_سيت": "newsplease.crawler.spiders.newsplease_spider.NewspleaseSpider.supports_site",
    "نيوسبليس_كراولير_سبيديرس_نيوسبليس_سبيدير_نيوسبليس_سبيدير_يملك_ورلس_إلى_سكان": "newsplease.crawler.spiders.newsplease_spider.NewspleaseSpider.has_urls_to_scan",
    "نيوسبليس_كراولير_سيمبل_كراولير_سيمبل_كراولير": "newsplease.crawler.simple_crawler.SimpleCrawler",
    "نيوسبليس_كراولير_سيمبل_كراولير_سيمبل_كراولير_فيتش_ورل": "newsplease.crawler.simple_crawler.SimpleCrawler.fetch_url",
    "نيوسبليس_كراولير_سيمبل_كراولير_سيمبل_كراولير_فيتش_ورلس": "newsplease.crawler.simple_crawler.SimpleCrawler.fetch_urls",
    "نيوسبليس_كراولير_عناصر_نيوسكراولير_عنصر": "newsplease.crawler.items.NewscrawlerItem",
    "نيوسبليس_كراولير_كومونكراول_كراولير_كراول_فروم_كومونكراول": "newsplease.crawler.commoncrawl_crawler.crawl_from_commoncrawl",
    "نيوسبليس_كراولير_كومونكراول_يكستراكتور_كومون_كراول_يكستراكتور": "newsplease.crawler.commoncrawl_extractor.CommonCrawlExtractor",
    "نيوسبليس_كراولير_كومونكراول_يكستراكتور_كومون_كراول_يكستراكتور_صفّي_ريكورد": "newsplease.crawler.commoncrawl_extractor.CommonCrawlExtractor.filter_record",
    "نيوسبليس_كراولير_كومونكراول_يكستراكتور_كومون_كراول_يكستراكتور_يكستراكت_فروم_كومونكراول": "newsplease.crawler.commoncrawl_extractor.CommonCrawlExtractor.extract_from_commoncrawl",
    "نيوسبليس_نيوس_ارتيكل_نيوس_ارتيكل": "newsplease.NewsArticle.NewsArticle",
    "نيوسبليس_نيوس_ارتيكل_نيوس_ارتيكل_جلب_سيرياليزابل_قاموس": "newsplease.NewsArticle.NewsArticle.get_serializable_dict",
    "نيوسبليس_نيوس_ارتيكل_نيوس_ارتيكل_جلب_قاموس": "newsplease.NewsArticle.NewsArticle.get_dict",
    "نيوسبليس_نيوس_بليس": "newsplease.NewsPlease",
    "نيوسبليس_نيوس_بليس_فروم_ملف": "newsplease.NewsPlease.from_file",
    "نيوسبليس_نيوس_بليس_فروم_هتمل": "newsplease.NewsPlease.from_html",
    "نيوسبليس_نيوس_بليس_فروم_وارك": "newsplease.NewsPlease.from_warc",
    "نيوسبليس_نيوس_بليس_فروم_ورل": "newsplease.NewsPlease.from_url",
    "نيوسبليس_نيوس_بليس_فروم_ورلس": "newsplease.NewsPlease.from_urls",
    "نيوسبليس_هيلبير_كلاسيس_بارس_كراولير_بارس_كراولير": "newsplease.helper_classes.parse_crawler.ParseCrawler",
    "نيوسبليس_هيلبير_كلاسيس_بارس_كراولير_بارس_كراولير_باس_إلى_بيبيلين": "newsplease.helper_classes.parse_crawler.ParseCrawler.pass_to_pipeline",
    "نيوسبليس_هيلبير_كلاسيس_بارس_كراولير_بارس_كراولير_باس_إلى_بيبيلين_يف_ارتيكل": "newsplease.helper_classes.parse_crawler.ParseCrawler.pass_to_pipeline_if_article",
    "نيوسبليس_هيلبير_كلاسيس_بارس_كراولير_بارس_كراولير_ريكورسيف_ريكويستس": "newsplease.helper_classes.parse_crawler.ParseCrawler.recursive_requests",
    "نيوسبليس_هيلبير_كلاسيس_بارس_كراولير_بارس_كراولير_كونتينت_نوع": "newsplease.helper_classes.parse_crawler.ParseCrawler.content_type",
    "نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير": "newsplease.helper_classes.savepath_parser.SavepathParser",
    "نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_ألحق_مد_5_يف_تو_لونج": "newsplease.helper_classes.savepath_parser.SavepathParser.append_md5_if_too_long",
    "نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_احذف_نوت_الويد_تشارس": "newsplease.helper_classes.savepath_parser.SavepathParser.remove_not_allowed_chars",
    "نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_أساس_مسار": "newsplease.helper_classes.savepath_parser.SavepathParser.get_base_path",
    "نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_أقصى_ورل_ملف_اسم_طول": "newsplease.helper_classes.savepath_parser.SavepathParser.get_max_url_file_name_length",
    "نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_ابس_مسار": "newsplease.helper_classes.savepath_parser.SavepathParser.get_abs_path",
    "نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_ابس_مسار_ستاتيك": "newsplease.helper_classes.savepath_parser.SavepathParser.get_abs_path_static",
    "نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_سافيباث": "newsplease.helper_classes.savepath_parser.SavepathParser.get_savepath",
    "نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_فورماتيد_ريلاتيف_مسار": "newsplease.helper_classes.savepath_parser.SavepathParser.get_formatted_relative_path",
    "نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_فيلينام": "newsplease.helper_classes.savepath_parser.SavepathParser.get_filename",
    "نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_وقت_ريبلاسير": "newsplease.helper_classes.savepath_parser.SavepathParser.time_replacer",
    "نيوسبليس_هيلبير_كلاسيس_سوب_كلاسيس_هيوريستيكس_ماناجير_هيوريستيكس_ماناجير": "newsplease.helper_classes.sub_classes.heuristics_manager.HeuristicsManager",
    "نيوسبليس_هيلبير_كلاسيس_سوب_كلاسيس_هيوريستيكس_ماناجير_هيوريستيكس_ماناجير_هل_ارتيكل": "newsplease.helper_classes.sub_classes.heuristics_manager.HeuristicsManager.is_article",
    "نيوسبليس_هيلبير_كلاسيس_كلاس_لودير_كلاس_لودير": "newsplease.helper_classes.class_loader.ClassLoader",
    "نيوسبليس_هيلبير_كلاسيس_كلاس_لودير_كلاس_لودير_فروم_نص": "newsplease.helper_classes.class_loader.ClassLoader.from_string",
    "نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس": "newsplease.helper_classes.heuristics.Heuristics",
    "نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_سيلف_لينكيد_هيدلينيس": "newsplease.helper_classes.heuristics.Heuristics.self_linked_headlines",
    "نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_كراولير_يحتوي_فقط_ارتيكل_اليكيس": "newsplease.helper_classes.heuristics.Heuristics.crawler_contains_only_article_alikes",
    "نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_لينكيد_هيدلينيس": "newsplease.helper_classes.heuristics.Heuristics.linked_headlines",
    "نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_ميتا_يحتوي_ارتيكل_كيورد": "newsplease.helper_classes.heuristics.Heuristics.meta_contains_article_keyword",
    "نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_مين_كونتينت_لينكيد_هيدلينيس": "newsplease.helper_classes.heuristics.Heuristics.main_content_linked_headlines",
    "نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_هل_نوت_فروم_سوبدومين": "newsplease.helper_classes.heuristics.Heuristics.is_not_from_subdomain",
    "نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_وج_نوع": "newsplease.helper_classes.heuristics.Heuristics.og_type",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور": "newsplease.helper_classes.url_extractor.UrlExtractor",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_تشيك_سيتيماب_ورلس": "newsplease.helper_classes.url_extractor.UrlExtractor.check_sitemap_urls",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_الويد_دومين": "newsplease.helper_classes.url_extractor.UrlExtractor.get_allowed_domain",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_بدء_ورل": "newsplease.helper_classes.url_extractor.UrlExtractor.get_start_url",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_رس_ورل": "newsplease.helper_classes.url_extractor.UrlExtractor.get_rss_url",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_روبوتس_ريسبونس": "newsplease.helper_classes.url_extractor.UrlExtractor.get_robots_response",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_سوبدومين": "newsplease.helper_classes.url_extractor.UrlExtractor.get_subdomain",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_سيتيماب_ورلس": "newsplease.helper_classes.url_extractor.UrlExtractor.get_sitemap_urls",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_ورل_ديريكتوري_نص": "newsplease.helper_classes.url_extractor.UrlExtractor.get_url_directory_string",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_ورل_ملف_اسم": "newsplease.helper_classes.url_extractor.UrlExtractor.get_url_file_name",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_ريكويست_ورل": "newsplease.helper_classes.url_extractor.UrlExtractor.request_url",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_سيتيماب_تشيك": "newsplease.helper_classes.url_extractor.UrlExtractor.sitemap_check",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_فولو_ريديريكتس": "newsplease.helper_classes.url_extractor.UrlExtractor.follow_redirects",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_ورل_إلى_ريكويست_ويث_اجينت": "newsplease.helper_classes.url_extractor.UrlExtractor.url_to_request_with_agent",
    "نيوسبليس_هيلبير_هيلبير": "newsplease.helper.Helper",
    "نيوسبليس_يكسامبليس_كومونكراول_رد_نداء_عند_وارك_كومبليتيد": "newsplease.examples.commoncrawl.callback_on_warc_completed",
    "نيوسبليس_يكسامبليس_كومونكراول_عند_فاليد_ارتيكل_يكستراكتيد": "newsplease.examples.commoncrawl.on_valid_article_extracted",
    "نيوسبليس_يكسامبليس_كومونكراول_مين": "newsplease.examples.commoncrawl.main",
    "نيوسبليس_يمبتي_ريسبونس_خطأ": "newsplease.EmptyResponseError",
}

NEWS_PLEASE_CONSTS = {
    "نيوسبليس_كراولير_سيمبل_كراولير_MAX_FILE_SIZE": "newsplease.crawler.simple_crawler.MAX_FILE_SIZE",
    "نيوسبليس_كراولير_سيمبل_كراولير_MIN_FILE_SIZE": "newsplease.crawler.simple_crawler.MIN_FILE_SIZE",
    "نيوسبليس_كراولير_سيمبل_كراولير_USER_AGENT": "newsplease.crawler.simple_crawler.USER_AGENT",
    "نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_MAX_FILE_يكستينسيون_طول": "newsplease.helper_classes.url_extractor.MAX_FILE_EXTENSION_LENGTH",
}

IMPORT_MODULES = ['newsplease', 'newsplease.NewsArticle', 'newsplease.config', 'newsplease.crawler.commoncrawl_crawler', 'newsplease.crawler.commoncrawl_extractor', 'newsplease.crawler.items', 'newsplease.crawler.response_decoder', 'newsplease.crawler.simple_crawler', 'newsplease.crawler.spiders.download_crawler', 'newsplease.crawler.spiders.gdelt_crawler', 'newsplease.crawler.spiders.newsplease_spider', 'newsplease.crawler.spiders.recursive_crawler', 'newsplease.crawler.spiders.recursive_sitemap_crawler', 'newsplease.crawler.spiders.rss_crawler', 'newsplease.crawler.spiders.sitemap_crawler', 'newsplease.examples.commoncrawl', 'newsplease.helper', 'newsplease.helper_classes.class_loader', 'newsplease.helper_classes.heuristics', 'newsplease.helper_classes.parse_crawler', 'newsplease.helper_classes.savepath_parser', 'newsplease.helper_classes.sub_classes.heuristics_manager', 'newsplease.helper_classes.url_extractor', 'newsplease.pipeline.extractor.article_candidate', 'newsplease.pipeline.extractor.article_extractor', 'newsplease.pipeline.extractor.cleaner', 'newsplease.pipeline.extractor.comparer.comparer', 'newsplease.pipeline.extractor.comparer.comparer_Language', 'newsplease.pipeline.extractor.comparer.comparer_author', 'newsplease.pipeline.extractor.comparer.comparer_date', 'newsplease.pipeline.extractor.comparer.comparer_description', 'newsplease.pipeline.extractor.comparer.comparer_text', 'newsplease.pipeline.extractor.comparer.comparer_title', 'newsplease.pipeline.extractor.comparer.comparer_topimage', 'newsplease.pipeline.extractor.extractors.abstract_extractor', 'newsplease.pipeline.extractor.extractors.date_extractor', 'newsplease.pipeline.extractor.extractors.lang_detect_extractor', 'newsplease.pipeline.extractor.extractors.newspaper_extractor', 'newsplease.pipeline.extractor.extractors.newspaper_extractor_no_images', 'newsplease.pipeline.extractor.extractors.readability_extractor', 'newsplease.pipeline.pipelines', 'newsplease.single_crawler']
IMPORT_CHECK = r"(?<![\w.])(?:newsplease)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEWS_PLEASE_HELP = [
    "# news_please - مكتبة newsplease للغة APL",
]

_NEWS_PLEASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _news_please_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEWS_PLEASE_CONSTS:
        return NEWS_PLEASE_CONSTS[word]
    if word in NEWS_PLEASE_FUNCS:
        return NEWS_PLEASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEWS_PLEASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEWS_PLEASE_TOKEN.sub(_news_please_replace, text)
