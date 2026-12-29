Last updated: 2026-12-07

# مكتبة herbie_data للغة APL

مكتبة herbie للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `herbie`.

## التثبيت

```
عمار مكتبة تحميل herbie_data
```

أو من داخل مشروعك:

```apl
استورد herbie
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `herbie`، فلازم تكون متسطبة:

```
pip install herbie-data
```

## الكلمات اللي بتضيفها

**119 عنصراً عربياً** (الدوال: 114، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هيربي_اكسيسورس_أضف_بروج_معلومات` | `herbie.accessors.add_proj_info` | دالة |
| `هيربي_اكسيسورس_هيربي_اكسيسور` | `herbie.accessors.HerbieAccessor` | دالة |
| `هيربي_اكسيسورس_هيربي_اكسيسور_إلى_180` | `herbie.accessors.HerbieAccessor.to_180` | دالة |
| `هيربي_اكسيسورس_هيربي_اكسيسور_إلى_360` | `herbie.accessors.HerbieAccessor.to_360` | دالة |
| `هيربي_اكسيسورس_هيربي_اكسيسور_بلوت` | `herbie.accessors.HerbieAccessor.plot` | دالة |
| `هيربي_اكسيسورس_هيربي_اكسيسور_بوليجون` | `herbie.accessors.HerbieAccessor.polygon` | دالة |
| `هيربي_اكسيسورس_هيربي_اكسيسور_بيك_بوينتس` | `herbie.accessors.HerbieAccessor.pick_points` | دالة |
| `هيربي_اكسيسورس_هيربي_اكسيسور_كرس` | `herbie.accessors.HerbieAccessor.crs` | دالة |
| `هيربي_اكسيسورس_هيربي_اكسيسور_نيريست_بوينتس` | `herbie.accessors.HerbieAccessor.nearest_points` | دالة |
| `هيربي_اكسيسورس_هيربي_اكسيسور_ويث_ويند` | `herbie.accessors.HerbieAccessor.with_wind` | دالة |
| `هيربي_بيك_بوينتس_أضف_بوينت_كورديناتيس` | `herbie.pick_points.add_point_coordinates` | دالة |
| `هيربي_بيك_بوينتس_إنشاء_بال_تري` | `herbie.pick_points.create_ball_tree` | دالة |
| `هيربي_بيك_بوينتس_اجريجات_ريسولتس` | `herbie.pick_points.aggregate_results` | دالة |
| `هيربي_بيك_بوينتس_بريبار_بوينت_بيانات` | `herbie.pick_points.prepare_point_data` | دالة |
| `هيربي_بيك_بوينتس_جريد_بوينت_بيكير` | `herbie.pick_points.GridPointPicker` | دالة |
| `هيربي_بيك_بوينتس_جريد_بوينت_بيكير_بيك_بوينتس` | `herbie.pick_points.GridPointPicker.pick_points` | دالة |
| `هيربي_بيك_بوينتس_جلب_كوردينات` | `herbie.pick_points.get_coordinate` | دالة |
| `هيربي_بيك_بوينتس_حمّل_بال_تري` | `herbie.pick_points.load_ball_tree` | دالة |
| `هيربي_بيك_بوينتس_ديتيرمين_ك` | `herbie.pick_points.determine_k` | دالة |
| `هيربي_بيك_بوينتس_فاليدات_بوينتس` | `herbie.pick_points.validate_points` | دالة |
| `هيربي_بيك_بوينتس_كومبوت_ويغتيد_متوسط` | `herbie.pick_points.compute_weighted_mean` | دالة |
| `هيربي_بينت_AQI_بم_25` | `herbie.paint.AQIPm25` | دالة |
| `هيربي_بينت_AQI_وزون` | `herbie.paint.AQIOzone` | دالة |
| `هيربي_بينت_NCAR_بروبابيليتي` | `herbie.paint.NCARProbability` | دالة |
| `هيربي_بينت_NWS_بروبابيليتي_من_بريسيبيتاتيون` | `herbie.paint.NWSProbabilityOfPrecipitation` | دالة |
| `هيربي_بينت_NWS_بروبابيليتي_من_بريسيبيتاتيون_سنو` | `herbie.paint.NWSProbabilityOfPrecipitationSnow` | دالة |
| `هيربي_بينت_NWS_بروبابيليتي_من_بريسيبيتاتيون_يك` | `herbie.paint.NWSProbabilityOfPrecipitationIce` | دالة |
| `هيربي_بينت_NWS_بريسيبيتاتيون` | `herbie.paint.NWSPrecipitation` | دالة |
| `هيربي_بينت_NWS_بريسيبيتاتيون_سنو` | `herbie.paint.NWSPrecipitationSnow` | دالة |
| `هيربي_بينت_NWS_بريسيبيتاتيون_يك` | `herbie.paint.NWSPrecipitationIce` | دالة |
| `هيربي_بينت_NWS_تيمبيراتور` | `herbie.paint.NWSTemperature` | دالة |
| `هيربي_بينت_NWS_ديو_بوينت_تيمبيراتور` | `herbie.paint.NWSDewPointTemperature` | دالة |
| `هيربي_بينت_NWS_ريلاتيف_هوميديتي` | `herbie.paint.NWSRelativeHumidity` | دالة |
| `هيربي_بينت_NWS_كلاود_كوفير` | `herbie.paint.NWSCloudCover` | دالة |
| `هيربي_بينت_NWS_هيت_فهرس` | `herbie.paint.NWSHeatIndex` | دالة |
| `هيربي_بينت_NWS_واف_هيغت` | `herbie.paint.NWSWaveHeight` | دالة |
| `هيربي_بينت_NWS_ويند_تشيل` | `herbie.paint.NWSWindChill` | دالة |
| `هيربي_بينت_NWS_ويند_سبيد` | `herbie.paint.NWSWindSpeed` | دالة |
| `هيربي_بينت_رادار_راديال_فيلوسيتي` | `herbie.paint.RadarRadialVelocity` | دالة |
| `هيربي_بينت_رادار_ريفليكتيفيتي` | `herbie.paint.RadarReflectivity` | دالة |
| `هيربي_بينت_سويل16` | `herbie.paint.SOIL16` | دالة |
| `هيربي_بينت_لاند_برون` | `herbie.paint.LandBrown` | دالة |
| `هيربي_بينت_لاند_تان` | `herbie.paint.LandTan` | دالة |
| `هيربي_بينت_لاند_جرين` | `herbie.paint.LandGreen` | دالة |
| `هيربي_بينت_ماك_كوستوم_كمابس` | `herbie.paint.make_custom_cmaps` | دالة |
| `هيربي_بينت_موديس21` | `herbie.paint.MODIS21` | دالة |
| `هيربي_بينت_هيربي_بلاك` | `herbie.paint.HerbieBlack` | دالة |
| `هيربي_بينت_هيربي_تان` | `herbie.paint.HerbieTan` | دالة |
| `هيربي_بينت_هيربي_وهيت` | `herbie.paint.HerbieWhite` | دالة |
| `هيربي_بينت_واتير` | `herbie.paint.Water` | دالة |
| `هيربي_بينت_وسجس24` | `herbie.paint.USGS24` | دالة |
| `هيربي_فاست_فاست_هيربي` | `herbie.fast.FastHerbie` | دالة |
| `هيربي_فاست_فاست_هيربي_دف` | `herbie.fast.FastHerbie.df` | دالة |
| `هيربي_فاست_فاست_هيربي_دونلود` | `herbie.fast.FastHerbie.download` | دالة |
| `هيربي_فاست_فاست_هيربي_كساري` | `herbie.fast.FastHerbie.xarray` | دالة |
| `هيربي_فاست_فاست_هيربي_ينفينتوري` | `herbie.fast.FastHerbie.inventory` | دالة |
| `هيربي_فاست_هيربي_لاتيست` | `herbie.fast.Herbie_latest` | دالة |
| `هيربي_كرس_جلب_كف_كرس` | `herbie.crs.get_cf_crs` | دالة |
| `هيربي_كلي_ريسولف_داتيس_اند_فكسكس` | `herbie.cli.resolve_dates_and_fxx` | دالة |
| `هيربي_كلي_كمد_بلوت` | `herbie.cli.cmd_plot` | دالة |
| `هيربي_كلي_كمد_بيانات` | `herbie.cli.cmd_data` | دالة |
| `هيربي_كلي_كمد_دونلود` | `herbie.cli.cmd_download` | دالة |
| `هيربي_كلي_كمد_ساورسيس` | `herbie.cli.cmd_sources` | دالة |
| `هيربي_كلي_كمد_فهرس` | `herbie.cli.cmd_index` | دالة |
| `هيربي_كلي_كمد_ينفينتوري` | `herbie.cli.cmd_inventory` | دالة |
| `هيربي_كلي_كوستوم_هيلب_فورماتير` | `herbie.cli.CustomHelpFormatter` | دالة |
| `هيربي_كلي_كومون_ارجومينتس` | `herbie.cli.common_arguments` | دالة |
| `هيربي_كلي_مين` | `herbie.cli.main` | دالة |
| `هيربي_كور_إنشاء_فهرس_فيليس` | `herbie.core.create_index_files` | دالة |
| `هيربي_كور_دونلود_ويث_ريكويستس` | `herbie.core.download_with_requests` | دالة |
| `هيربي_كور_هيربي` | `herbie.core.Herbie` | دالة |
| `هيربي_كور_هيربي_تيرين` | `herbie.core.Herbie.terrain` | دالة |
| `هيربي_كور_هيربي_تيل_مي_يفيريثينج` | `herbie.core.Herbie.tell_me_everything` | دالة |
| `هيربي_كور_هيربي_جد_جريب` | `herbie.core.Herbie.find_grib` | دالة |
| `هيربي_كور_هيربي_جد_يدكس` | `herbie.core.Herbie.find_idx` | دالة |
| `هيربي_كور_هيربي_جلب_لوكال_فهرس_ملف_مسار` | `herbie.core.Herbie.get_localIndexFilePath` | دالة |
| `هيربي_كور_هيربي_جلب_لوكال_ملف_مسار` | `herbie.core.Herbie.get_localFilePath` | دالة |
| `هيربي_كور_هيربي_دونلود` | `herbie.core.Herbie.download` | دالة |
| `هيربي_كور_هيربي_فهرس_اس_داتافرام` | `herbie.core.Herbie.index_as_dataframe` | دالة |
| `هيربي_كور_هيربي_كساري` | `herbie.core.Herbie.xarray` | دالة |
| `هيربي_كور_هيربي_هيلب` | `herbie.core.Herbie.help` | دالة |
| `هيربي_كور_هيربي_ينفينتوري` | `herbie.core.Herbie.inventory` | دالة |
| `هيربي_كور_وجريب_2_يدكس` | `herbie.core.wgrib2_idx` | دالة |
| `هيربي_لاتيست_هيربي_انتظار` | `herbie.latest.HerbieWait` | دالة |
| `هيربي_لاتيست_هيربي_لاتيست` | `herbie.latest.HerbieLatest` | دالة |
| `هيربي_موديلس_لوكال_موديل_1` | `herbie.models.local.model1` | دالة |
| `هيربي_موديلس_لوكال_موديل_1_تيمبلات` | `herbie.models.local.model1.template` | دالة |
| `هيربي_موديلس_لوكال_موديل_2` | `herbie.models.local.model2` | دالة |
| `هيربي_موديلس_لوكال_موديل_2_تيمبلات` | `herbie.models.local.model2.template` | دالة |
| `هيربي_موديلس_هافس_ستورمس` | `herbie.models.hafs.Storms` | دالة |
| `هيربي_موديلس_هافس_ستورمس_اسم_إلى_يد` | `herbie.models.hafs.Storms.name_to_id` | دالة |
| `هيربي_موديلس_هافس_ستورمس_يد_إلى_اسم` | `herbie.models.hafs.Storms.id_to_name` | دالة |
| `هيربي_موديلس_هافس_هافسا` | `herbie.models.hafs.hafsa` | دالة |
| `هيربي_موديلس_هافس_هافسا_تيمبلات` | `herbie.models.hafs.hafsa.template` | دالة |
| `هيربي_موديلس_هافس_هافسب` | `herbie.models.hafs.hafsb` | دالة |
| `هيربي_موديلس_هافس_هافسب_تيمبلات` | `herbie.models.hafs.hafsb.template` | دالة |
| `هيربي_موديلس_وسنافي_نافجيم_جوداي` | `herbie.models.usnavy.navgem_godae` | دالة |
| `هيربي_موديلس_وسنافي_نافجيم_جوداي_تيمبلات` | `herbie.models.usnavy.navgem_godae.template` | دالة |
| `هيربي_موديلس_وسنافي_نافجيم_نومادس` | `herbie.models.usnavy.navgem_nomads` | دالة |
| `هيربي_موديلس_وسنافي_نافجيم_نومادس_تيمبلات` | `herbie.models.usnavy.navgem_nomads.template` | دالة |
| `هيربي_موديلس_وسنافي_نوجابس_نسي` | `herbie.models.usnavy.nogaps_ncei` | دالة |
| `هيربي_موديلس_وسنافي_نوجابس_نسي_تيمبلات` | `herbie.models.usnavy.nogaps_ncei.template` | دالة |
| `هيربي_موديلس_يكموف_ليفيل_فيليس` | `herbie.models.ecmwf.level_files` | دالة |
| `هيربي_موديلس_يكموف_يفس` | `herbie.models.ecmwf.aifs` | دالة |
| `هيربي_موديلس_يكموف_يفس_2` | `herbie.models.ecmwf.ifs` | دالة |
| `هيربي_موديلس_يكموف_يفس_تيمبلات` | `herbie.models.ecmwf.aifs.template` | دالة |
| `هيربي_موديلس_يكموف_يفس_تيمبلات_2` | `herbie.models.ecmwf.ifs.template` | دالة |
| `هيربي_ميسك_ANSI` | `herbie.misc.ANSI` | دالة |
| `هيربي_ميسك_برينت_ريتش` | `herbie.misc.print_rich` | دالة |
| `هيربي_ميسك_ريتش_هيربي` | `herbie.misc.rich_herbie` | دالة |
| `هيربي_ميسك_هك` | `herbie.misc.hc` | دالة |
| `هيربي_ميسك_هيربي_لوجو` | `herbie.misc.HerbieLogo` | دالة |
| `هيربي_ميسك_هيربي_لوجو_2` | `herbie.misc.HerbieLogo2` | دالة |
| `هيربي_نيريست_بوينتس_نيريست_بوينتس` | `herbie.nearest_points.nearest_points` | دالة |
| `هيربي_بيك_بوينتس_جريد_بوينت_بيكير_EARTH_راديوس_KM` | `herbie.pick_points.GridPointPicker.EARTH_RADIUS_KM` | ثابت |
| `هيربي_بيك_بوينتس_سكليرن_افيلابل` | `herbie.pick_points.SKLEARN_AVAILABLE` | ثابت |
| `هيربي_كور_AZURE_SAS_SIGN_يندبوينت` | `herbie.core.AZURE_SAS_SIGN_ENDPOINT` | ثابت |
| `هيربي_موديلس_HELP` | `herbie.models.HELP` | ثابت |
| `هيربي_ميسك_ANSI_ESC` | `herbie.misc.ANSI.ESC` | ثابت |
