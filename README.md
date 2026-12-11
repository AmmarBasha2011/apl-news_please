# مكتبة news_please للغة APL

مكتبة newsplease للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `newsplease`.

## التثبيت

```
عمار مكتبة تحميل news_please
```

أو من داخل مشروعك:

```apl
استورد newsplease
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `newsplease`، فلازم تكون متسطبة:

```
pip install news-please
```

## الكلمات اللي بتضيفها

**204 عنصراً عربياً** (الدوال: 200، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نيوسبليس_إعداد_جسون_إعداد` | `newsplease.config.JsonConfig` | دالة |
| `نيوسبليس_إعداد_جسون_إعداد_إعداد` | `newsplease.config.JsonConfig.config` | دالة |
| `نيوسبليس_إعداد_جسون_إعداد_جلب_سيت_وبجيكتس` | `newsplease.config.JsonConfig.get_site_objects` | دالة |
| `نيوسبليس_إعداد_جسون_إعداد_جلب_ورل_اري` | `newsplease.config.JsonConfig.get_url_array` | دالة |
| `نيوسبليس_إعداد_جسون_إعداد_حمّل_جسون` | `newsplease.config.JsonConfig.load_json` | دالة |
| `نيوسبليس_إعداد_جسون_إعداد_سيتوب` | `newsplease.config.JsonConfig.setup` | دالة |
| `نيوسبليس_إعداد_كراولير_إعداد` | `newsplease.config.CrawlerConfig` | دالة |
| `نيوسبليس_إعداد_كراولير_إعداد_إعداد` | `newsplease.config.CrawlerConfig.config` | دالة |
| `نيوسبليس_إعداد_كراولير_إعداد_جلب_سكرابي_خيارات` | `newsplease.config.CrawlerConfig.get_scrapy_options` | دالة |
| `نيوسبليس_إعداد_كراولير_إعداد_جلب_وركينج_مسار` | `newsplease.config.CrawlerConfig.get_working_path` | دالة |
| `نيوسبليس_إعداد_كراولير_إعداد_حمّل_إعداد` | `newsplease.config.CrawlerConfig.load_config` | دالة |
| `نيوسبليس_إعداد_كراولير_إعداد_خيار` | `newsplease.config.CrawlerConfig.option` | دالة |
| `نيوسبليس_إعداد_كراولير_إعداد_سيتوب` | `newsplease.config.CrawlerConfig.setup` | دالة |
| `نيوسبليس_إعداد_كراولير_إعداد_سيكتيون` | `newsplease.config.CrawlerConfig.section` | دالة |
| `نيوسبليس_إعداد_كراولير_إعداد_ضبط_سيكتيون` | `newsplease.config.CrawlerConfig.set_section` | دالة |
| `نيوسبليس_إعداد_كراولير_إعداد_هاندل_تسجيل` | `newsplease.config.CrawlerConfig.handle_logging` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_HTML_كود_هاندلينج` | `newsplease.pipeline.pipelines.HTMLCodeHandling` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_HTML_كود_هاندلينج_بروسيس_عنصر` | `newsplease.pipeline.pipelines.HTMLCodeHandling.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_RSS_كراول_كومبار` | `newsplease.pipeline.pipelines.RSSCrawlCompare` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_RSS_كراول_كومبار_أغلق_سبيدير` | `newsplease.pipeline.pipelines.RSSCrawlCompare.close_spider` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_RSS_كراول_كومبار_بروسيس_عنصر` | `newsplease.pipeline.pipelines.RSSCrawlCompare.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ارتيكل_ماستير_يكستراكتور` | `newsplease.pipeline.pipelines.ArticleMasterExtractor` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ارتيكل_ماستير_يكستراكتور_بروسيس_عنصر` | `newsplease.pipeline.pipelines.ArticleMasterExtractor.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_بانداس_ستوراج` | `newsplease.pipeline.pipelines.PandasStorage` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_بانداس_ستوراج_أغلق_سبيدير` | `newsplease.pipeline.pipelines.PandasStorage.close_spider` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_بانداس_ستوراج_بروسيس_عنصر` | `newsplease.pipeline.pipelines.PandasStorage.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_بوستجريسقل_ستوراج` | `newsplease.pipeline.pipelines.PostgresqlStorage` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_بوستجريسقل_ستوراج_أغلق_سبيدير` | `newsplease.pipeline.pipelines.PostgresqlStorage.close_spider` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_بوستجريسقل_ستوراج_بروسيس_عنصر` | `newsplease.pipeline.pipelines.PostgresqlStorage.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_تاريخ_صفّي` | `newsplease.pipeline.pipelines.DateFilter` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_تاريخ_صفّي_بروسيس_عنصر` | `newsplease.pipeline.pipelines.DateFilter.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_جسون_ملف_ستوراج` | `newsplease.pipeline.pipelines.JsonFileStorage` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_جسون_ملف_ستوراج_بروسيس_عنصر` | `newsplease.pipeline.pipelines.JsonFileStorage.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج` | `newsplease.pipeline.pipelines.RedisStorage` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_أغلق_سبيدير` | `newsplease.pipeline.pipelines.RedisStorage.close_spider` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_بروسيس_عنصر` | `newsplease.pipeline.pipelines.RedisStorage.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت` | `newsplease.pipeline.pipelines.RedisStorageClient` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت_بورج` | `newsplease.pipeline.pipelines.RedisStorageClient.purge` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت_جلب_كورينت_فيرسيون` | `newsplease.pipeline.pipelines.RedisStorageClient.get_current_version` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت_ساف_عنصر` | `newsplease.pipeline.pipelines.RedisStorageClient.save_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت_صارم_ريديس_يكسبيكتيد_بارامس` | `newsplease.pipeline.pipelines.RedisStorageClient.strict_redis_expected_params` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ريديس_ستوراج_كلينت_فروم_إعداد_بارسير` | `newsplease.pipeline.pipelines.RedisStorageClient.from_config_parser` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_كوليكتيونس` | `newsplease.pipeline.pipelines.Collections` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_مي_SQL_ستوراج` | `newsplease.pipeline.pipelines.MySQLStorage` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_مي_SQL_ستوراج_أغلق_سبيدير` | `newsplease.pipeline.pipelines.MySQLStorage.close_spider` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_مي_SQL_ستوراج_بروسيس_عنصر` | `newsplease.pipeline.pipelines.MySQLStorage.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_هتمل_ملف_ستوراج` | `newsplease.pipeline.pipelines.HtmlFileStorage` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_هتمل_ملف_ستوراج_بروسيس_عنصر` | `newsplease.pipeline.pipelines.HtmlFileStorage.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_يكستراكتيد_ينفورماتيون_ستوراج` | `newsplease.pipeline.pipelines.ExtractedInformationStorage` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_يكستراكتيد_ينفورماتيون_ستوراج_داتيسترينج_إلى_تاريخ` | `newsplease.pipeline.pipelines.ExtractedInformationStorage.datestring_to_date` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_يكستراكتيد_ينفورماتيون_ستوراج_كونفيرت_إلى_كلاس` | `newsplease.pipeline.pipelines.ExtractedInformationStorage.convert_to_class` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_يكستراكتيد_ينفورماتيون_ستوراج_يكستراكت_ريليفانت_معلومات` | `newsplease.pipeline.pipelines.ExtractedInformationStorage.extract_relevant_info` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_يكستراكتيد_ينفورماتيون_ستوراج_ينسور_نص` | `newsplease.pipeline.pipelines.ExtractedInformationStorage.ensure_str` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_يلاستيكسيرتش_ستوراج` | `newsplease.pipeline.pipelines.ElasticsearchStorage` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_يلاستيكسيرتش_ستوراج_بروسيس_عنصر` | `newsplease.pipeline.pipelines.ElasticsearchStorage.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ين_ميموري_ستوراج` | `newsplease.pipeline.pipelines.InMemoryStorage` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ين_ميموري_ستوراج_بروسيس_عنصر` | `newsplease.pipeline.pipelines.InMemoryStorage.process_item` | دالة |
| `نيوسبليس_بيبيلين_بيبيلينيس_ين_ميموري_ستوراج_جلب_ريسولتس` | `newsplease.pipeline.pipelines.InMemoryStorage.get_results` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_ارتيكل_كانديدات_ارتيكل_كانديدات` | `newsplease.pipeline.extractor.article_candidate.ArticleCandidate` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_ارتيكل_يكستراكتور_يكستراكتور` | `newsplease.pipeline.extractor.article_extractor.Extractor` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_ارتيكل_يكستراكتور_يكستراكتور_يكستراكت` | `newsplease.pipeline.extractor.article_extractor.Extractor.extract` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كلينير_كلينير` | `newsplease.pipeline.extractor.cleaner.Cleaner` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كلينير_كلينير_احذف_تاجس` | `newsplease.pipeline.extractor.cleaner.Cleaner.delete_tags` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كلينير_كلينير_احذف_وهيتيسباسيس` | `newsplease.pipeline.extractor.cleaner.Cleaner.delete_whitespaces` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كلينير_كلينير_دو_كلينينج` | `newsplease.pipeline.extractor.cleaner.Cleaner.do_cleaning` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كلينير_كلينير_كلين` | `newsplease.pipeline.extractor.cleaner.Cleaner.clean` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_اوثور_كومبارير_اوثور` | `newsplease.pipeline.extractor.comparer.comparer_author.ComparerAuthor` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_اوثور_كومبارير_اوثور_يكستراكت` | `newsplease.pipeline.extractor.comparer.comparer_author.ComparerAuthor.extract` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تاريخ_كومبارير_تاريخ` | `newsplease.pipeline.extractor.comparer.comparer_date.ComparerDate` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تاريخ_كومبارير_تاريخ_يكستراكت` | `newsplease.pipeline.extractor.comparer.comparer_date.ComparerDate.extract` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_توبيماج_كومبارير_توبيماج` | `newsplease.pipeline.extractor.comparer.comparer_topimage.ComparerTopimage` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_توبيماج_كومبارير_توبيماج_يكستراكت` | `newsplease.pipeline.extractor.comparer.comparer_topimage.ComparerTopimage.extract` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_توبيماج_كومبارير_توبيماج_يماج_ابساولت_مسار` | `newsplease.pipeline.extractor.comparer.comparer_topimage.ComparerTopimage.image_absoulte_path` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تيتل_كومبارير_تيتل` | `newsplease.pipeline.extractor.comparer.comparer_title.ComparerTitle` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تيتل_كومبارير_تيتل_تشوس_الأقصر_تيتل` | `newsplease.pipeline.extractor.comparer.comparer_title.ComparerTitle.choose_shortest_title` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تيتل_كومبارير_تيتل_جد_مطابقات` | `newsplease.pipeline.extractor.comparer.comparer_title.ComparerTitle.find_matches` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تيتل_كومبارير_تيتل_يكستراكت` | `newsplease.pipeline.extractor.comparer.comparer_title.ComparerTitle.extract` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_تيتل_كومبارير_تيتل_يكستراكت_طابق` | `newsplease.pipeline.extractor.comparer.comparer_title.ComparerTitle.extract_match` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_ديسكريبتيون_كومبارير_ديسكريبتيون` | `newsplease.pipeline.extractor.comparer.comparer_description.ComparerDescription` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_ديسكريبتيون_كومبارير_ديسكريبتيون_يكستراكت` | `newsplease.pipeline.extractor.comparer.comparer_description.ComparerDescription.extract` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_كومبارير` | `newsplease.pipeline.extractor.comparer.comparer.Comparer` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_كومبارير_كومبار` | `newsplease.pipeline.extractor.comparer.comparer.Comparer.compare` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_لانجواج_كومبارير_لانجواج` | `newsplease.pipeline.extractor.comparer.comparer_Language.ComparerLanguage` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_لانجواج_كومبارير_لانجواج_يكستراكت` | `newsplease.pipeline.extractor.comparer.comparer_Language.ComparerLanguage.extract` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_نص_كومبارير_نص` | `newsplease.pipeline.extractor.comparer.comparer_text.ComparerText` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_كومبارير_كومبارير_نص_كومبارير_نص_يكستراكت` | `newsplease.pipeline.extractor.comparer.comparer_text.ComparerText.extract` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_تاريخ_يكستراكتور_تاريخ_يكستراكتور` | `newsplease.pipeline.extractor.extractors.date_extractor.DateExtractor` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_تاريخ_يكستراكتور_تاريخ_يكستراكتور_بارس_تاريخ_نص` | `newsplease.pipeline.extractor.extractors.date_extractor.DateExtractor.parse_date_str` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_ريدابيليتي_يكستراكتور_ريدابيليتي_يكستراكتور` | `newsplease.pipeline.extractor.extractors.readability_extractor.ReadabilityExtractor` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_ريدابيليتي_يكستراكتور_ريدابيليتي_يكستراكتور_يكستراكت` | `newsplease.pipeline.extractor.extractors.readability_extractor.ReadabilityExtractor.extract` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_لانج_ديتيكت_يكستراكتور_لانج_يكستراكتور` | `newsplease.pipeline.extractor.extractors.lang_detect_extractor.LangExtractor` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_مجرد_يكستراكتور_مجرد_يكستراكتور` | `newsplease.pipeline.extractor.extractors.abstract_extractor.AbstractExtractor` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_مجرد_يكستراكتور_مجرد_يكستراكتور_يكستراكت` | `newsplease.pipeline.extractor.extractors.abstract_extractor.AbstractExtractor.extract` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_نيوسبابير_يكستراكتور_نو_يماجيس_نيوسبابير_يكستراكتور_نو_يماجيس` | `newsplease.pipeline.extractor.extractors.newspaper_extractor_no_images.NewspaperExtractorNoImages` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_نيوسبابير_يكستراكتور_نيوسبابير_يكستراكتور` | `newsplease.pipeline.extractor.extractors.newspaper_extractor.NewspaperExtractor` | دالة |
| `نيوسبليس_بيبيلين_يكستراكتور_يكستراكتورس_نيوسبابير_يكستراكتور_نيوسبابير_يكستراكتور_يكستراكت` | `newsplease.pipeline.extractor.extractors.newspaper_extractor.NewspaperExtractor.extract` | دالة |
| `نيوسبليس_سينجل_كراولير_بدء_بروسيس` | `newsplease.single_crawler.start_process` | دالة |
| `نيوسبليس_سينجل_كراولير_سينجل_كراولير` | `newsplease.single_crawler.SingleCrawler` | دالة |
| `نيوسبليس_سينجل_كراولير_سينجل_كراولير_إنشاء_اس_ليبراري` | `newsplease.single_crawler.SingleCrawler.create_as_library` | دالة |
| `نيوسبليس_سينجل_كراولير_سينجل_كراولير_احذف_جوبدير_يف_نوت_ريسوم` | `newsplease.single_crawler.SingleCrawler.remove_jobdir_if_not_resume` | دالة |
| `نيوسبليس_سينجل_كراولير_سينجل_كراولير_جلب_كراولير` | `newsplease.single_crawler.SingleCrawler.get_crawler` | دالة |
| `نيوسبليس_سينجل_كراولير_سينجل_كراولير_جلب_كراولير_كلاس` | `newsplease.single_crawler.SingleCrawler.get_crawler_class` | دالة |
| `نيوسبليس_سينجل_كراولير_سينجل_كراولير_حدّث_جوبدير` | `newsplease.single_crawler.SingleCrawler.update_jobdir` | دالة |
| `نيوسبليس_سينجل_كراولير_سينجل_كراولير_حمّل_كراولير` | `newsplease.single_crawler.SingleCrawler.load_crawler` | دالة |
| `نيوسبليس_كراولير_ريسبونس_ديكودير_ديتيكت_ينكودينج` | `newsplease.crawler.response_decoder.detect_encoding` | دالة |
| `نيوسبليس_كراولير_ريسبونس_ديكودير_ديكود_ريسبونس` | `newsplease.crawler.response_decoder.decode_response` | دالة |
| `نيوسبليس_كراولير_ريسبونس_ديكودير_يسوتف_8` | `newsplease.crawler.response_decoder.isutf8` | دالة |
| `نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير` | `newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler` | دالة |
| `نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير_ارتيكل_بارس` | `newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler.article_parse` | دالة |
| `نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير_بارس` | `newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler.parse` | دالة |
| `نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير_رس_بارس` | `newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler.rss_parse` | دالة |
| `نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير_سوبورتس_سيت` | `newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler.supports_site` | دالة |
| `نيوسبليس_كراولير_سبيديرس_جديلت_كراولير_جديلت_كراولير_فقط_يكستراكتس_ارتيكليس` | `newsplease.crawler.spiders.gdelt_crawler.GdeltCrawler.only_extracts_articles` | دالة |
| `نيوسبليس_كراولير_سبيديرس_دونلود_كراولير_دونلود` | `newsplease.crawler.spiders.download_crawler.Download` | دالة |
| `نيوسبليس_كراولير_سبيديرس_دونلود_كراولير_دونلود_بارس` | `newsplease.crawler.spiders.download_crawler.Download.parse` | دالة |
| `نيوسبليس_كراولير_سبيديرس_دونلود_كراولير_دونلود_سوبورتس_سيت` | `newsplease.crawler.spiders.download_crawler.Download.supports_site` | دالة |
| `نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير` | `newsplease.crawler.spiders.rss_crawler.RssCrawler` | دالة |
| `نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_ارتيكل_بارس` | `newsplease.crawler.spiders.rss_crawler.RssCrawler.article_parse` | دالة |
| `نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_بارس` | `newsplease.crawler.spiders.rss_crawler.RssCrawler.parse` | دالة |
| `نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_رس_بارس` | `newsplease.crawler.spiders.rss_crawler.RssCrawler.rss_parse` | دالة |
| `نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_سوبورتس_سيت` | `newsplease.crawler.spiders.rss_crawler.RssCrawler.supports_site` | دالة |
| `نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_فقط_يكستراكتس_ارتيكليس` | `newsplease.crawler.spiders.rss_crawler.RssCrawler.only_extracts_articles` | دالة |
| `نيوسبليس_كراولير_سبيديرس_رس_كراولير_رس_كراولير_يملك_ورلس_إلى_سكان` | `newsplease.crawler.spiders.rss_crawler.RssCrawler.has_urls_to_scan` | دالة |
| `نيوسبليس_كراولير_سبيديرس_ريكورسيف_سيتيماب_كراولير_ريكورسيف_سيتيماب_كراولير` | `newsplease.crawler.spiders.recursive_sitemap_crawler.RecursiveSitemapCrawler` | دالة |
| `نيوسبليس_كراولير_سبيديرس_ريكورسيف_سيتيماب_كراولير_ريكورسيف_سيتيماب_كراولير_بارس` | `newsplease.crawler.spiders.recursive_sitemap_crawler.RecursiveSitemapCrawler.parse` | دالة |
| `نيوسبليس_كراولير_سبيديرس_ريكورسيف_سيتيماب_كراولير_ريكورسيف_سيتيماب_كراولير_سوبورتس_سيت` | `newsplease.crawler.spiders.recursive_sitemap_crawler.RecursiveSitemapCrawler.supports_site` | دالة |
| `نيوسبليس_كراولير_سبيديرس_ريكورسيف_كراولير_ريكورسيف_كراولير` | `newsplease.crawler.spiders.recursive_crawler.RecursiveCrawler` | دالة |
| `نيوسبليس_كراولير_سبيديرس_ريكورسيف_كراولير_ريكورسيف_كراولير_بارس` | `newsplease.crawler.spiders.recursive_crawler.RecursiveCrawler.parse` | دالة |
| `نيوسبليس_كراولير_سبيديرس_ريكورسيف_كراولير_ريكورسيف_كراولير_سوبورتس_سيت` | `newsplease.crawler.spiders.recursive_crawler.RecursiveCrawler.supports_site` | دالة |
| `نيوسبليس_كراولير_سبيديرس_سيتيماب_كراولير_سيتيماب_كراولير` | `newsplease.crawler.spiders.sitemap_crawler.SitemapCrawler` | دالة |
| `نيوسبليس_كراولير_سبيديرس_سيتيماب_كراولير_سيتيماب_كراولير_بارس` | `newsplease.crawler.spiders.sitemap_crawler.SitemapCrawler.parse` | دالة |
| `نيوسبليس_كراولير_سبيديرس_سيتيماب_كراولير_سيتيماب_كراولير_سوبورتس_سيت` | `newsplease.crawler.spiders.sitemap_crawler.SitemapCrawler.supports_site` | دالة |
| `نيوسبليس_كراولير_سبيديرس_سيتيماب_كراولير_سيتيماب_كراولير_فقط_يكستراكتس_ارتيكليس` | `newsplease.crawler.spiders.sitemap_crawler.SitemapCrawler.only_extracts_articles` | دالة |
| `نيوسبليس_كراولير_سبيديرس_نيوسبليس_سبيدير_نيوسبليس_سبيدير` | `newsplease.crawler.spiders.newsplease_spider.NewspleaseSpider` | دالة |
| `نيوسبليس_كراولير_سبيديرس_نيوسبليس_سبيدير_نيوسبليس_سبيدير_سوبورتس_سيت` | `newsplease.crawler.spiders.newsplease_spider.NewspleaseSpider.supports_site` | دالة |
| `نيوسبليس_كراولير_سبيديرس_نيوسبليس_سبيدير_نيوسبليس_سبيدير_يملك_ورلس_إلى_سكان` | `newsplease.crawler.spiders.newsplease_spider.NewspleaseSpider.has_urls_to_scan` | دالة |
| `نيوسبليس_كراولير_سيمبل_كراولير_سيمبل_كراولير` | `newsplease.crawler.simple_crawler.SimpleCrawler` | دالة |
| `نيوسبليس_كراولير_سيمبل_كراولير_سيمبل_كراولير_فيتش_ورل` | `newsplease.crawler.simple_crawler.SimpleCrawler.fetch_url` | دالة |
| `نيوسبليس_كراولير_سيمبل_كراولير_سيمبل_كراولير_فيتش_ورلس` | `newsplease.crawler.simple_crawler.SimpleCrawler.fetch_urls` | دالة |
| `نيوسبليس_كراولير_عناصر_نيوسكراولير_عنصر` | `newsplease.crawler.items.NewscrawlerItem` | دالة |
| `نيوسبليس_كراولير_كومونكراول_كراولير_كراول_فروم_كومونكراول` | `newsplease.crawler.commoncrawl_crawler.crawl_from_commoncrawl` | دالة |
| `نيوسبليس_كراولير_كومونكراول_يكستراكتور_كومون_كراول_يكستراكتور` | `newsplease.crawler.commoncrawl_extractor.CommonCrawlExtractor` | دالة |
| `نيوسبليس_كراولير_كومونكراول_يكستراكتور_كومون_كراول_يكستراكتور_صفّي_ريكورد` | `newsplease.crawler.commoncrawl_extractor.CommonCrawlExtractor.filter_record` | دالة |
| `نيوسبليس_كراولير_كومونكراول_يكستراكتور_كومون_كراول_يكستراكتور_يكستراكت_فروم_كومونكراول` | `newsplease.crawler.commoncrawl_extractor.CommonCrawlExtractor.extract_from_commoncrawl` | دالة |
| `نيوسبليس_نيوس_ارتيكل_نيوس_ارتيكل` | `newsplease.NewsArticle.NewsArticle` | دالة |
| `نيوسبليس_نيوس_ارتيكل_نيوس_ارتيكل_جلب_سيرياليزابل_قاموس` | `newsplease.NewsArticle.NewsArticle.get_serializable_dict` | دالة |
| `نيوسبليس_نيوس_ارتيكل_نيوس_ارتيكل_جلب_قاموس` | `newsplease.NewsArticle.NewsArticle.get_dict` | دالة |
| `نيوسبليس_نيوس_بليس` | `newsplease.NewsPlease` | دالة |
| `نيوسبليس_نيوس_بليس_فروم_ملف` | `newsplease.NewsPlease.from_file` | دالة |
| `نيوسبليس_نيوس_بليس_فروم_هتمل` | `newsplease.NewsPlease.from_html` | دالة |
| `نيوسبليس_نيوس_بليس_فروم_وارك` | `newsplease.NewsPlease.from_warc` | دالة |
| `نيوسبليس_نيوس_بليس_فروم_ورل` | `newsplease.NewsPlease.from_url` | دالة |
| `نيوسبليس_نيوس_بليس_فروم_ورلس` | `newsplease.NewsPlease.from_urls` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_بارس_كراولير_بارس_كراولير` | `newsplease.helper_classes.parse_crawler.ParseCrawler` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_بارس_كراولير_بارس_كراولير_باس_إلى_بيبيلين` | `newsplease.helper_classes.parse_crawler.ParseCrawler.pass_to_pipeline` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_بارس_كراولير_بارس_كراولير_باس_إلى_بيبيلين_يف_ارتيكل` | `newsplease.helper_classes.parse_crawler.ParseCrawler.pass_to_pipeline_if_article` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_بارس_كراولير_بارس_كراولير_ريكورسيف_ريكويستس` | `newsplease.helper_classes.parse_crawler.ParseCrawler.recursive_requests` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_بارس_كراولير_بارس_كراولير_كونتينت_نوع` | `newsplease.helper_classes.parse_crawler.ParseCrawler.content_type` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير` | `newsplease.helper_classes.savepath_parser.SavepathParser` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_ألحق_مد_5_يف_تو_لونج` | `newsplease.helper_classes.savepath_parser.SavepathParser.append_md5_if_too_long` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_احذف_نوت_الويد_تشارس` | `newsplease.helper_classes.savepath_parser.SavepathParser.remove_not_allowed_chars` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_أساس_مسار` | `newsplease.helper_classes.savepath_parser.SavepathParser.get_base_path` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_أقصى_ورل_ملف_اسم_طول` | `newsplease.helper_classes.savepath_parser.SavepathParser.get_max_url_file_name_length` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_ابس_مسار` | `newsplease.helper_classes.savepath_parser.SavepathParser.get_abs_path` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_ابس_مسار_ستاتيك` | `newsplease.helper_classes.savepath_parser.SavepathParser.get_abs_path_static` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_سافيباث` | `newsplease.helper_classes.savepath_parser.SavepathParser.get_savepath` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_فورماتيد_ريلاتيف_مسار` | `newsplease.helper_classes.savepath_parser.SavepathParser.get_formatted_relative_path` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_جلب_فيلينام` | `newsplease.helper_classes.savepath_parser.SavepathParser.get_filename` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سافيباث_بارسير_سافيباث_بارسير_وقت_ريبلاسير` | `newsplease.helper_classes.savepath_parser.SavepathParser.time_replacer` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سوب_كلاسيس_هيوريستيكس_ماناجير_هيوريستيكس_ماناجير` | `newsplease.helper_classes.sub_classes.heuristics_manager.HeuristicsManager` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_سوب_كلاسيس_هيوريستيكس_ماناجير_هيوريستيكس_ماناجير_هل_ارتيكل` | `newsplease.helper_classes.sub_classes.heuristics_manager.HeuristicsManager.is_article` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_كلاس_لودير_كلاس_لودير` | `newsplease.helper_classes.class_loader.ClassLoader` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_كلاس_لودير_كلاس_لودير_فروم_نص` | `newsplease.helper_classes.class_loader.ClassLoader.from_string` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس` | `newsplease.helper_classes.heuristics.Heuristics` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_سيلف_لينكيد_هيدلينيس` | `newsplease.helper_classes.heuristics.Heuristics.self_linked_headlines` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_كراولير_يحتوي_فقط_ارتيكل_اليكيس` | `newsplease.helper_classes.heuristics.Heuristics.crawler_contains_only_article_alikes` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_لينكيد_هيدلينيس` | `newsplease.helper_classes.heuristics.Heuristics.linked_headlines` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_ميتا_يحتوي_ارتيكل_كيورد` | `newsplease.helper_classes.heuristics.Heuristics.meta_contains_article_keyword` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_مين_كونتينت_لينكيد_هيدلينيس` | `newsplease.helper_classes.heuristics.Heuristics.main_content_linked_headlines` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_هل_نوت_فروم_سوبدومين` | `newsplease.helper_classes.heuristics.Heuristics.is_not_from_subdomain` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_هيوريستيكس_هيوريستيكس_وج_نوع` | `newsplease.helper_classes.heuristics.Heuristics.og_type` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور` | `newsplease.helper_classes.url_extractor.UrlExtractor` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_تشيك_سيتيماب_ورلس` | `newsplease.helper_classes.url_extractor.UrlExtractor.check_sitemap_urls` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_الويد_دومين` | `newsplease.helper_classes.url_extractor.UrlExtractor.get_allowed_domain` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_بدء_ورل` | `newsplease.helper_classes.url_extractor.UrlExtractor.get_start_url` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_رس_ورل` | `newsplease.helper_classes.url_extractor.UrlExtractor.get_rss_url` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_روبوتس_ريسبونس` | `newsplease.helper_classes.url_extractor.UrlExtractor.get_robots_response` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_سوبدومين` | `newsplease.helper_classes.url_extractor.UrlExtractor.get_subdomain` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_سيتيماب_ورلس` | `newsplease.helper_classes.url_extractor.UrlExtractor.get_sitemap_urls` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_ورل_ديريكتوري_نص` | `newsplease.helper_classes.url_extractor.UrlExtractor.get_url_directory_string` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_جلب_ورل_ملف_اسم` | `newsplease.helper_classes.url_extractor.UrlExtractor.get_url_file_name` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_ريكويست_ورل` | `newsplease.helper_classes.url_extractor.UrlExtractor.request_url` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_سيتيماب_تشيك` | `newsplease.helper_classes.url_extractor.UrlExtractor.sitemap_check` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_فولو_ريديريكتس` | `newsplease.helper_classes.url_extractor.UrlExtractor.follow_redirects` | دالة |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_ورل_يكستراكتور_ورل_إلى_ريكويست_ويث_اجينت` | `newsplease.helper_classes.url_extractor.UrlExtractor.url_to_request_with_agent` | دالة |
| `نيوسبليس_هيلبير_هيلبير` | `newsplease.helper.Helper` | دالة |
| `نيوسبليس_يكسامبليس_كومونكراول_رد_نداء_عند_وارك_كومبليتيد` | `newsplease.examples.commoncrawl.callback_on_warc_completed` | دالة |
| `نيوسبليس_يكسامبليس_كومونكراول_عند_فاليد_ارتيكل_يكستراكتيد` | `newsplease.examples.commoncrawl.on_valid_article_extracted` | دالة |
| `نيوسبليس_يكسامبليس_كومونكراول_مين` | `newsplease.examples.commoncrawl.main` | دالة |
| `نيوسبليس_يمبتي_ريسبونس_خطأ` | `newsplease.EmptyResponseError` | دالة |
| `نيوسبليس_كراولير_سيمبل_كراولير_MAX_FILE_SIZE` | `newsplease.crawler.simple_crawler.MAX_FILE_SIZE` | ثابت |
| `نيوسبليس_كراولير_سيمبل_كراولير_MIN_FILE_SIZE` | `newsplease.crawler.simple_crawler.MIN_FILE_SIZE` | ثابت |
| `نيوسبليس_كراولير_سيمبل_كراولير_USER_AGENT` | `newsplease.crawler.simple_crawler.USER_AGENT` | ثابت |
| `نيوسبليس_هيلبير_كلاسيس_ورل_يكستراكتور_MAX_FILE_يكستينسيون_طول` | `newsplease.helper_classes.url_extractor.MAX_FILE_EXTENSION_LENGTH` | ثابت |
