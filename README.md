# SugarWatt Energy Equivalents

Community-editable, read-only JSON catalog powering the **Energy Equivalents** card in [SugarWatt](https://github.com/LeiZiKang/SugarWatt) (macOS, iOS & watchOS).

Instead of showing abstract kilowatt-hour (`kWh`) numbers alone, SugarWatt translates your daily or cumulative charging energy into fun, relatable real-world comparisons — with a built-in **Shuffle** button to explore the catalog.

## Current Catalog ([`equivalents.json`](equivalents.json))

| ID | SF Symbol | `kwhPerUnit` | English | 简体中文 | Display Range (`kWh`) |
| --- | --- | ---: | --- | --- | --- |
| `airpods_charge` | `airpodspro` | `0.0015` | AirPods Pro full charges | 次 AirPods Pro 满充 | `0.001` – `2` |
| `chatgpt_query` | `brain.head.profile` | `0.003` | ChatGPT-style AI queries | 次大模型智能问答 | `0.001` – `0.006` |
| `switch_hour` | `gamecontroller.fill` | `0.014` | Hours of Switch gaming | 小时 Switch 掌机畅玩 | `0.005` – `30` |
| `iphone_charge` | `iphone` | `0.017` | iPhone 16 Pro charges | 台 iPhone 充满电 | `0.005` – `40` |
| `espresso` | `cup.and.saucer.fill` | `0.025` | Cups of espresso brewed | 杯意式浓缩咖啡 | `0.01` – `50` |
| `drone_flight` | `airplane` | `0.031` | DJI Mini drone flights | 次无人机满电起飞 | `0.015` – `60` |
| `vision_pro_charge` | `visionpro` | `0.035` | Apple Vision Pro full charges | 次 Apple Vision Pro 满充 | `0.02` – `60` |
| `toast_slice` | `flame.fill` | `0.038` | Slices of golden toast | 片香脆吐司烤好 | `0.02` – `80` |
| `steam_deck_charge` | `gamecontroller.fill` | `0.04` | Steam Deck full charges | 次 Steam Deck 掌机满充 | `0.02` – `0.06` |
| `vr_workout_hour` | `visionpro` | `0.045` | Hours of VR fitness gaming | 小时 VR 健身游戏 | `0.03` – `0.06` |
| `robot_vacuum_clean` | `robot.vacuum.and.mop` | `0.06` | Robot vacuum full cleans | 次扫地机器人全屋清扫 | `0.04` – `0.1` |
| `macbook_charge` | `laptopcomputer` | `0.07` | MacBook Pro full charges | 次 MacBook Pro 满充 | `0.05` + |
| `kettle_boil` | `mug.fill` | `0.11` | 1L kettles boiled | 壶 1L 烧开的热水 | `0.08` + |
| `ev_km` | `car.fill` | `0.145` | EV highway range | 公里新能源车续航 | `0.1` + |
| `ps5_hour` | `tv.fill` | `0.16` | Hours of PS5 4K gaming | 小时 PS5 4K 主机畅玩 | `0.1` + |
| `movie_cinema` | `film.fill` | `0.24` | 4K OLED movie nights | 场 4K OLED 家庭影院 | `0.15` + |
| `moon_rover_km` | `moon.stars.fill` | `0.25` | km driven by Apollo Lunar Rover | 公里阿波罗月球车巡航 | `0.15` + |
| `ai_gpu_hour` | `cpu.fill` | `0.35` | Hours of RTX 4090 AI inference | 小时旗舰显卡跑大模型 | `0.2` + |
| `air_fryer` | `oven.fill` | `0.45` | Batches of air-fried fries | 锅空气炸锅脆薯条 | `0.25` + |
| `ebike_charge` | `bicycle` | `0.5` | E-bike full charges | 次电助力单车满充 | `0.3` + |
| `laundry` | `washer.fill` | `0.85` | Loads of laundry | 桶滚筒洗衣机清洗 | `0.5` + |
| `ac_hour` | `snowflake` | `1.1` | Hours of summer AC | 小时夏日空调续命 | `0.8` + |
| `starlink_day` | `antenna.radiowaves.left.and.right` | `1.2` | Days of Starlink satellite Wi-Fi | 天星链卫星高速上网 | `0.6` + |
| `highspeed_rail` | `tram.fill` | `2.2` | Passenger-km on high-speed rail | 人·公里高铁疾驰 | `1.5` + |
| `hot_shower` | `shower.fill` | `3.5` | Hot electric showers | 次酣畅热水澡 | `2` + |
| `tesla_model3_full` | `bolt.car.fill` | `60` | Tesla Model 3 full charges | 辆特斯拉 Model 3 充满电 | `3` + |

## Schema

Each entry in `equivalents.json` follows:

```json
{
  "id": "unique_snake_case_id",
  "symbol": "valid.sf.symbol.name",
  "kwhPerUnit": 0.014,
  "titleEn": "English comparison label",
  "titleZh": "简体中文换算描述",
  "unitEn": "hrs",
  "unitZh": "小时",
  "minKwh": 0.005,
  "maxKwh": 30
}
```

## Contributing (Open a PR!)

1. Fork this repository and add your entry to [`equivalents.json`](equivalents.json).
2. Make sure `symbol` is a valid SF Symbol name (macOS 14 / iOS 17 / watchOS 10 compatible) and `kwhPerUnit` is grounded in realistic power consumption.
3. Open a Pull Request. Once merged, it is available to SugarWatt users without an app update.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) first: it covers licensing of your contribution and the content rules.

## License

[MITNC-1.1](LICENSE)
