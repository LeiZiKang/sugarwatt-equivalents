# SugarWatt Energy Equivalents

Community-editable, read-only JSON catalog powering the **Energy Equivalents** card in **SugarWatt** ([macOS](https://github.com/LeiZiKang/KangCharge), [iOS & watchOS](https://github.com/LeiZiKang/KangCharge-iOS), powered by [KangChargeCore](https://github.com/LeiZiKang/KangChargeCore)).

Instead of showing abstract kilowatt-hour (`kWh`) numbers alone, SugarWatt translates your daily or cumulative charging energy into intuitive real-world comparisons.

## Current Catalog (`equivalents.json`)

| ID | SF Symbol | `kwhPerUnit` | English | 简体中文 | Display Range (`kWh`) |
| --- | --- | ---: | --- | --- | --- |
| `iphone_charge` | `iphone` | `0.017` | iPhone 16 Pro charges | 台 iPhone 充满电 | `0.005` – `25` |
| `espresso` | `cup.and.saucer.fill` | `0.025` | Cups of espresso brewed | 杯意式浓缩咖啡 | `0.01` – `40` |
| `macbook_charge` | `laptopcomputer` | `0.070` | MacBook Pro full charges | 次 MacBook Pro 满充 | `0.05`+ |
| `kettle_boil` | `flame.fill` | `0.110` | 1L kettles boiled | 壶 1L 烧开的热水 | `0.10`+ |
| `ev_km` | `car.fill` | `0.145` | EV highway range | 电动车续航里程 | `0.50`+ |
| `laundry` | `washer.fill` | `0.850` | Loads of laundry | 桶滚筒洗衣机清洗 | `2.00`+ |

## Schema

Each entry in [`equivalents.json`](equivalents.json) follows:

```json
{
  "id": "unique_snake_case_id",
  "symbol": "valid.sf.symbol.name",
  "kwhPerUnit": 0.05,
  "titleEn": "English comparison label",
  "titleZh": "中文换算文案",
  "unitEn": "unit",
  "unitZh": "单位",
  "minKwh": 0.01,
  "maxKwh": 50
}
```

- `minKwh` / `maxKwh` are optional bounds so small comparisons (like iPhone charges) appear for daily totals while larger comparisons (like EV range or laundry loads) appear for weekly/monthly totals.
- SugarWatt also ships with a bundled offline copy of this catalog, so the app works seamlessly with zero network access.

## Contributing (Open a PR!)

Want to add a fun real-world energy comparison (e.g., Nintendo Switch charge, rice cooker cycle, gaming console hour)?

1. Fork this repository and add your entry to [`equivalents.json`](equivalents.json).
2. Ensure `symbol` is a valid Apple SF Symbol name (macOS 14 / iOS 17 / watchOS 10 compatible) and `kwhPerUnit` is grounded in realistic power consumption.
3. Open a Pull Request — once merged, it is immediately available for updates!

## License

[MIT](LICENSE)
