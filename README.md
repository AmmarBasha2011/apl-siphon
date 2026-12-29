Last updated: 2026-12-02

# مكتبة siphon للغة APL

بيانات THREDDS. كلمات عربية للغة APL تلف حزمة Python الحقيقية `siphon`.

## التثبيت

```
عمار مكتبة تحميل siphon
```

أو من داخل مشروعك:

```apl
استورد siphon
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `siphon`، فلازم تكون متسطبة:

```
pip install siphon
```

## الكلمات اللي بتضيفها

**183 عنصراً عربياً** (الدوال: 155، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سايفون_رادارسيرفير_بارس_ستاتيون_تابل` | `siphon.radarserver.parse_station_table` | دالة |
| `سايفون_رادارسيرفير_بارس_كسمل_ستاتيون` | `siphon.radarserver.parse_xml_station` | دالة |
| `سايفون_رادارسيرفير_جلب_رادارسيرفير_داتاسيتس` | `siphon.radarserver.get_radarserver_datasets` | دالة |
| `سايفون_رادارسيرفير_رادار_سيرفير` | `siphon.radarserver.RadarServer` | دالة |
| `سايفون_رادارسيرفير_رادار_سيرفير_جلب_كاتالوج` | `siphon.radarserver.RadarServer.get_catalog` | دالة |
| `سايفون_رادارسيرفير_رادار_سيرفير_جلب_كاتالوج_راو` | `siphon.radarserver.RadarServer.get_catalog_raw` | دالة |
| `سايفون_رادارسيرفير_رادار_سيرفير_فاليدات_كويري` | `siphon.radarserver.RadarServer.validate_query` | دالة |
| `سايفون_رادارسيرفير_رادار_سيرفير_كويري` | `siphon.radarserver.RadarServer.query` | دالة |
| `سايفون_رادارسيرفير_رادار_كويري` | `siphon.radarserver.RadarQuery` | دالة |
| `سايفون_رادارسيرفير_رادار_كويري_ستاتيونس` | `siphon.radarserver.RadarQuery.stations` | دالة |
| `سايفون_رادارسيرفير_ستاتيون` | `siphon.radarserver.Station` | دالة |
| `سايفون_سيمبليويبسيرفيك_اسيس_اسيس_ابي_استثناء` | `siphon.simplewebservice.acis.AcisApiException` | دالة |
| `سايفون_سيمبليويبسيرفيك_اسيس_اسيس_ريكويست` | `siphon.simplewebservice.acis.acis_request` | دالة |
| `سايفون_سيمبليويبسيرفيك_ندبك_NDBC` | `siphon.simplewebservice.ndbc.NDBC` | دالة |
| `سايفون_سيمبليويبسيرفيك_ندبك_NDBC_بوي_بيانات_أنواع` | `siphon.simplewebservice.ndbc.NDBC.buoy_data_types` | دالة |
| `سايفون_سيمبليويبسيرفيك_ندبك_NDBC_راو_بوي_بيانات` | `siphon.simplewebservice.ndbc.NDBC.raw_buoy_data` | دالة |
| `سايفون_سيمبليويبسيرفيك_ندبك_NDBC_ريلتيم_وبسيرفاتيونس` | `siphon.simplewebservice.ndbc.NDBC.realtime_observations` | دالة |
| `سايفون_سيمبليويبسيرفيك_ندبك_NDBC_لاتيست_وبسيرفاتيونس` | `siphon.simplewebservice.ndbc.NDBC.latest_observations` | دالة |
| `سايفون_سيمبليويبسيرفيك_ويومينج_ويومينج_وبير_ير` | `siphon.simplewebservice.wyoming.WyomingUpperAir` | دالة |
| `سايفون_سيمبليويبسيرفيك_ويومينج_ويومينج_وبير_ير_ريكويست_بيانات` | `siphon.simplewebservice.wyoming.WyomingUpperAir.request_data` | دالة |
| `سايفون_سيمبليويبسيرفيك_ياستات_IA_حالة_وبير_ير` | `siphon.simplewebservice.iastate.IAStateUpperAir` | دالة |
| `سايفون_سيمبليويبسيرفيك_ياستات_IA_حالة_وبير_ير_ريكويست_بيانات` | `siphon.simplewebservice.iastate.IAStateUpperAir.request_data` | دالة |
| `سايفون_سيمبليويبسيرفيك_ياستات_IA_حالة_وبير_ير_ريكويست_كل_بيانات` | `siphon.simplewebservice.iastate.IAStateUpperAir.request_all_data` | دالة |
| `سايفون_سيمبليويبسيرفيك_يجرا_2_IGRA_وبير_ير` | `siphon.simplewebservice.igra2.IGRAUpperAir` | دالة |
| `سايفون_سيمبليويبسيرفيك_يجرا_2_IGRA_وبير_ير_ريكويست_بيانات` | `siphon.simplewebservice.igra2.IGRAUpperAir.request_data` | دالة |
| `سايفون_كاتالوج_TDS_كاتالوج` | `siphon.catalog.TDSCatalog` | دالة |
| `سايفون_كاتالوج_جلب_لاتيست_اكسيس_ورل` | `siphon.catalog.get_latest_access_url` | دالة |
| `سايفون_كاتالوج_داتاسيت` | `siphon.catalog.Dataset` | دالة |
| `سايفون_كاتالوج_داتاسيت_أضف_اكسيس_يليمينت_معلومات` | `siphon.catalog.Dataset.add_access_element_info` | دالة |
| `سايفون_كاتالوج_داتاسيت_اكسيس_ويث_سيرفيك` | `siphon.catalog.Dataset.access_with_service` | دالة |
| `سايفون_كاتالوج_داتاسيت_دونلود` | `siphon.catalog.Dataset.download` | دالة |
| `سايفون_كاتالوج_داتاسيت_ريسولف_ورل` | `siphon.catalog.Dataset.resolve_url` | دالة |
| `سايفون_كاتالوج_داتاسيت_ريموت_افتح` | `siphon.catalog.Dataset.remote_open` | دالة |
| `سايفون_كاتالوج_داتاسيت_ريموت_اكسيس` | `siphon.catalog.Dataset.remote_access` | دالة |
| `سايفون_كاتالوج_داتاسيت_سوبسيت` | `siphon.catalog.Dataset.subset` | دالة |
| `سايفون_كاتالوج_داتاسيت_كوليكتيون` | `siphon.catalog.DatasetCollection` | دالة |
| `سايفون_كاتالوج_داتاسيت_كوليكتيون_صفّي_وقت_مدى` | `siphon.catalog.DatasetCollection.filter_time_range` | دالة |
| `سايفون_كاتالوج_داتاسيت_كوليكتيون_صفّي_وقت_نيريست` | `siphon.catalog.DatasetCollection.filter_time_nearest` | دالة |
| `سايفون_كاتالوج_داتاسيت_ماك_اكسيس_ورلس` | `siphon.catalog.Dataset.make_access_urls` | دالة |
| `سايفون_كاتالوج_سيمبل_سيرفيك` | `siphon.catalog.SimpleService` | دالة |
| `سايفون_كاتالوج_سيمبل_سيرفيك_يس_ريسولفير` | `siphon.catalog.SimpleService.is_resolver` | دالة |
| `سايفون_كاتالوج_كاتالوج_ريف` | `siphon.catalog.CatalogRef` | دالة |
| `سايفون_كاتالوج_كاتالوج_ريف_فولو` | `siphon.catalog.CatalogRef.follow` | دالة |
| `سايفون_كاتالوج_كاس_ينسينسيتيف_قاموس` | `siphon.catalog.CaseInsensitiveDict` | دالة |
| `سايفون_كاتالوج_كاس_ينسينسيتيف_قاموس_اسحب` | `siphon.catalog.CaseInsensitiveDict.pop` | دالة |
| `سايفون_كاتالوج_كاس_ينسينسيتيف_نص` | `siphon.catalog.CaseInsensitiveStr` | دالة |
| `سايفون_كاتالوج_كومباوند_سيرفيك` | `siphon.catalog.CompoundService` | دالة |
| `سايفون_كاتالوج_كومباوند_سيرفيك_يس_ريسولفير` | `siphon.catalog.CompoundService.is_resolver` | دالة |
| `سايفون_كاتالوج_ينديكسابل_مابينج` | `siphon.catalog.IndexableMapping` | دالة |
| `سايفون_كدمر_داتاسيت_اتريبوت_كونتينير` | `siphon.cdmr.dataset.AttributeContainer` | دالة |
| `سايفون_كدمر_داتاسيت_اتريبوت_كونتينير_نكاترس` | `siphon.cdmr.dataset.AttributeContainer.ncattrs` | دالة |
| `سايفون_كدمر_داتاسيت_جمّع` | `siphon.cdmr.dataset.Group` | دالة |
| `سايفون_كدمر_داتاسيت_جمّع_حمّل_فروم_تدفق` | `siphon.cdmr.dataset.Group.load_from_stream` | دالة |
| `سايفون_كدمر_داتاسيت_داتاسيت` | `siphon.cdmr.dataset.Dataset` | دالة |
| `سايفون_كدمر_داتاسيت_ديمينسيون` | `siphon.cdmr.dataset.Dimension` | دالة |
| `سايفون_كدمر_داتاسيت_ديمينسيون_جمّع` | `siphon.cdmr.dataset.Dimension.group` | دالة |
| `سايفون_كدمر_داتاسيت_ديمينسيون_حمّل_فروم_تدفق` | `siphon.cdmr.dataset.Dimension.load_from_stream` | دالة |
| `سايفون_كدمر_داتاسيت_ديمينسيون_يسونليميتيد` | `siphon.cdmr.dataset.Dimension.isunlimited` | دالة |
| `سايفون_كدمر_داتاسيت_فاريابل` | `siphon.cdmr.dataset.Variable` | دالة |
| `سايفون_كدمر_داتاسيت_فاريابل_جمّع` | `siphon.cdmr.dataset.Variable.group` | دالة |
| `سايفون_كدمر_داتاسيت_فاريابل_حمّل_فروم_تدفق` | `siphon.cdmr.dataset.Variable.load_from_stream` | دالة |
| `سايفون_كدمر_كدمريموت_CDM_ريموت` | `siphon.cdmr.cdmremote.CDMRemote` | دالة |
| `سايفون_كدمر_كدمريموت_CDM_ريموت_فيتش_بيانات` | `siphon.cdmr.cdmremote.CDMRemote.fetch_data` | دالة |
| `سايفون_كدمر_كدمريموت_CDM_ريموت_فيتش_كابابيليتيس` | `siphon.cdmr.cdmremote.CDMRemote.fetch_capabilities` | دالة |
| `سايفون_كدمر_كدمريموت_CDM_ريموت_فيتش_كدل` | `siphon.cdmr.cdmremote.CDMRemote.fetch_cdl` | دالة |
| `سايفون_كدمر_كدمريموت_CDM_ريموت_فيتش_نكمل` | `siphon.cdmr.cdmremote.CDMRemote.fetch_ncml` | دالة |
| `سايفون_كدمر_كدمريموت_CDM_ريموت_فيتش_هيدير` | `siphon.cdmr.cdmremote.CDMRemote.fetch_header` | دالة |
| `سايفون_كدمر_كدمريموت_CDM_ريموت_كويري` | `siphon.cdmr.cdmremote.CDMRemote.query` | دالة |
| `سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور` | `siphon.cdmr.cdmremotefeature.CDMRemoteFeature` | دالة |
| `سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور_جلب_بيانات` | `siphon.cdmr.cdmremotefeature.CDMRemoteFeature.get_data` | دالة |
| `سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور_جلب_بيانات_راو` | `siphon.cdmr.cdmremotefeature.CDMRemoteFeature.get_data_raw` | دالة |
| `سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور_فيتش_فيتور_نوع` | `siphon.cdmr.cdmremotefeature.CDMRemoteFeature.fetch_feature_type` | دالة |
| `سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور_فيتش_كوردس` | `siphon.cdmr.cdmremotefeature.CDMRemoteFeature.fetch_coords` | دالة |
| `سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور_فيتش_هيدير` | `siphon.cdmr.cdmremotefeature.CDMRemoteFeature.fetch_header` | دالة |
| `سايفون_كدمر_كساري_سوبورت_CDM_اري_غلاف` | `siphon.cdmr.xarray_support.CDMArrayWrapper` | دالة |
| `سايفون_كدمر_كساري_سوبورت_CDM_اري_غلاف_جلب_اري` | `siphon.cdmr.xarray_support.CDMArrayWrapper.get_array` | دالة |
| `سايفون_كدمر_كساري_سوبورت_CDM_ريموت_ستور` | `siphon.cdmr.xarray_support.CDMRemoteStore` | دالة |
| `سايفون_كدمر_كساري_سوبورت_CDM_ريموت_ستور_افتح_ستور_فاريابل` | `siphon.cdmr.xarray_support.CDMRemoteStore.open_store_variable` | دالة |
| `سايفون_كدمر_كساري_سوبورت_CDM_ريموت_ستور_جلب_اترس` | `siphon.cdmr.xarray_support.CDMRemoteStore.get_attrs` | دالة |
| `سايفون_كدمر_كساري_سوبورت_CDM_ريموت_ستور_جلب_ديمينسيونس` | `siphon.cdmr.xarray_support.CDMRemoteStore.get_dimensions` | دالة |
| `سايفون_كدمر_كساري_سوبورت_CDM_ريموت_ستور_جلب_فاريابليس` | `siphon.cdmr.xarray_support.CDMRemoteStore.get_variables` | دالة |
| `سايفون_كدمر_كوفيراجيداتاسيت_ريندينت_أسطر` | `siphon.cdmr.coveragedataset.reindent_lines` | دالة |
| `سايفون_كدمر_كوفيراجيداتاسيت_كوفيراج_داتاسيت` | `siphon.cdmr.coveragedataset.CoverageDataset` | دالة |
| `سايفون_كدمر_كوفيراجيداتاسيت_كوفيراج_داتاسيت_حمّل_فروم_تدفق` | `siphon.cdmr.coveragedataset.CoverageDataset.load_from_stream` | دالة |
| `سايفون_كدمر_نكستريم_اقرأ_بروتو_وبجيكت` | `siphon.cdmr.ncstream.read_proto_object` | دالة |
| `سايفون_كدمر_نكستريم_اقرأ_بلوك` | `siphon.cdmr.ncstream.read_block` | دالة |
| `سايفون_كدمر_نكستريم_اقرأ_فار_صحيح` | `siphon.cdmr.ncstream.read_var_int` | دالة |
| `سايفون_كدمر_نكستريم_اقرأ_كدمرف_ميساجيس` | `siphon.cdmr.ncstream.read_cdmrf_messages` | دالة |
| `سايفون_كدمر_نكستريم_اقرأ_ماجيك` | `siphon.cdmr.ncstream.read_magic` | دالة |
| `سايفون_كدمر_نكستريم_اقرأ_ميساجيس` | `siphon.cdmr.ncstream.read_messages` | دالة |
| `سايفون_كدمر_نكستريم_اقرأ_نكستريم_بيانات` | `siphon.cdmr.ncstream.read_ncstream_data` | دالة |
| `سايفون_كدمر_نكستريم_اقرأ_نكستريم_بيانات_2` | `siphon.cdmr.ncstream.read_ncstream_data2` | دالة |
| `سايفون_كدمر_نكستريم_اقرأ_نكستريم_ميساجيس` | `siphon.cdmr.ncstream.read_ncstream_messages` | دالة |
| `سايفون_كدمر_نكستريم_اقرأ_نكستريم_ير` | `siphon.cdmr.ncstream.read_ncstream_err` | دالة |
| `سايفون_كدمر_نكستريم_بروسيس_فلين` | `siphon.cdmr.ncstream.process_vlen` | دالة |
| `سايفون_كدمر_نكستريم_بيانات_نوع_إلى_نومبي` | `siphon.cdmr.ncstream.data_type_to_numpy` | دالة |
| `سايفون_كدمر_نكستريم_داتاكول_إلى_اري` | `siphon.cdmr.ncstream.datacol_to_array` | دالة |
| `سايفون_كدمر_نكستريم_ريشاب_اري` | `siphon.cdmr.ncstream.reshape_array` | دالة |
| `سايفون_كدمر_نكستريم_ستروكت_إلى_دتيب` | `siphon.cdmr.ncstream.struct_to_dtype` | دالة |
| `سايفون_كدمر_نكستريم_ونباك_اتريبوت` | `siphon.cdmr.ncstream.unpack_attribute` | دالة |
| `سايفون_كدمر_نكستريم_ونباك_فاريابل` | `siphon.cdmr.ncstream.unpack_variable` | دالة |
| `سايفون_ميتاداتا_TDS_كاتالوج_ميتاداتا` | `siphon.metadata.TDSCatalogMetadata` | دالة |
| `سايفون_نكس_NCSS` | `siphon.ncss.NCSS` | دالة |
| `سايفون_نكس_NCSS_جلب_بيانات` | `siphon.ncss.NCSS.get_data` | دالة |
| `سايفون_نكس_NCSS_جلب_بيانات_راو` | `siphon.ncss.NCSS.get_data_raw` | دالة |
| `سايفون_نكس_NCSS_فاليدات_كويري` | `siphon.ncss.NCSS.validate_query` | دالة |
| `سايفون_نكس_NCSS_كويري` | `siphon.ncss.NCSS.query` | دالة |
| `سايفون_نكس_NCSS_كويري_2` | `siphon.ncss.NCSSQuery` | دالة |
| `سايفون_نكس_NCSS_كويري_أضف_لونلات` | `siphon.ncss.NCSSQuery.add_lonlat` | دالة |
| `سايفون_نكس_NCSS_كويري_اكسيبت` | `siphon.ncss.NCSSQuery.accept` | دالة |
| `سايفون_نكس_NCSS_كويري_بروجيكتيون_بوكس` | `siphon.ncss.NCSSQuery.projection_box` | دالة |
| `سايفون_نكس_NCSS_كويري_ستريديس` | `siphon.ncss.NCSSQuery.strides` | دالة |
| `سايفون_نكس_NCSS_كويري_فيرتيكال_ليفيل` | `siphon.ncss.NCSSQuery.vertical_level` | دالة |
| `سايفون_نكس_NCSS_ونيت_هاندلير` | `siphon.ncss.NCSS.unit_handler` | دالة |
| `سايفون_نكس_افتراضي_ونيت_هاندلير` | `siphon.ncss.default_unit_handler` | دالة |
| `سايفون_نكس_بارس_كسف_داتاسيت` | `siphon.ncss.parse_csv_dataset` | دالة |
| `سايفون_نكس_بارس_كسف_ريسبونس` | `siphon.ncss.parse_csv_response` | دالة |
| `سايفون_نكس_بارس_كسف_هيدير` | `siphon.ncss.parse_csv_header` | دالة |
| `سايفون_نكس_بارس_كسمل` | `siphon.ncss.parse_xml` | دالة |
| `سايفون_نكس_بارس_كسمل_بوينت` | `siphon.ncss.parse_xml_point` | دالة |
| `سايفون_نكس_بارس_كسمل_داتاسيت` | `siphon.ncss.parse_xml_dataset` | دالة |
| `سايفون_نكس_داتاسيت_NCSS_داتاسيت` | `siphon.ncss_dataset.NCSSDataset` | دالة |
| `سايفون_نكس_ديليتيتيمبفيل` | `siphon.ncss.deletetempfile` | دالة |
| `سايفون_نكس_ريسبونس_ريجيستري` | `siphon.ncss.ResponseRegistry` | دالة |
| `سايفون_نكس_ريسبونس_ريجيستري_افتراضي` | `siphon.ncss.ResponseRegistry.default` | دالة |
| `سايفون_نكس_ريسبونس_ريجيستري_ريجيستير` | `siphon.ncss.ResponseRegistry.register` | دالة |
| `سايفون_نكس_سكويش` | `siphon.ncss.squish` | دالة |
| `سايفون_نكس_كومبين_ديكتس` | `siphon.ncss.combine_dicts` | دالة |
| `سايفون_نكس_كومبين_كسمل_بوينتس` | `siphon.ncss.combine_xml_points` | دالة |
| `سايفون_هتب_وتيل_HTTP_سيسيون_ماناجير` | `siphon.http_util.HTTPSessionManager` | دالة |
| `سايفون_هتب_وتيل_HTTP_سيسيون_ماناجير_إنشاء_سيسيون` | `siphon.http_util.HTTPSessionManager.create_session` | دالة |
| `سايفون_هتب_وتيل_HTTP_سيسيون_ماناجير_ضبط_سيسيون_خيارات` | `siphon.http_util.HTTPSessionManager.set_session_options` | دالة |
| `سايفون_هتب_وتيل_HTTP_سيسيون_ماناجير_ورلوبين` | `siphon.http_util.HTTPSessionManager.urlopen` | دالة |
| `سايفون_هتب_وتيل_HTTP_نهاية_بوينت` | `siphon.http_util.HTTPEndPoint` | دالة |
| `سايفون_هتب_وتيل_HTTP_نهاية_بوينت_جلب` | `siphon.http_util.HTTPEndPoint.get` | دالة |
| `سايفون_هتب_وتيل_HTTP_نهاية_بوينت_جلب_كويري` | `siphon.http_util.HTTPEndPoint.get_query` | دالة |
| `سايفون_هتب_وتيل_HTTP_نهاية_بوينت_جلب_مسار` | `siphon.http_util.HTTPEndPoint.get_path` | دالة |
| `سايفون_هتب_وتيل_HTTP_نهاية_بوينت_فاليدات_كويري` | `siphon.http_util.HTTPEndPoint.validate_query` | دالة |
| `سايفون_هتب_وتيل_HTTP_نهاية_بوينت_كويري` | `siphon.http_util.HTTPEndPoint.query` | دالة |
| `سايفون_هتب_وتيل_HTTP_نهاية_بوينت_ورل_مسار` | `siphon.http_util.HTTPEndPoint.url_path` | دالة |
| `سايفون_هتب_وتيل_UTC` | `siphon.http_util.UTC` | دالة |
| `سايفون_هتب_وتيل_UTC_تزنام` | `siphon.http_util.UTC.tzname` | دالة |
| `سايفون_هتب_وتيل_UTC_دست` | `siphon.http_util.UTC.dst` | دالة |
| `سايفون_هتب_وتيل_UTC_وتكوفسيت` | `siphon.http_util.UTC.utcoffset` | دالة |
| `سايفون_هتب_وتيل_باد_كويري_خطأ` | `siphon.http_util.BadQueryError` | دالة |
| `سايفون_هتب_وتيل_بارس_يسو_تاريخ` | `siphon.http_util.parse_iso_date` | دالة |
| `سايفون_هتب_وتيل_بيانات_كويري` | `siphon.http_util.DataQuery` | دالة |
| `سايفون_هتب_وتيل_بيانات_كويري_أضف_كويري_باراميتير` | `siphon.http_util.DataQuery.add_query_parameter` | دالة |
| `سايفون_هتب_وتيل_بيانات_كويري_عناصر` | `siphon.http_util.DataQuery.items` | دالة |
| `سايفون_هتب_وتيل_بيانات_كويري_فاريابليس` | `siphon.http_util.DataQuery.variables` | دالة |
| `سايفون_هتب_وتيل_بيانات_كويري_كل_تيميس` | `siphon.http_util.DataQuery.all_times` | دالة |
| `سايفون_هتب_وتيل_بيانات_كويري_لونلات_بوكس` | `siphon.http_util.DataQuery.lonlat_box` | دالة |
| `سايفون_هتب_وتيل_بيانات_كويري_لونلات_بوينت` | `siphon.http_util.DataQuery.lonlat_point` | دالة |
| `سايفون_هتب_وتيل_بيانات_كويري_وقت` | `siphon.http_util.DataQuery.time` | دالة |
| `سايفون_هتب_وتيل_بيانات_كويري_وقت_مدى` | `siphon.http_util.DataQuery.time_range` | دالة |
| `سايفون_كدمر_نك_تدفق_ب_2_BYTE` | `siphon.cdmr.ncStream_pb2.BYTE` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_CHAR` | `siphon.cdmr.ncStream_pb2.CHAR` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_ENUM1` | `siphon.cdmr.ncStream_pb2.ENUM1` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_ENUM2` | `siphon.cdmr.ncStream_pb2.ENUM2` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_ENUM4` | `siphon.cdmr.ncStream_pb2.ENUM4` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_FLOAT` | `siphon.cdmr.ncStream_pb2.FLOAT` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_INT` | `siphon.cdmr.ncStream_pb2.INT` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_LONG` | `siphon.cdmr.ncStream_pb2.LONG` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_NONE` | `siphon.cdmr.ncStream_pb2.NONE` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_SHORT` | `siphon.cdmr.ncStream_pb2.SHORT` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_UBYTE` | `siphon.cdmr.ncStream_pb2.UBYTE` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_UINT` | `siphon.cdmr.ncStream_pb2.UINT` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_ULONG` | `siphon.cdmr.ncStream_pb2.ULONG` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_تسلسل` | `siphon.cdmr.ncStream_pb2.SEQUENCE` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_داوبل` | `siphon.cdmr.ncStream_pb2.DOUBLE` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_ديفلات` | `siphon.cdmr.ncStream_pb2.DEFLATE` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_ستروكتور` | `siphon.cdmr.ncStream_pb2.STRUCTURE` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_نص` | `siphon.cdmr.ncStream_pb2.STRING` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_وباكوي` | `siphon.cdmr.ncStream_pb2.OPAQUE` | ثابت |
| `سايفون_كدمر_نك_تدفق_ب_2_وشورت` | `siphon.cdmr.ncStream_pb2.USHORT` | ثابت |
| `سايفون_كدمر_نكستريم_MAGIC_DATA` | `siphon.cdmr.ncstream.MAGIC_DATA` | ثابت |
| `سايفون_كدمر_نكستريم_MAGIC_DATA2` | `siphon.cdmr.ncstream.MAGIC_DATA2` | ثابت |
| `سايفون_كدمر_نكستريم_MAGIC_ERR` | `siphon.cdmr.ncstream.MAGIC_ERR` | ثابت |
| `سايفون_كدمر_نكستريم_MAGIC_VDATA` | `siphon.cdmr.ncstream.MAGIC_VDATA` | ثابت |
| `سايفون_كدمر_نكستريم_MAGIC_VEND` | `siphon.cdmr.ncstream.MAGIC_VEND` | ثابت |
| `سايفون_كدمر_نكستريم_MAGIC_داتاكوف` | `siphon.cdmr.ncstream.MAGIC_DATACOV` | ثابت |
| `سايفون_كدمر_نكستريم_MAGIC_هيدير` | `siphon.cdmr.ncstream.MAGIC_HEADER` | ثابت |
| `سايفون_كدمر_نكستريم_MAGIC_هيديركوف` | `siphon.cdmr.ncstream.MAGIC_HEADERCOV` | ثابت |
