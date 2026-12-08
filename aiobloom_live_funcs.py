"""مولّد تلقائياً — مكتبة aiobloom_live لـ APL.

مكتبة aiobloom_live للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiobloom_live، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOBLOOM_LIVE_FUNCS = {
    "يوبلوم_ليف_بلوم_بلوم_صفّي": "aiobloom_live.bloom.BloomFilter",
    "يوبلوم_ليف_بلوم_بلوم_صفّي_أضف": "aiobloom_live.bloom.BloomFilter.add",
    "يوبلوم_ليف_بلوم_بلوم_صفّي_إلى_بايتات": "aiobloom_live.bloom.BloomFilter.to_bytes",
    "يوبلوم_ليف_بلوم_بلوم_صفّي_اتحاد": "aiobloom_live.bloom.BloomFilter.union",
    "يوبلوم_ليف_بلوم_بلوم_صفّي_انسخ": "aiobloom_live.bloom.BloomFilter.copy",
    "يوبلوم_ليف_بلوم_بلوم_صفّي_تقاطع": "aiobloom_live.bloom.BloomFilter.intersection",
    "يوبلوم_ليف_بلوم_بلوم_صفّي_توفيل": "aiobloom_live.bloom.BloomFilter.tofile",
    "يوبلوم_ليف_بلوم_بلوم_صفّي_توفيل_اسينك": "aiobloom_live.bloom.BloomFilter.tofile_async",
    "يوبلوم_ليف_بلوم_بلوم_صفّي_فروم_بايتات": "aiobloom_live.bloom.BloomFilter.from_bytes",
    "يوبلوم_ليف_بلوم_بلوم_صفّي_فرومفيل": "aiobloom_live.bloom.BloomFilter.fromfile",
    "يوبلوم_ليف_بلوم_بلوم_صفّي_فرومفيل_اسينك": "aiobloom_live.bloom.BloomFilter.fromfile_async",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي": "aiobloom_live.bloom.ScalableBloomFilter",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_أضف": "aiobloom_live.bloom.ScalableBloomFilter.add",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_إلى_بايتات": "aiobloom_live.bloom.ScalableBloomFilter.to_bytes",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_اتحاد": "aiobloom_live.bloom.ScalableBloomFilter.union",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_توفيل": "aiobloom_live.bloom.ScalableBloomFilter.tofile",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_توفيل_اسينك": "aiobloom_live.bloom.ScalableBloomFilter.tofile_async",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_فروم_بايتات": "aiobloom_live.bloom.ScalableBloomFilter.from_bytes",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_فرومفيل": "aiobloom_live.bloom.ScalableBloomFilter.fromfile",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_فرومفيل_اسينك": "aiobloom_live.bloom.ScalableBloomFilter.fromfile_async",
    "يوبلوم_ليف_بلوم_ماك_هاشفونكس": "aiobloom_live.bloom.make_hashfuncs",
    "يوبلوم_ليف_بينتشماركس_بويلد_صفّي": "aiobloom_live.benchmarks.build_filter",
    "يوبلوم_ليف_بينتشماركس_شغّل_اسينك_كثير": "aiobloom_live.benchmarks.run_async_many",
    "يوبلوم_ليف_بينتشماركس_شغّل_تزامن_كثير": "aiobloom_live.benchmarks.run_sync_many",
    "يوبلوم_ليف_بينتشماركس_مين": "aiobloom_live.benchmarks.main",
    "يوبلوم_ليف_بينتشماركس_وقت_اسينك_اقرأ": "aiobloom_live.benchmarks.time_async_read",
    "يوبلوم_ليف_بينتشماركس_وقت_اسينك_اكتب": "aiobloom_live.benchmarks.time_async_write",
    "يوبلوم_ليف_بينتشماركس_وقت_تزامن_اقرأ": "aiobloom_live.benchmarks.time_sync_read",
    "يوبلوم_ليف_بينتشماركس_وقت_تزامن_اكتب": "aiobloom_live.benchmarks.time_sync_write",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع": "aiobloom_live.test_aiobloom.TestUnionIntersection",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_اتحاد": "aiobloom_live.test_aiobloom.TestUnionIntersection.test_union",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_اتحاد_سكالابل_بلوم_صفّي": "aiobloom_live.test_aiobloom.TestUnionIntersection.test_union_scalable_bloom_filter",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_اتحاد_ك_فيل": "aiobloom_live.test_aiobloom.TestUnionIntersection.test_union_k_fail",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_اتحاد_كاباسيتي_فيل": "aiobloom_live.test_aiobloom.TestUnionIntersection.test_union_capacity_fail",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_تقاطع": "aiobloom_live.test_aiobloom.TestUnionIntersection.test_intersection",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_تقاطع_ك_فيل": "aiobloom_live.test_aiobloom.TestUnionIntersection.test_intersection_k_fail",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_تقاطع_كاباسيتي_فيل": "aiobloom_live.test_aiobloom.TestUnionIntersection.test_intersection_capacity_fail",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_سيرياليزاتيون": "aiobloom_live.test_aiobloom.TestSerialization",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_سيرياليزاتيون_تيست_سيرياليزاتيون": "aiobloom_live.test_aiobloom.TestSerialization.test_serialization",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_ماك_هاش_فونكس": "aiobloom_live.test_aiobloom.TestMakeHashFuncs",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_ماك_هاش_فونكس_تيست_ماك_هاشفونكس_ريتورنس_هاشفن": "aiobloom_live.test_aiobloom.TestMakeHashFuncs.test_make_hashfuncs_returns_hashfn",
    "يوبلوم_ليف_وتيلس_مدى_فن": "aiobloom_live.utils.range_fn",
    "يوبلوم_ليف_وتيلس_هل_نص_يو": "aiobloom_live.utils.is_string_io",
}

AIOBLOOM_LIVE_CONSTS = {
    "يوبلوم_ليف_بلوم_بلوم_صفّي_FILE_FMT": "aiobloom_live.bloom.BloomFilter.FILE_FMT",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_FILE_FMT": "aiobloom_live.bloom.ScalableBloomFilter.FILE_FMT",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_LARGE_SET_جروث": "aiobloom_live.bloom.ScalableBloomFilter.LARGE_SET_GROWTH",
    "يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_SMALL_SET_جروث": "aiobloom_live.bloom.ScalableBloomFilter.SMALL_SET_GROWTH",
    "يوبلوم_ليف_تيست_يوبلوم_تيست_سيرياليزاتيون_SIZE": "aiobloom_live.test_aiobloom.TestSerialization.SIZE",
}

IMPORT_MODULES = ['aiobloom_live', 'aiobloom_live.benchmarks', 'aiobloom_live.bloom', 'aiobloom_live.test_aiobloom', 'aiobloom_live.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aiobloom_live)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOBLOOM_LIVE_HELP = [
    "# aiobloom_live - مكتبة aiobloom_live للغة APL",
]

_AIOBLOOM_LIVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiobloom_live_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOBLOOM_LIVE_CONSTS:
        return AIOBLOOM_LIVE_CONSTS[word]
    if word in AIOBLOOM_LIVE_FUNCS:
        return AIOBLOOM_LIVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOBLOOM_LIVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOBLOOM_LIVE_TOKEN.sub(_aiobloom_live_replace, text)
