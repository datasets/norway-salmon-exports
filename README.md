Norway exported 1.1 million tonnes of whole fresh salmon in 2025, four times as much as in 2000. It also got two and a half times the price, before inflation: 80 kroner a kilo, up from 32. This dataset gives the weight and price of the whole farmed salmon leaving Norway, fresh and frozen, for every week since the start of 2000.

Updated weekly (see Upkeep). Statistics Norway publishes each week's figures the following Wednesday.

## What stands out

- **2026 is a record year.** By mid-December Norway had already sent 1.2 million tonnes of fresh salmon abroad, about 100,000 more than in the whole of 2025, the previous record. In one week in late September it was 32,000 tonnes.
- **The price peaked at New Year 2025.** Fresh salmon averaged 125 kroner a kilo in the first week of 2025, the highest in these records. Thirteen weeks later it was 76. The lowest was 17 kroner, in July 2003.
- **Inflation explains much of the rise, but not all.** In 2025 kroner, a kilo cost 58 in 2000 and 80 in 2025: 38% more. The 2025 price was the same as in 2016, and the dearest year was 2023, at 98.
- **Salmon is cheapest after the summer.** Over the past ten full years, the price from mid-August to early October was about 11% below the average for the year. From March to May it was about 12% above. It is often dear around New Year too: six of the ten yearly highs came in December or early January.
- **Exports are worth five times as much as in 2000.** They came to 90 billion kroner in 2025, against 18 billion in 2000 in the same money.
- **Almost all whole fish goes fresh.** Frozen fish made up 11% of the weight in 2000 and 3% in 2025.

## Data

- `data/yearly.csv`: weight, average price and value for each year, with the lowest and highest weekly price, and the price and value in 2025 kroner. Start here.
- `data/weekly.csv`: weight and price of fresh and frozen salmon for each week, and what the two were worth together.

The yearly price is weighted by weight, so big weeks count for more. `full_year` is false for the year in progress.

For salmon prices in dollars, by month and next to other commodities, see [commodity prices](https://datahub.io/core/commodity-prices).

## Caveats

- **Whole fish only.** Fillets, smoked salmon and other products are left out. Norway also exported about 149,000 tonnes of fresh salmon fillets and 81,000 tonnes of frozen ones in 2025, together worth 32 billion kroner, by Statistics Norway's [yearly trade figures](https://www.ssb.no/en/statbank/table/08801). Totals from the salmon industry are higher for this reason.
- **This is the price at the border, not in the shop.** It covers the fish and the cost of getting it to the Norwegian border, without customs duty or VAT. It mixes sizes and contracts, so it can differ from market prices quoted for the same week.
- **Weekly prices are not adjusted for inflation.** The yearly file has both. Prices abroad also depend on the exchange rate of the krone.
- **Years are made of whole weeks.** A few days around New Year can fall in the neighbouring year, and 2004, 2009, 2015, 2020 and 2026 have 53 weeks. For 2025 the total is within half a percent of the calendar-year figure.

## Source and licence

Source: Statistics Norway (SSB), table 03024, [Export of salmon](https://www.ssb.no/en/statbank/table/03024), and table 14701, [Consumer price index](https://www.ssb.no/en/statbank/table/14701), downloaded on 23 December 2026. The figures come from customs declarations, and Statistics Norway calls them final. The files as downloaded are in [`archive/`](https://github.com/datasets/norway-salmon-exports/tree/main/archive).

Licence: CC BY 4.0. Statistics Norway's [licence page](https://www.ssb.no/en/diverse/lisens) says: "We use the licence Creative Commons Attribution 4.0 International (CC BY 4.0)". It asks to be credited as Statistics Norway, SSB or Statistisk sentralbyå. DataHub worked out the values, yearly averages and 2025 prices; Statistics Norway does not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/norway-salmon-exports/blob/main/.github/workflows/update.yml) checks Statistics Norway's tables every Wednesday and Friday. The 2025 kroner figures for a finished year appear in January, when its price index comes out. The build stops if codes or labels change, a week is missing or blank, or a price is implausible. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
