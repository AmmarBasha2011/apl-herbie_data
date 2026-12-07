"""مولّد تلقائياً — مكتبة herbie_data لـ APL.

مكتبة herbie للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية herbie، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HERBIE_DATA_FUNCS = {
    "هيربي_اكسيسورس_أضف_بروج_معلومات": "herbie.accessors.add_proj_info",
    "هيربي_اكسيسورس_هيربي_اكسيسور": "herbie.accessors.HerbieAccessor",
    "هيربي_اكسيسورس_هيربي_اكسيسور_إلى_180": "herbie.accessors.HerbieAccessor.to_180",
    "هيربي_اكسيسورس_هيربي_اكسيسور_إلى_360": "herbie.accessors.HerbieAccessor.to_360",
    "هيربي_اكسيسورس_هيربي_اكسيسور_بلوت": "herbie.accessors.HerbieAccessor.plot",
    "هيربي_اكسيسورس_هيربي_اكسيسور_بوليجون": "herbie.accessors.HerbieAccessor.polygon",
    "هيربي_اكسيسورس_هيربي_اكسيسور_بيك_بوينتس": "herbie.accessors.HerbieAccessor.pick_points",
    "هيربي_اكسيسورس_هيربي_اكسيسور_كرس": "herbie.accessors.HerbieAccessor.crs",
    "هيربي_اكسيسورس_هيربي_اكسيسور_نيريست_بوينتس": "herbie.accessors.HerbieAccessor.nearest_points",
    "هيربي_اكسيسورس_هيربي_اكسيسور_ويث_ويند": "herbie.accessors.HerbieAccessor.with_wind",
    "هيربي_بيك_بوينتس_أضف_بوينت_كورديناتيس": "herbie.pick_points.add_point_coordinates",
    "هيربي_بيك_بوينتس_إنشاء_بال_تري": "herbie.pick_points.create_ball_tree",
    "هيربي_بيك_بوينتس_اجريجات_ريسولتس": "herbie.pick_points.aggregate_results",
    "هيربي_بيك_بوينتس_بريبار_بوينت_بيانات": "herbie.pick_points.prepare_point_data",
    "هيربي_بيك_بوينتس_جريد_بوينت_بيكير": "herbie.pick_points.GridPointPicker",
    "هيربي_بيك_بوينتس_جريد_بوينت_بيكير_بيك_بوينتس": "herbie.pick_points.GridPointPicker.pick_points",
    "هيربي_بيك_بوينتس_جلب_كوردينات": "herbie.pick_points.get_coordinate",
    "هيربي_بيك_بوينتس_حمّل_بال_تري": "herbie.pick_points.load_ball_tree",
    "هيربي_بيك_بوينتس_ديتيرمين_ك": "herbie.pick_points.determine_k",
    "هيربي_بيك_بوينتس_فاليدات_بوينتس": "herbie.pick_points.validate_points",
    "هيربي_بيك_بوينتس_كومبوت_ويغتيد_متوسط": "herbie.pick_points.compute_weighted_mean",
    "هيربي_بينت_AQI_بم_25": "herbie.paint.AQIPm25",
    "هيربي_بينت_AQI_وزون": "herbie.paint.AQIOzone",
    "هيربي_بينت_NCAR_بروبابيليتي": "herbie.paint.NCARProbability",
    "هيربي_بينت_NWS_بروبابيليتي_من_بريسيبيتاتيون": "herbie.paint.NWSProbabilityOfPrecipitation",
    "هيربي_بينت_NWS_بروبابيليتي_من_بريسيبيتاتيون_سنو": "herbie.paint.NWSProbabilityOfPrecipitationSnow",
    "هيربي_بينت_NWS_بروبابيليتي_من_بريسيبيتاتيون_يك": "herbie.paint.NWSProbabilityOfPrecipitationIce",
    "هيربي_بينت_NWS_بريسيبيتاتيون": "herbie.paint.NWSPrecipitation",
    "هيربي_بينت_NWS_بريسيبيتاتيون_سنو": "herbie.paint.NWSPrecipitationSnow",
    "هيربي_بينت_NWS_بريسيبيتاتيون_يك": "herbie.paint.NWSPrecipitationIce",
    "هيربي_بينت_NWS_تيمبيراتور": "herbie.paint.NWSTemperature",
    "هيربي_بينت_NWS_ديو_بوينت_تيمبيراتور": "herbie.paint.NWSDewPointTemperature",
    "هيربي_بينت_NWS_ريلاتيف_هوميديتي": "herbie.paint.NWSRelativeHumidity",
    "هيربي_بينت_NWS_كلاود_كوفير": "herbie.paint.NWSCloudCover",
    "هيربي_بينت_NWS_هيت_فهرس": "herbie.paint.NWSHeatIndex",
    "هيربي_بينت_NWS_واف_هيغت": "herbie.paint.NWSWaveHeight",
    "هيربي_بينت_NWS_ويند_تشيل": "herbie.paint.NWSWindChill",
    "هيربي_بينت_NWS_ويند_سبيد": "herbie.paint.NWSWindSpeed",
    "هيربي_بينت_رادار_راديال_فيلوسيتي": "herbie.paint.RadarRadialVelocity",
    "هيربي_بينت_رادار_ريفليكتيفيتي": "herbie.paint.RadarReflectivity",
    "هيربي_بينت_سويل16": "herbie.paint.SOIL16",
    "هيربي_بينت_لاند_برون": "herbie.paint.LandBrown",
    "هيربي_بينت_لاند_تان": "herbie.paint.LandTan",
    "هيربي_بينت_لاند_جرين": "herbie.paint.LandGreen",
    "هيربي_بينت_ماك_كوستوم_كمابس": "herbie.paint.make_custom_cmaps",
    "هيربي_بينت_موديس21": "herbie.paint.MODIS21",
    "هيربي_بينت_هيربي_بلاك": "herbie.paint.HerbieBlack",
    "هيربي_بينت_هيربي_تان": "herbie.paint.HerbieTan",
    "هيربي_بينت_هيربي_وهيت": "herbie.paint.HerbieWhite",
    "هيربي_بينت_واتير": "herbie.paint.Water",
    "هيربي_بينت_وسجس24": "herbie.paint.USGS24",
    "هيربي_فاست_فاست_هيربي": "herbie.fast.FastHerbie",
    "هيربي_فاست_فاست_هيربي_دف": "herbie.fast.FastHerbie.df",
    "هيربي_فاست_فاست_هيربي_دونلود": "herbie.fast.FastHerbie.download",
    "هيربي_فاست_فاست_هيربي_كساري": "herbie.fast.FastHerbie.xarray",
    "هيربي_فاست_فاست_هيربي_ينفينتوري": "herbie.fast.FastHerbie.inventory",
    "هيربي_فاست_هيربي_لاتيست": "herbie.fast.Herbie_latest",
    "هيربي_كرس_جلب_كف_كرس": "herbie.crs.get_cf_crs",
    "هيربي_كلي_ريسولف_داتيس_اند_فكسكس": "herbie.cli.resolve_dates_and_fxx",
    "هيربي_كلي_كمد_بلوت": "herbie.cli.cmd_plot",
    "هيربي_كلي_كمد_بيانات": "herbie.cli.cmd_data",
    "هيربي_كلي_كمد_دونلود": "herbie.cli.cmd_download",
    "هيربي_كلي_كمد_ساورسيس": "herbie.cli.cmd_sources",
    "هيربي_كلي_كمد_فهرس": "herbie.cli.cmd_index",
    "هيربي_كلي_كمد_ينفينتوري": "herbie.cli.cmd_inventory",
    "هيربي_كلي_كوستوم_هيلب_فورماتير": "herbie.cli.CustomHelpFormatter",
    "هيربي_كلي_كومون_ارجومينتس": "herbie.cli.common_arguments",
    "هيربي_كلي_مين": "herbie.cli.main",
    "هيربي_كور_إنشاء_فهرس_فيليس": "herbie.core.create_index_files",
    "هيربي_كور_دونلود_ويث_ريكويستس": "herbie.core.download_with_requests",
    "هيربي_كور_هيربي": "herbie.core.Herbie",
    "هيربي_كور_هيربي_تيرين": "herbie.core.Herbie.terrain",
    "هيربي_كور_هيربي_تيل_مي_يفيريثينج": "herbie.core.Herbie.tell_me_everything",
    "هيربي_كور_هيربي_جد_جريب": "herbie.core.Herbie.find_grib",
    "هيربي_كور_هيربي_جد_يدكس": "herbie.core.Herbie.find_idx",
    "هيربي_كور_هيربي_جلب_لوكال_فهرس_ملف_مسار": "herbie.core.Herbie.get_localIndexFilePath",
    "هيربي_كور_هيربي_جلب_لوكال_ملف_مسار": "herbie.core.Herbie.get_localFilePath",
    "هيربي_كور_هيربي_دونلود": "herbie.core.Herbie.download",
    "هيربي_كور_هيربي_فهرس_اس_داتافرام": "herbie.core.Herbie.index_as_dataframe",
    "هيربي_كور_هيربي_كساري": "herbie.core.Herbie.xarray",
    "هيربي_كور_هيربي_هيلب": "herbie.core.Herbie.help",
    "هيربي_كور_هيربي_ينفينتوري": "herbie.core.Herbie.inventory",
    "هيربي_كور_وجريب_2_يدكس": "herbie.core.wgrib2_idx",
    "هيربي_لاتيست_هيربي_انتظار": "herbie.latest.HerbieWait",
    "هيربي_لاتيست_هيربي_لاتيست": "herbie.latest.HerbieLatest",
    "هيربي_موديلس_لوكال_موديل_1": "herbie.models.local.model1",
    "هيربي_موديلس_لوكال_موديل_1_تيمبلات": "herbie.models.local.model1.template",
    "هيربي_موديلس_لوكال_موديل_2": "herbie.models.local.model2",
    "هيربي_موديلس_لوكال_موديل_2_تيمبلات": "herbie.models.local.model2.template",
    "هيربي_موديلس_هافس_ستورمس": "herbie.models.hafs.Storms",
    "هيربي_موديلس_هافس_ستورمس_اسم_إلى_يد": "herbie.models.hafs.Storms.name_to_id",
    "هيربي_موديلس_هافس_ستورمس_يد_إلى_اسم": "herbie.models.hafs.Storms.id_to_name",
    "هيربي_موديلس_هافس_هافسا": "herbie.models.hafs.hafsa",
    "هيربي_موديلس_هافس_هافسا_تيمبلات": "herbie.models.hafs.hafsa.template",
    "هيربي_موديلس_هافس_هافسب": "herbie.models.hafs.hafsb",
    "هيربي_موديلس_هافس_هافسب_تيمبلات": "herbie.models.hafs.hafsb.template",
    "هيربي_موديلس_وسنافي_نافجيم_جوداي": "herbie.models.usnavy.navgem_godae",
    "هيربي_موديلس_وسنافي_نافجيم_جوداي_تيمبلات": "herbie.models.usnavy.navgem_godae.template",
    "هيربي_موديلس_وسنافي_نافجيم_نومادس": "herbie.models.usnavy.navgem_nomads",
    "هيربي_موديلس_وسنافي_نافجيم_نومادس_تيمبلات": "herbie.models.usnavy.navgem_nomads.template",
    "هيربي_موديلس_وسنافي_نوجابس_نسي": "herbie.models.usnavy.nogaps_ncei",
    "هيربي_موديلس_وسنافي_نوجابس_نسي_تيمبلات": "herbie.models.usnavy.nogaps_ncei.template",
    "هيربي_موديلس_يكموف_ليفيل_فيليس": "herbie.models.ecmwf.level_files",
    "هيربي_موديلس_يكموف_يفس": "herbie.models.ecmwf.aifs",
    "هيربي_موديلس_يكموف_يفس_2": "herbie.models.ecmwf.ifs",
    "هيربي_موديلس_يكموف_يفس_تيمبلات": "herbie.models.ecmwf.aifs.template",
    "هيربي_موديلس_يكموف_يفس_تيمبلات_2": "herbie.models.ecmwf.ifs.template",
    "هيربي_ميسك_ANSI": "herbie.misc.ANSI",
    "هيربي_ميسك_برينت_ريتش": "herbie.misc.print_rich",
    "هيربي_ميسك_ريتش_هيربي": "herbie.misc.rich_herbie",
    "هيربي_ميسك_هك": "herbie.misc.hc",
    "هيربي_ميسك_هيربي_لوجو": "herbie.misc.HerbieLogo",
    "هيربي_ميسك_هيربي_لوجو_2": "herbie.misc.HerbieLogo2",
    "هيربي_نيريست_بوينتس_نيريست_بوينتس": "herbie.nearest_points.nearest_points",
}

HERBIE_DATA_CONSTS = {
    "هيربي_بيك_بوينتس_جريد_بوينت_بيكير_EARTH_راديوس_KM": "herbie.pick_points.GridPointPicker.EARTH_RADIUS_KM",
    "هيربي_بيك_بوينتس_سكليرن_افيلابل": "herbie.pick_points.SKLEARN_AVAILABLE",
    "هيربي_كور_AZURE_SAS_SIGN_يندبوينت": "herbie.core.AZURE_SAS_SIGN_ENDPOINT",
    "هيربي_موديلس_HELP": "herbie.models.HELP",
    "هيربي_ميسك_ANSI_ESC": "herbie.misc.ANSI.ESC",
}

IMPORT_MODULES = ['herbie', 'herbie.accessors', 'herbie.cli', 'herbie.core', 'herbie.crs', 'herbie.fast', 'herbie.latest', 'herbie.misc', 'herbie.models', 'herbie.models.cfs', 'herbie.models.ecmwf', 'herbie.models.gdps', 'herbie.models.gefs', 'herbie.models.geps', 'herbie.models.gfs', 'herbie.models.hafs', 'herbie.models.hiresw', 'herbie.models.hrdps', 'herbie.models.href', 'herbie.models.hrrr', 'herbie.models.local', 'herbie.models.nam', 'herbie.models.nbm', 'herbie.models.nexrad', 'herbie.models.rap', 'herbie.models.rdps', 'herbie.models.refs', 'herbie.models.reps', 'herbie.models.rrfs', 'herbie.models.rtma', 'herbie.models.urma', 'herbie.models.usnavy', 'herbie.nearest_points', 'herbie.paint', 'herbie.pick_points', 'herbie.show_versions', 'herbie.wgrib2']
IMPORT_CHECK = r"(?<![\w.])(?:herbie)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HERBIE_DATA_HELP = [
    "# herbie_data - مكتبة herbie للغة APL",
]

_HERBIE_DATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _herbie_data_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HERBIE_DATA_CONSTS:
        return HERBIE_DATA_CONSTS[word]
    if word in HERBIE_DATA_FUNCS:
        return HERBIE_DATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HERBIE_DATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HERBIE_DATA_TOKEN.sub(_herbie_data_replace, text)
