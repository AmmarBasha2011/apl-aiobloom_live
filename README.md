Last updated: 2026-12-08

# مكتبة aiobloom_live للغة APL

مكتبة aiobloom_live للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiobloom_live`.

## التثبيت

```
عمار مكتبة تحميل aiobloom_live
```

أو من داخل مشروعك:

```apl
استورد aiobloom_live
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiobloom_live`، فلازم تكون متسطبة:

```
pip install aiobloom_live
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 43، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوبلوم_ليف_بلوم_بلوم_صفّي` | `aiobloom_live.bloom.BloomFilter` | دالة |
| `يوبلوم_ليف_بلوم_بلوم_صفّي_أضف` | `aiobloom_live.bloom.BloomFilter.add` | دالة |
| `يوبلوم_ليف_بلوم_بلوم_صفّي_إلى_بايتات` | `aiobloom_live.bloom.BloomFilter.to_bytes` | دالة |
| `يوبلوم_ليف_بلوم_بلوم_صفّي_اتحاد` | `aiobloom_live.bloom.BloomFilter.union` | دالة |
| `يوبلوم_ليف_بلوم_بلوم_صفّي_انسخ` | `aiobloom_live.bloom.BloomFilter.copy` | دالة |
| `يوبلوم_ليف_بلوم_بلوم_صفّي_تقاطع` | `aiobloom_live.bloom.BloomFilter.intersection` | دالة |
| `يوبلوم_ليف_بلوم_بلوم_صفّي_توفيل` | `aiobloom_live.bloom.BloomFilter.tofile` | دالة |
| `يوبلوم_ليف_بلوم_بلوم_صفّي_توفيل_اسينك` | `aiobloom_live.bloom.BloomFilter.tofile_async` | دالة |
| `يوبلوم_ليف_بلوم_بلوم_صفّي_فروم_بايتات` | `aiobloom_live.bloom.BloomFilter.from_bytes` | دالة |
| `يوبلوم_ليف_بلوم_بلوم_صفّي_فرومفيل` | `aiobloom_live.bloom.BloomFilter.fromfile` | دالة |
| `يوبلوم_ليف_بلوم_بلوم_صفّي_فرومفيل_اسينك` | `aiobloom_live.bloom.BloomFilter.fromfile_async` | دالة |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي` | `aiobloom_live.bloom.ScalableBloomFilter` | دالة |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_أضف` | `aiobloom_live.bloom.ScalableBloomFilter.add` | دالة |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_إلى_بايتات` | `aiobloom_live.bloom.ScalableBloomFilter.to_bytes` | دالة |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_اتحاد` | `aiobloom_live.bloom.ScalableBloomFilter.union` | دالة |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_توفيل` | `aiobloom_live.bloom.ScalableBloomFilter.tofile` | دالة |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_توفيل_اسينك` | `aiobloom_live.bloom.ScalableBloomFilter.tofile_async` | دالة |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_فروم_بايتات` | `aiobloom_live.bloom.ScalableBloomFilter.from_bytes` | دالة |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_فرومفيل` | `aiobloom_live.bloom.ScalableBloomFilter.fromfile` | دالة |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_فرومفيل_اسينك` | `aiobloom_live.bloom.ScalableBloomFilter.fromfile_async` | دالة |
| `يوبلوم_ليف_بلوم_ماك_هاشفونكس` | `aiobloom_live.bloom.make_hashfuncs` | دالة |
| `يوبلوم_ليف_بينتشماركس_بويلد_صفّي` | `aiobloom_live.benchmarks.build_filter` | دالة |
| `يوبلوم_ليف_بينتشماركس_شغّل_اسينك_كثير` | `aiobloom_live.benchmarks.run_async_many` | دالة |
| `يوبلوم_ليف_بينتشماركس_شغّل_تزامن_كثير` | `aiobloom_live.benchmarks.run_sync_many` | دالة |
| `يوبلوم_ليف_بينتشماركس_مين` | `aiobloom_live.benchmarks.main` | دالة |
| `يوبلوم_ليف_بينتشماركس_وقت_اسينك_اقرأ` | `aiobloom_live.benchmarks.time_async_read` | دالة |
| `يوبلوم_ليف_بينتشماركس_وقت_اسينك_اكتب` | `aiobloom_live.benchmarks.time_async_write` | دالة |
| `يوبلوم_ليف_بينتشماركس_وقت_تزامن_اقرأ` | `aiobloom_live.benchmarks.time_sync_read` | دالة |
| `يوبلوم_ليف_بينتشماركس_وقت_تزامن_اكتب` | `aiobloom_live.benchmarks.time_sync_write` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع` | `aiobloom_live.test_aiobloom.TestUnionIntersection` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_اتحاد` | `aiobloom_live.test_aiobloom.TestUnionIntersection.test_union` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_اتحاد_سكالابل_بلوم_صفّي` | `aiobloom_live.test_aiobloom.TestUnionIntersection.test_union_scalable_bloom_filter` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_اتحاد_ك_فيل` | `aiobloom_live.test_aiobloom.TestUnionIntersection.test_union_k_fail` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_اتحاد_كاباسيتي_فيل` | `aiobloom_live.test_aiobloom.TestUnionIntersection.test_union_capacity_fail` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_تقاطع` | `aiobloom_live.test_aiobloom.TestUnionIntersection.test_intersection` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_تقاطع_ك_فيل` | `aiobloom_live.test_aiobloom.TestUnionIntersection.test_intersection_k_fail` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_اتحاد_تقاطع_تيست_تقاطع_كاباسيتي_فيل` | `aiobloom_live.test_aiobloom.TestUnionIntersection.test_intersection_capacity_fail` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_سيرياليزاتيون` | `aiobloom_live.test_aiobloom.TestSerialization` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_سيرياليزاتيون_تيست_سيرياليزاتيون` | `aiobloom_live.test_aiobloom.TestSerialization.test_serialization` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_ماك_هاش_فونكس` | `aiobloom_live.test_aiobloom.TestMakeHashFuncs` | دالة |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_ماك_هاش_فونكس_تيست_ماك_هاشفونكس_ريتورنس_هاشفن` | `aiobloom_live.test_aiobloom.TestMakeHashFuncs.test_make_hashfuncs_returns_hashfn` | دالة |
| `يوبلوم_ليف_وتيلس_مدى_فن` | `aiobloom_live.utils.range_fn` | دالة |
| `يوبلوم_ليف_وتيلس_هل_نص_يو` | `aiobloom_live.utils.is_string_io` | دالة |
| `يوبلوم_ليف_بلوم_بلوم_صفّي_FILE_FMT` | `aiobloom_live.bloom.BloomFilter.FILE_FMT` | ثابت |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_FILE_FMT` | `aiobloom_live.bloom.ScalableBloomFilter.FILE_FMT` | ثابت |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_LARGE_SET_جروث` | `aiobloom_live.bloom.ScalableBloomFilter.LARGE_SET_GROWTH` | ثابت |
| `يوبلوم_ليف_بلوم_سكالابل_بلوم_صفّي_SMALL_SET_جروث` | `aiobloom_live.bloom.ScalableBloomFilter.SMALL_SET_GROWTH` | ثابت |
| `يوبلوم_ليف_تيست_يوبلوم_تيست_سيرياليزاتيون_SIZE` | `aiobloom_live.test_aiobloom.TestSerialization.SIZE` | ثابت |
