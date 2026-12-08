"""مولّد تلقائياً — مكتبة pyadsb لـ APL.

مكتبة adsb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adsb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYADSB_FUNCS = {
    "ادسب_ادسب_ادسب": "adsb.adsb.Adsb",
    "ادسب_ادسب_ادسب_بارس": "adsb.adsb.Adsb.parse",
    "ادسب_ادسب_ادسب_بيانات": "adsb.adsb.AdsbData",
    "ادسب_ادسب_ادسب_بيانات_ينكود": "adsb.adsb.AdsbData.encode",
    "ادسب_ادسب_ادسب_ينكود": "adsb.adsb.Adsb.encode",
    "ادسب_ادسب_تارجيت_حالة_ستاتوس": "adsb.adsb.TargetStateStatus",
    "ادسب_ادسب_تارجيت_حالة_ستاتوس_بارس": "adsb.adsb.TargetStateStatus.parse",
    "ادسب_ادسب_تارجيت_حالة_ستاتوس_ينكود": "adsb.adsb.TargetStateStatus.encode",
    "ادسب_ادسب_سورفاك_بوسيتيون": "adsb.adsb.SurfacePosition",
    "ادسب_ادسب_سورفاك_بوسيتيون_بارس": "adsb.adsb.SurfacePosition.parse",
    "ادسب_ادسب_سورفاك_بوسيتيون_ينكود": "adsb.adsb.SurfacePosition.encode",
    "ادسب_ادسب_ونكنون": "adsb.adsb.Unknown",
    "ادسب_ادسب_ونكنون_بارس": "adsb.adsb.Unknown.parse",
    "ادسب_ادسب_ونكنون_ينكود": "adsb.adsb.Unknown.encode",
    "ادسب_ادسب_يربورن_بوسيتيون": "adsb.adsb.AirbornePosition",
    "ادسب_ادسب_يربورن_بوسيتيون_التيتود": "adsb.adsb.AirbornePosition.altitude",
    "ادسب_ادسب_يربورن_بوسيتيون_بارس": "adsb.adsb.AirbornePosition.parse",
    "ادسب_ادسب_يربورن_بوسيتيون_بوسيتيون": "adsb.adsb.AirbornePosition.position",
    "ادسب_ادسب_يربورن_بوسيتيون_نل": "adsb.adsb.AirbornePosition.nl",
    "ادسب_ادسب_يربورن_بوسيتيون_ينكود": "adsb.adsb.AirbornePosition.encode",
    "ادسب_ادسب_يربورن_فيلوسيتيس": "adsb.adsb.AirborneVelocities",
    "ادسب_ادسب_يربورن_فيلوسيتيس_التيتود_معدل": "adsb.adsb.AirborneVelocities.altitude_rate",
    "ادسب_ادسب_يربورن_فيلوسيتيس_بارس": "adsb.adsb.AirborneVelocities.parse",
    "ادسب_ادسب_يربورن_فيلوسيتيس_سبيد": "adsb.adsb.AirborneVelocities.speed",
    "ادسب_ادسب_يربورن_فيلوسيتيس_هيدينج": "adsb.adsb.AirborneVelocities.heading",
    "ادسب_ادسب_يربورن_فيلوسيتيس_ينكود": "adsb.adsb.AirborneVelocities.encode",
    "ادسب_ادسب_يركرافت_ستاتوس": "adsb.adsb.AircraftStatus",
    "ادسب_ادسب_يركرافت_ستاتوس_بارس": "adsb.adsb.AircraftStatus.parse",
    "ادسب_ادسب_يركرافت_ستاتوس_ينكود": "adsb.adsb.AircraftStatus.encode",
    "ادسب_ادسب_يركرافت_وبيراتيون_ستاتوس": "adsb.adsb.AircraftOperationStatus",
    "ادسب_ادسب_يركرافت_وبيراتيون_ستاتوس_بارس": "adsb.adsb.AircraftOperationStatus.parse",
    "ادسب_ادسب_يركرافت_وبيراتيون_ستاتوس_ينكود": "adsb.adsb.AircraftOperationStatus.encode",
    "ادسب_ادسب_يركرافت_يد": "adsb.adsb.AircraftId",
    "ادسب_ادسب_يركرافت_يد_بارس": "adsb.adsb.AircraftId.parse",
    "ادسب_ادسب_يركرافت_يد_ينكود": "adsb.adsb.AircraftId.encode",
    "ادسب_تراكير_تراكير": "adsb.tracker.Tracker",
    "ادسب_تراكير_تراكير_بروسيس": "adsb.tracker.Tracker.process",
    "ادسب_تراكير_تيست": "adsb.tracker.test",
    "ادسب_تراكير_فيهيكل": "adsb.tracker.Vehicle",
    "ادسب_تراكير_فيهيكل_بروسيس": "adsb.tracker.Vehicle.process",
    "ادسب_كرك_كرك": "adsb.crc.crc",
    "ادسب_هيلبيرس_كونتينير_قاموس": "adsb.helpers.ContainerDict",
}

PYADSB_CONSTS = {
    "ادسب_ادسب_ادسب_DF": "adsb.adsb.Adsb.DF",
    "ادسب_ادسب_يربورن_بوسيتيون_NZ": "adsb.adsb.AirbornePosition.NZ",
    "ادسب_كرك_CRC_جينيراتور": "adsb.crc.CRC_GENERATOR",
}

IMPORT_MODULES = ['adsb', 'adsb.adsb', 'adsb.crc', 'adsb.helpers', 'adsb.tracker']
IMPORT_CHECK = r"(?<![\w.])(?:adsb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYADSB_HELP = [
    "# pyadsb - مكتبة adsb للغة APL",
]

_PYADSB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyadsb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYADSB_CONSTS:
        return PYADSB_CONSTS[word]
    if word in PYADSB_FUNCS:
        return PYADSB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYADSB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYADSB_TOKEN.sub(_pyadsb_replace, text)
