# Visual dashboard of textile material yield and waste

A one-page dashboard of a textile Material Yield and Waste Audit (November 2026, values in PKR). It is laid out to be read in seconds:

1. **Headline numbers**: material yield, waste cost, net waste and the value that could be recovered.
2. **Where the material went**: good output, production loss and untraced material, against the yield target.
3. **Checks against limits**: every metric on one scale, worst first.
4. **Fix these first**: the three issues worth the most money, each with its score, recoverable value, recommended actions and owner, followed by a watch list.
5. **Where the loss comes from**: losses by type and materials used above standard.

Colours: red means urgent and far over the limit, orange means slightly over, green means within the limit.

## Files

| Path | What it is |
|---|---|
| `dashboard/index.html` | The dashboard page. It is written for Claude's Data dashboard runtime (`dash.data`, `dash.calc`, `dash.draw`, plus d3 v7), so it does not run on its own when opened in a browser. |
| `data/*.json` | The figures the page reads, copied from the audit report. `hotspots.json` (loss per kg by line) is kept as data but no longer drawn. |
| `data/build.py` | The script that wrote those JSON files from the report's figures. |

## How the colours are decided

- **Checks:** a check is red when it is more than 25% over its limit, orange when it is over by 25% or less, and green when it is within the limit. For a minimum target such as yield, the shortfall from 100% is compared with the allowed shortfall.
- **Issues:** the report's Plan tier is red. Monitor issues that score 4 or more are orange, and the rest are green.

Recoverable values are the report's estimates, not promises. Yearly figures assume the month repeats twelve times.
