# مكتبة pyadsb للغة APL

مكتبة adsb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `adsb`.

## التثبيت

```
عمار مكتبة تحميل pyadsb
```

أو من داخل مشروعك:

```apl
استورد adsb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `adsb`، فلازم تكون متسطبة:

```
pip install pyadsb
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 42، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ادسب_ادسب_ادسب` | `adsb.adsb.Adsb` | دالة |
| `ادسب_ادسب_ادسب_بارس` | `adsb.adsb.Adsb.parse` | دالة |
| `ادسب_ادسب_ادسب_بيانات` | `adsb.adsb.AdsbData` | دالة |
| `ادسب_ادسب_ادسب_بيانات_ينكود` | `adsb.adsb.AdsbData.encode` | دالة |
| `ادسب_ادسب_ادسب_ينكود` | `adsb.adsb.Adsb.encode` | دالة |
| `ادسب_ادسب_تارجيت_حالة_ستاتوس` | `adsb.adsb.TargetStateStatus` | دالة |
| `ادسب_ادسب_تارجيت_حالة_ستاتوس_بارس` | `adsb.adsb.TargetStateStatus.parse` | دالة |
| `ادسب_ادسب_تارجيت_حالة_ستاتوس_ينكود` | `adsb.adsb.TargetStateStatus.encode` | دالة |
| `ادسب_ادسب_سورفاك_بوسيتيون` | `adsb.adsb.SurfacePosition` | دالة |
| `ادسب_ادسب_سورفاك_بوسيتيون_بارس` | `adsb.adsb.SurfacePosition.parse` | دالة |
| `ادسب_ادسب_سورفاك_بوسيتيون_ينكود` | `adsb.adsb.SurfacePosition.encode` | دالة |
| `ادسب_ادسب_ونكنون` | `adsb.adsb.Unknown` | دالة |
| `ادسب_ادسب_ونكنون_بارس` | `adsb.adsb.Unknown.parse` | دالة |
| `ادسب_ادسب_ونكنون_ينكود` | `adsb.adsb.Unknown.encode` | دالة |
| `ادسب_ادسب_يربورن_بوسيتيون` | `adsb.adsb.AirbornePosition` | دالة |
| `ادسب_ادسب_يربورن_بوسيتيون_التيتود` | `adsb.adsb.AirbornePosition.altitude` | دالة |
| `ادسب_ادسب_يربورن_بوسيتيون_بارس` | `adsb.adsb.AirbornePosition.parse` | دالة |
| `ادسب_ادسب_يربورن_بوسيتيون_بوسيتيون` | `adsb.adsb.AirbornePosition.position` | دالة |
| `ادسب_ادسب_يربورن_بوسيتيون_نل` | `adsb.adsb.AirbornePosition.nl` | دالة |
| `ادسب_ادسب_يربورن_بوسيتيون_ينكود` | `adsb.adsb.AirbornePosition.encode` | دالة |
| `ادسب_ادسب_يربورن_فيلوسيتيس` | `adsb.adsb.AirborneVelocities` | دالة |
| `ادسب_ادسب_يربورن_فيلوسيتيس_التيتود_معدل` | `adsb.adsb.AirborneVelocities.altitude_rate` | دالة |
| `ادسب_ادسب_يربورن_فيلوسيتيس_بارس` | `adsb.adsb.AirborneVelocities.parse` | دالة |
| `ادسب_ادسب_يربورن_فيلوسيتيس_سبيد` | `adsb.adsb.AirborneVelocities.speed` | دالة |
| `ادسب_ادسب_يربورن_فيلوسيتيس_هيدينج` | `adsb.adsb.AirborneVelocities.heading` | دالة |
| `ادسب_ادسب_يربورن_فيلوسيتيس_ينكود` | `adsb.adsb.AirborneVelocities.encode` | دالة |
| `ادسب_ادسب_يركرافت_ستاتوس` | `adsb.adsb.AircraftStatus` | دالة |
| `ادسب_ادسب_يركرافت_ستاتوس_بارس` | `adsb.adsb.AircraftStatus.parse` | دالة |
| `ادسب_ادسب_يركرافت_ستاتوس_ينكود` | `adsb.adsb.AircraftStatus.encode` | دالة |
| `ادسب_ادسب_يركرافت_وبيراتيون_ستاتوس` | `adsb.adsb.AircraftOperationStatus` | دالة |
| `ادسب_ادسب_يركرافت_وبيراتيون_ستاتوس_بارس` | `adsb.adsb.AircraftOperationStatus.parse` | دالة |
| `ادسب_ادسب_يركرافت_وبيراتيون_ستاتوس_ينكود` | `adsb.adsb.AircraftOperationStatus.encode` | دالة |
| `ادسب_ادسب_يركرافت_يد` | `adsb.adsb.AircraftId` | دالة |
| `ادسب_ادسب_يركرافت_يد_بارس` | `adsb.adsb.AircraftId.parse` | دالة |
| `ادسب_ادسب_يركرافت_يد_ينكود` | `adsb.adsb.AircraftId.encode` | دالة |
| `ادسب_تراكير_تراكير` | `adsb.tracker.Tracker` | دالة |
| `ادسب_تراكير_تراكير_بروسيس` | `adsb.tracker.Tracker.process` | دالة |
| `ادسب_تراكير_تيست` | `adsb.tracker.test` | دالة |
| `ادسب_تراكير_فيهيكل` | `adsb.tracker.Vehicle` | دالة |
| `ادسب_تراكير_فيهيكل_بروسيس` | `adsb.tracker.Vehicle.process` | دالة |
| `ادسب_كرك_كرك` | `adsb.crc.crc` | دالة |
| `ادسب_هيلبيرس_كونتينير_قاموس` | `adsb.helpers.ContainerDict` | دالة |
| `ادسب_ادسب_ادسب_DF` | `adsb.adsb.Adsb.DF` | ثابت |
| `ادسب_ادسب_يربورن_بوسيتيون_NZ` | `adsb.adsb.AirbornePosition.NZ` | ثابت |
| `ادسب_كرك_CRC_جينيراتور` | `adsb.crc.CRC_GENERATOR` | ثابت |
