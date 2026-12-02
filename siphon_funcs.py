"""مولّد تلقائياً — مكتبة siphon لـ APL.

بيانات THREDDS.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية siphon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIPHON_FUNCS = {
    "سايفون_رادارسيرفير_بارس_ستاتيون_تابل": "siphon.radarserver.parse_station_table",
    "سايفون_رادارسيرفير_بارس_كسمل_ستاتيون": "siphon.radarserver.parse_xml_station",
    "سايفون_رادارسيرفير_جلب_رادارسيرفير_داتاسيتس": "siphon.radarserver.get_radarserver_datasets",
    "سايفون_رادارسيرفير_رادار_سيرفير": "siphon.radarserver.RadarServer",
    "سايفون_رادارسيرفير_رادار_سيرفير_جلب_كاتالوج": "siphon.radarserver.RadarServer.get_catalog",
    "سايفون_رادارسيرفير_رادار_سيرفير_جلب_كاتالوج_راو": "siphon.radarserver.RadarServer.get_catalog_raw",
    "سايفون_رادارسيرفير_رادار_سيرفير_فاليدات_كويري": "siphon.radarserver.RadarServer.validate_query",
    "سايفون_رادارسيرفير_رادار_سيرفير_كويري": "siphon.radarserver.RadarServer.query",
    "سايفون_رادارسيرفير_رادار_كويري": "siphon.radarserver.RadarQuery",
    "سايفون_رادارسيرفير_رادار_كويري_ستاتيونس": "siphon.radarserver.RadarQuery.stations",
    "سايفون_رادارسيرفير_ستاتيون": "siphon.radarserver.Station",
    "سايفون_سيمبليويبسيرفيك_اسيس_اسيس_ابي_استثناء": "siphon.simplewebservice.acis.AcisApiException",
    "سايفون_سيمبليويبسيرفيك_اسيس_اسيس_ريكويست": "siphon.simplewebservice.acis.acis_request",
    "سايفون_سيمبليويبسيرفيك_ندبك_NDBC": "siphon.simplewebservice.ndbc.NDBC",
    "سايفون_سيمبليويبسيرفيك_ندبك_NDBC_بوي_بيانات_أنواع": "siphon.simplewebservice.ndbc.NDBC.buoy_data_types",
    "سايفون_سيمبليويبسيرفيك_ندبك_NDBC_راو_بوي_بيانات": "siphon.simplewebservice.ndbc.NDBC.raw_buoy_data",
    "سايفون_سيمبليويبسيرفيك_ندبك_NDBC_ريلتيم_وبسيرفاتيونس": "siphon.simplewebservice.ndbc.NDBC.realtime_observations",
    "سايفون_سيمبليويبسيرفيك_ندبك_NDBC_لاتيست_وبسيرفاتيونس": "siphon.simplewebservice.ndbc.NDBC.latest_observations",
    "سايفون_سيمبليويبسيرفيك_ويومينج_ويومينج_وبير_ير": "siphon.simplewebservice.wyoming.WyomingUpperAir",
    "سايفون_سيمبليويبسيرفيك_ويومينج_ويومينج_وبير_ير_ريكويست_بيانات": "siphon.simplewebservice.wyoming.WyomingUpperAir.request_data",
    "سايفون_سيمبليويبسيرفيك_ياستات_IA_حالة_وبير_ير": "siphon.simplewebservice.iastate.IAStateUpperAir",
    "سايفون_سيمبليويبسيرفيك_ياستات_IA_حالة_وبير_ير_ريكويست_بيانات": "siphon.simplewebservice.iastate.IAStateUpperAir.request_data",
    "سايفون_سيمبليويبسيرفيك_ياستات_IA_حالة_وبير_ير_ريكويست_كل_بيانات": "siphon.simplewebservice.iastate.IAStateUpperAir.request_all_data",
    "سايفون_سيمبليويبسيرفيك_يجرا_2_IGRA_وبير_ير": "siphon.simplewebservice.igra2.IGRAUpperAir",
    "سايفون_سيمبليويبسيرفيك_يجرا_2_IGRA_وبير_ير_ريكويست_بيانات": "siphon.simplewebservice.igra2.IGRAUpperAir.request_data",
    "سايفون_كاتالوج_TDS_كاتالوج": "siphon.catalog.TDSCatalog",
    "سايفون_كاتالوج_جلب_لاتيست_اكسيس_ورل": "siphon.catalog.get_latest_access_url",
    "سايفون_كاتالوج_داتاسيت": "siphon.catalog.Dataset",
    "سايفون_كاتالوج_داتاسيت_أضف_اكسيس_يليمينت_معلومات": "siphon.catalog.Dataset.add_access_element_info",
    "سايفون_كاتالوج_داتاسيت_اكسيس_ويث_سيرفيك": "siphon.catalog.Dataset.access_with_service",
    "سايفون_كاتالوج_داتاسيت_دونلود": "siphon.catalog.Dataset.download",
    "سايفون_كاتالوج_داتاسيت_ريسولف_ورل": "siphon.catalog.Dataset.resolve_url",
    "سايفون_كاتالوج_داتاسيت_ريموت_افتح": "siphon.catalog.Dataset.remote_open",
    "سايفون_كاتالوج_داتاسيت_ريموت_اكسيس": "siphon.catalog.Dataset.remote_access",
    "سايفون_كاتالوج_داتاسيت_سوبسيت": "siphon.catalog.Dataset.subset",
    "سايفون_كاتالوج_داتاسيت_كوليكتيون": "siphon.catalog.DatasetCollection",
    "سايفون_كاتالوج_داتاسيت_كوليكتيون_صفّي_وقت_مدى": "siphon.catalog.DatasetCollection.filter_time_range",
    "سايفون_كاتالوج_داتاسيت_كوليكتيون_صفّي_وقت_نيريست": "siphon.catalog.DatasetCollection.filter_time_nearest",
    "سايفون_كاتالوج_داتاسيت_ماك_اكسيس_ورلس": "siphon.catalog.Dataset.make_access_urls",
    "سايفون_كاتالوج_سيمبل_سيرفيك": "siphon.catalog.SimpleService",
    "سايفون_كاتالوج_سيمبل_سيرفيك_يس_ريسولفير": "siphon.catalog.SimpleService.is_resolver",
    "سايفون_كاتالوج_كاتالوج_ريف": "siphon.catalog.CatalogRef",
    "سايفون_كاتالوج_كاتالوج_ريف_فولو": "siphon.catalog.CatalogRef.follow",
    "سايفون_كاتالوج_كاس_ينسينسيتيف_قاموس": "siphon.catalog.CaseInsensitiveDict",
    "سايفون_كاتالوج_كاس_ينسينسيتيف_قاموس_اسحب": "siphon.catalog.CaseInsensitiveDict.pop",
    "سايفون_كاتالوج_كاس_ينسينسيتيف_نص": "siphon.catalog.CaseInsensitiveStr",
    "سايفون_كاتالوج_كومباوند_سيرفيك": "siphon.catalog.CompoundService",
    "سايفون_كاتالوج_كومباوند_سيرفيك_يس_ريسولفير": "siphon.catalog.CompoundService.is_resolver",
    "سايفون_كاتالوج_ينديكسابل_مابينج": "siphon.catalog.IndexableMapping",
    "سايفون_كدمر_داتاسيت_اتريبوت_كونتينير": "siphon.cdmr.dataset.AttributeContainer",
    "سايفون_كدمر_داتاسيت_اتريبوت_كونتينير_نكاترس": "siphon.cdmr.dataset.AttributeContainer.ncattrs",
    "سايفون_كدمر_داتاسيت_جمّع": "siphon.cdmr.dataset.Group",
    "سايفون_كدمر_داتاسيت_جمّع_حمّل_فروم_تدفق": "siphon.cdmr.dataset.Group.load_from_stream",
    "سايفون_كدمر_داتاسيت_داتاسيت": "siphon.cdmr.dataset.Dataset",
    "سايفون_كدمر_داتاسيت_ديمينسيون": "siphon.cdmr.dataset.Dimension",
    "سايفون_كدمر_داتاسيت_ديمينسيون_جمّع": "siphon.cdmr.dataset.Dimension.group",
    "سايفون_كدمر_داتاسيت_ديمينسيون_حمّل_فروم_تدفق": "siphon.cdmr.dataset.Dimension.load_from_stream",
    "سايفون_كدمر_داتاسيت_ديمينسيون_يسونليميتيد": "siphon.cdmr.dataset.Dimension.isunlimited",
    "سايفون_كدمر_داتاسيت_فاريابل": "siphon.cdmr.dataset.Variable",
    "سايفون_كدمر_داتاسيت_فاريابل_جمّع": "siphon.cdmr.dataset.Variable.group",
    "سايفون_كدمر_داتاسيت_فاريابل_حمّل_فروم_تدفق": "siphon.cdmr.dataset.Variable.load_from_stream",
    "سايفون_كدمر_كدمريموت_CDM_ريموت": "siphon.cdmr.cdmremote.CDMRemote",
    "سايفون_كدمر_كدمريموت_CDM_ريموت_فيتش_بيانات": "siphon.cdmr.cdmremote.CDMRemote.fetch_data",
    "سايفون_كدمر_كدمريموت_CDM_ريموت_فيتش_كابابيليتيس": "siphon.cdmr.cdmremote.CDMRemote.fetch_capabilities",
    "سايفون_كدمر_كدمريموت_CDM_ريموت_فيتش_كدل": "siphon.cdmr.cdmremote.CDMRemote.fetch_cdl",
    "سايفون_كدمر_كدمريموت_CDM_ريموت_فيتش_نكمل": "siphon.cdmr.cdmremote.CDMRemote.fetch_ncml",
    "سايفون_كدمر_كدمريموت_CDM_ريموت_فيتش_هيدير": "siphon.cdmr.cdmremote.CDMRemote.fetch_header",
    "سايفون_كدمر_كدمريموت_CDM_ريموت_كويري": "siphon.cdmr.cdmremote.CDMRemote.query",
    "سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور": "siphon.cdmr.cdmremotefeature.CDMRemoteFeature",
    "سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور_جلب_بيانات": "siphon.cdmr.cdmremotefeature.CDMRemoteFeature.get_data",
    "سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور_جلب_بيانات_راو": "siphon.cdmr.cdmremotefeature.CDMRemoteFeature.get_data_raw",
    "سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور_فيتش_فيتور_نوع": "siphon.cdmr.cdmremotefeature.CDMRemoteFeature.fetch_feature_type",
    "سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور_فيتش_كوردس": "siphon.cdmr.cdmremotefeature.CDMRemoteFeature.fetch_coords",
    "سايفون_كدمر_كدمريموتيفيتور_CDM_ريموت_فيتور_فيتش_هيدير": "siphon.cdmr.cdmremotefeature.CDMRemoteFeature.fetch_header",
    "سايفون_كدمر_كساري_سوبورت_CDM_اري_غلاف": "siphon.cdmr.xarray_support.CDMArrayWrapper",
    "سايفون_كدمر_كساري_سوبورت_CDM_اري_غلاف_جلب_اري": "siphon.cdmr.xarray_support.CDMArrayWrapper.get_array",
    "سايفون_كدمر_كساري_سوبورت_CDM_ريموت_ستور": "siphon.cdmr.xarray_support.CDMRemoteStore",
    "سايفون_كدمر_كساري_سوبورت_CDM_ريموت_ستور_افتح_ستور_فاريابل": "siphon.cdmr.xarray_support.CDMRemoteStore.open_store_variable",
    "سايفون_كدمر_كساري_سوبورت_CDM_ريموت_ستور_جلب_اترس": "siphon.cdmr.xarray_support.CDMRemoteStore.get_attrs",
    "سايفون_كدمر_كساري_سوبورت_CDM_ريموت_ستور_جلب_ديمينسيونس": "siphon.cdmr.xarray_support.CDMRemoteStore.get_dimensions",
    "سايفون_كدمر_كساري_سوبورت_CDM_ريموت_ستور_جلب_فاريابليس": "siphon.cdmr.xarray_support.CDMRemoteStore.get_variables",
    "سايفون_كدمر_كوفيراجيداتاسيت_ريندينت_أسطر": "siphon.cdmr.coveragedataset.reindent_lines",
    "سايفون_كدمر_كوفيراجيداتاسيت_كوفيراج_داتاسيت": "siphon.cdmr.coveragedataset.CoverageDataset",
    "سايفون_كدمر_كوفيراجيداتاسيت_كوفيراج_داتاسيت_حمّل_فروم_تدفق": "siphon.cdmr.coveragedataset.CoverageDataset.load_from_stream",
    "سايفون_كدمر_نكستريم_اقرأ_بروتو_وبجيكت": "siphon.cdmr.ncstream.read_proto_object",
    "سايفون_كدمر_نكستريم_اقرأ_بلوك": "siphon.cdmr.ncstream.read_block",
    "سايفون_كدمر_نكستريم_اقرأ_فار_صحيح": "siphon.cdmr.ncstream.read_var_int",
    "سايفون_كدمر_نكستريم_اقرأ_كدمرف_ميساجيس": "siphon.cdmr.ncstream.read_cdmrf_messages",
    "سايفون_كدمر_نكستريم_اقرأ_ماجيك": "siphon.cdmr.ncstream.read_magic",
    "سايفون_كدمر_نكستريم_اقرأ_ميساجيس": "siphon.cdmr.ncstream.read_messages",
    "سايفون_كدمر_نكستريم_اقرأ_نكستريم_بيانات": "siphon.cdmr.ncstream.read_ncstream_data",
    "سايفون_كدمر_نكستريم_اقرأ_نكستريم_بيانات_2": "siphon.cdmr.ncstream.read_ncstream_data2",
    "سايفون_كدمر_نكستريم_اقرأ_نكستريم_ميساجيس": "siphon.cdmr.ncstream.read_ncstream_messages",
    "سايفون_كدمر_نكستريم_اقرأ_نكستريم_ير": "siphon.cdmr.ncstream.read_ncstream_err",
    "سايفون_كدمر_نكستريم_بروسيس_فلين": "siphon.cdmr.ncstream.process_vlen",
    "سايفون_كدمر_نكستريم_بيانات_نوع_إلى_نومبي": "siphon.cdmr.ncstream.data_type_to_numpy",
    "سايفون_كدمر_نكستريم_داتاكول_إلى_اري": "siphon.cdmr.ncstream.datacol_to_array",
    "سايفون_كدمر_نكستريم_ريشاب_اري": "siphon.cdmr.ncstream.reshape_array",
    "سايفون_كدمر_نكستريم_ستروكت_إلى_دتيب": "siphon.cdmr.ncstream.struct_to_dtype",
    "سايفون_كدمر_نكستريم_ونباك_اتريبوت": "siphon.cdmr.ncstream.unpack_attribute",
    "سايفون_كدمر_نكستريم_ونباك_فاريابل": "siphon.cdmr.ncstream.unpack_variable",
    "سايفون_ميتاداتا_TDS_كاتالوج_ميتاداتا": "siphon.metadata.TDSCatalogMetadata",
    "سايفون_نكس_NCSS": "siphon.ncss.NCSS",
    "سايفون_نكس_NCSS_جلب_بيانات": "siphon.ncss.NCSS.get_data",
    "سايفون_نكس_NCSS_جلب_بيانات_راو": "siphon.ncss.NCSS.get_data_raw",
    "سايفون_نكس_NCSS_فاليدات_كويري": "siphon.ncss.NCSS.validate_query",
    "سايفون_نكس_NCSS_كويري": "siphon.ncss.NCSS.query",
    "سايفون_نكس_NCSS_كويري_2": "siphon.ncss.NCSSQuery",
    "سايفون_نكس_NCSS_كويري_أضف_لونلات": "siphon.ncss.NCSSQuery.add_lonlat",
    "سايفون_نكس_NCSS_كويري_اكسيبت": "siphon.ncss.NCSSQuery.accept",
    "سايفون_نكس_NCSS_كويري_بروجيكتيون_بوكس": "siphon.ncss.NCSSQuery.projection_box",
    "سايفون_نكس_NCSS_كويري_ستريديس": "siphon.ncss.NCSSQuery.strides",
    "سايفون_نكس_NCSS_كويري_فيرتيكال_ليفيل": "siphon.ncss.NCSSQuery.vertical_level",
    "سايفون_نكس_NCSS_ونيت_هاندلير": "siphon.ncss.NCSS.unit_handler",
    "سايفون_نكس_افتراضي_ونيت_هاندلير": "siphon.ncss.default_unit_handler",
    "سايفون_نكس_بارس_كسف_داتاسيت": "siphon.ncss.parse_csv_dataset",
    "سايفون_نكس_بارس_كسف_ريسبونس": "siphon.ncss.parse_csv_response",
    "سايفون_نكس_بارس_كسف_هيدير": "siphon.ncss.parse_csv_header",
    "سايفون_نكس_بارس_كسمل": "siphon.ncss.parse_xml",
    "سايفون_نكس_بارس_كسمل_بوينت": "siphon.ncss.parse_xml_point",
    "سايفون_نكس_بارس_كسمل_داتاسيت": "siphon.ncss.parse_xml_dataset",
    "سايفون_نكس_داتاسيت_NCSS_داتاسيت": "siphon.ncss_dataset.NCSSDataset",
    "سايفون_نكس_ديليتيتيمبفيل": "siphon.ncss.deletetempfile",
    "سايفون_نكس_ريسبونس_ريجيستري": "siphon.ncss.ResponseRegistry",
    "سايفون_نكس_ريسبونس_ريجيستري_افتراضي": "siphon.ncss.ResponseRegistry.default",
    "سايفون_نكس_ريسبونس_ريجيستري_ريجيستير": "siphon.ncss.ResponseRegistry.register",
    "سايفون_نكس_سكويش": "siphon.ncss.squish",
    "سايفون_نكس_كومبين_ديكتس": "siphon.ncss.combine_dicts",
    "سايفون_نكس_كومبين_كسمل_بوينتس": "siphon.ncss.combine_xml_points",
    "سايفون_هتب_وتيل_HTTP_سيسيون_ماناجير": "siphon.http_util.HTTPSessionManager",
    "سايفون_هتب_وتيل_HTTP_سيسيون_ماناجير_إنشاء_سيسيون": "siphon.http_util.HTTPSessionManager.create_session",
    "سايفون_هتب_وتيل_HTTP_سيسيون_ماناجير_ضبط_سيسيون_خيارات": "siphon.http_util.HTTPSessionManager.set_session_options",
    "سايفون_هتب_وتيل_HTTP_سيسيون_ماناجير_ورلوبين": "siphon.http_util.HTTPSessionManager.urlopen",
    "سايفون_هتب_وتيل_HTTP_نهاية_بوينت": "siphon.http_util.HTTPEndPoint",
    "سايفون_هتب_وتيل_HTTP_نهاية_بوينت_جلب": "siphon.http_util.HTTPEndPoint.get",
    "سايفون_هتب_وتيل_HTTP_نهاية_بوينت_جلب_كويري": "siphon.http_util.HTTPEndPoint.get_query",
    "سايفون_هتب_وتيل_HTTP_نهاية_بوينت_جلب_مسار": "siphon.http_util.HTTPEndPoint.get_path",
    "سايفون_هتب_وتيل_HTTP_نهاية_بوينت_فاليدات_كويري": "siphon.http_util.HTTPEndPoint.validate_query",
    "سايفون_هتب_وتيل_HTTP_نهاية_بوينت_كويري": "siphon.http_util.HTTPEndPoint.query",
    "سايفون_هتب_وتيل_HTTP_نهاية_بوينت_ورل_مسار": "siphon.http_util.HTTPEndPoint.url_path",
    "سايفون_هتب_وتيل_UTC": "siphon.http_util.UTC",
    "سايفون_هتب_وتيل_UTC_تزنام": "siphon.http_util.UTC.tzname",
    "سايفون_هتب_وتيل_UTC_دست": "siphon.http_util.UTC.dst",
    "سايفون_هتب_وتيل_UTC_وتكوفسيت": "siphon.http_util.UTC.utcoffset",
    "سايفون_هتب_وتيل_باد_كويري_خطأ": "siphon.http_util.BadQueryError",
    "سايفون_هتب_وتيل_بارس_يسو_تاريخ": "siphon.http_util.parse_iso_date",
    "سايفون_هتب_وتيل_بيانات_كويري": "siphon.http_util.DataQuery",
    "سايفون_هتب_وتيل_بيانات_كويري_أضف_كويري_باراميتير": "siphon.http_util.DataQuery.add_query_parameter",
    "سايفون_هتب_وتيل_بيانات_كويري_عناصر": "siphon.http_util.DataQuery.items",
    "سايفون_هتب_وتيل_بيانات_كويري_فاريابليس": "siphon.http_util.DataQuery.variables",
    "سايفون_هتب_وتيل_بيانات_كويري_كل_تيميس": "siphon.http_util.DataQuery.all_times",
    "سايفون_هتب_وتيل_بيانات_كويري_لونلات_بوكس": "siphon.http_util.DataQuery.lonlat_box",
    "سايفون_هتب_وتيل_بيانات_كويري_لونلات_بوينت": "siphon.http_util.DataQuery.lonlat_point",
    "سايفون_هتب_وتيل_بيانات_كويري_وقت": "siphon.http_util.DataQuery.time",
    "سايفون_هتب_وتيل_بيانات_كويري_وقت_مدى": "siphon.http_util.DataQuery.time_range",
}

SIPHON_CONSTS = {
    "سايفون_كدمر_نك_تدفق_ب_2_BYTE": "siphon.cdmr.ncStream_pb2.BYTE",
    "سايفون_كدمر_نك_تدفق_ب_2_CHAR": "siphon.cdmr.ncStream_pb2.CHAR",
    "سايفون_كدمر_نك_تدفق_ب_2_ENUM1": "siphon.cdmr.ncStream_pb2.ENUM1",
    "سايفون_كدمر_نك_تدفق_ب_2_ENUM2": "siphon.cdmr.ncStream_pb2.ENUM2",
    "سايفون_كدمر_نك_تدفق_ب_2_ENUM4": "siphon.cdmr.ncStream_pb2.ENUM4",
    "سايفون_كدمر_نك_تدفق_ب_2_FLOAT": "siphon.cdmr.ncStream_pb2.FLOAT",
    "سايفون_كدمر_نك_تدفق_ب_2_INT": "siphon.cdmr.ncStream_pb2.INT",
    "سايفون_كدمر_نك_تدفق_ب_2_LONG": "siphon.cdmr.ncStream_pb2.LONG",
    "سايفون_كدمر_نك_تدفق_ب_2_NONE": "siphon.cdmr.ncStream_pb2.NONE",
    "سايفون_كدمر_نك_تدفق_ب_2_SHORT": "siphon.cdmr.ncStream_pb2.SHORT",
    "سايفون_كدمر_نك_تدفق_ب_2_UBYTE": "siphon.cdmr.ncStream_pb2.UBYTE",
    "سايفون_كدمر_نك_تدفق_ب_2_UINT": "siphon.cdmr.ncStream_pb2.UINT",
    "سايفون_كدمر_نك_تدفق_ب_2_ULONG": "siphon.cdmr.ncStream_pb2.ULONG",
    "سايفون_كدمر_نك_تدفق_ب_2_تسلسل": "siphon.cdmr.ncStream_pb2.SEQUENCE",
    "سايفون_كدمر_نك_تدفق_ب_2_داوبل": "siphon.cdmr.ncStream_pb2.DOUBLE",
    "سايفون_كدمر_نك_تدفق_ب_2_ديفلات": "siphon.cdmr.ncStream_pb2.DEFLATE",
    "سايفون_كدمر_نك_تدفق_ب_2_ستروكتور": "siphon.cdmr.ncStream_pb2.STRUCTURE",
    "سايفون_كدمر_نك_تدفق_ب_2_نص": "siphon.cdmr.ncStream_pb2.STRING",
    "سايفون_كدمر_نك_تدفق_ب_2_وباكوي": "siphon.cdmr.ncStream_pb2.OPAQUE",
    "سايفون_كدمر_نك_تدفق_ب_2_وشورت": "siphon.cdmr.ncStream_pb2.USHORT",
    "سايفون_كدمر_نكستريم_MAGIC_DATA": "siphon.cdmr.ncstream.MAGIC_DATA",
    "سايفون_كدمر_نكستريم_MAGIC_DATA2": "siphon.cdmr.ncstream.MAGIC_DATA2",
    "سايفون_كدمر_نكستريم_MAGIC_ERR": "siphon.cdmr.ncstream.MAGIC_ERR",
    "سايفون_كدمر_نكستريم_MAGIC_VDATA": "siphon.cdmr.ncstream.MAGIC_VDATA",
    "سايفون_كدمر_نكستريم_MAGIC_VEND": "siphon.cdmr.ncstream.MAGIC_VEND",
    "سايفون_كدمر_نكستريم_MAGIC_داتاكوف": "siphon.cdmr.ncstream.MAGIC_DATACOV",
    "سايفون_كدمر_نكستريم_MAGIC_هيدير": "siphon.cdmr.ncstream.MAGIC_HEADER",
    "سايفون_كدمر_نكستريم_MAGIC_هيديركوف": "siphon.cdmr.ncstream.MAGIC_HEADERCOV",
}

IMPORT_MODULES = ['siphon', 'siphon.catalog', 'siphon.cdmr.cdmremote', 'siphon.cdmr.cdmremotefeature', 'siphon.cdmr.coveragedataset', 'siphon.cdmr.dataset', 'siphon.cdmr.ncStream_pb2', 'siphon.cdmr.ncstream', 'siphon.cdmr.xarray_support', 'siphon.http_util', 'siphon.metadata', 'siphon.ncss', 'siphon.ncss_dataset', 'siphon.radarserver', 'siphon.simplewebservice.acis', 'siphon.simplewebservice.iastate', 'siphon.simplewebservice.igra2', 'siphon.simplewebservice.ndbc', 'siphon.simplewebservice.wyoming']
IMPORT_CHECK = r"(?<![\w.])(?:siphon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIPHON_HELP = [
    "# siphon - بيانات THREDDS",
]

_SIPHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _siphon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIPHON_CONSTS:
        return SIPHON_CONSTS[word]
    if word in SIPHON_FUNCS:
        return SIPHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIPHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIPHON_TOKEN.sub(_siphon_replace, text)
