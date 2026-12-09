# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

Source: data/sample/bloomberg_reference_sample.json
Reference: labs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md
Live connectivity: not demonstrated

Notes:

- No Bloomberg terminal or live session was used for this document.
- The instructor reference file is not present in this team repository
  (no `labs/` folder). The mapping below follows the handbook rule
  (`observation_date -> date`, `close_value -> close`, ...) and the
  metadata of the sample file itself, which states:
  `is_live_bloomberg_output: false` and
  "observation_date/open_value/high_value/low_value/close_value/volume_value
  are teaching wrapper keys, not Bloomberg field mnemonics."
- This document must never be presented as proof of LIVE Bloomberg connectivity.

## Market instruments

| Role       | Canonical ticker | Bloomberg identifier |
|------------|------------------|----------------------|
| Instrument | AAPL             | AAPL US Equity       |
| Benchmark  | SP500            | SPX Index            |

Provider identifier != canonical ticker. `AAPL US Equity` and `SPX Index`
stay inside `src/providers/`; `analytics.py` only ever sees `AAPL` and `SP500`.

### Inspected inputs

Both series were inspected in `data/sample/bloomberg_reference_sample.json`
(`payload["series"]`, a list of 2 objects).

| Check                    | Instrument                 | Benchmark                  |
|--------------------------|----------------------------|----------------------------|
| `role`                   | `instrument`               | `benchmark`                |
| `provider_identifier`    | `AAPL US Equity`           | `SPX Index`                |
| `canonical_ticker`       | `AAPL`                     | `SP500`                    |
| Observations             | 21 daily rows              | 21 daily rows              |
| Period                   | 2026-09-01 -> 2026-09-30   | 2026-09-01 -> 2026-09-30   |
| Keys per observation     | 6 wrapper keys (see below) | 6 wrapper keys (see below) |
| Missing / null values    | none                       | none                       |
| `volume_value`           | > 0 on every day           | `0` on every day           |

## Field mapping

All source fields below are **teaching wrapper keys** from the approved sample.
A teaching wrapper key is **not** a Bloomberg LIVE field mnemonic.
No Bloomberg field mnemonic is used or claimed in this document.

| MarketPulse field | Source field or mapping              | Status / notes                                                         |
|-------------------|--------------------------------------|------------------------------------------------------------------------|
| date              | `observation_date` (wrapper key)     | already `"YYYY-MM-DD"` string; keep as `str`                           |
| ticker            | application mapping                  | from series `canonical_ticker`: `AAPL` or `SP500`, never the provider identifier |
| open              | `open_value` (wrapper key)           | JSON number, sometimes integer (e.g. `248`); cast to `float`           |
| high              | `high_value` (wrapper key)           | JSON number, sometimes integer; cast to `float`                        |
| low               | `low_value` (wrapper key)            | JSON number, sometimes integer; cast to `float`                        |
| close             | `close_value` (wrapper key)          | JSON number, sometimes integer; cast to `float`                        |
| volume            | `volume_value` (wrapper key)         | integer; cast to `int`. Always `0` for `SPX Index` (index, no traded volume) |

## TD10 handoff

- Access mode: APPROVED_SAMPLE (live connectivity not demonstrated)
- Instrument identifier: `AAPL US Equity` -> canonical `AAPL`
- Benchmark identifier: `SPX Index` -> canonical `SP500`
- Date representation: `observation_date` string `"YYYY-MM-DD"`, daily, 2026-09-01 to 2026-09-30 (21 rows per series)
- Input structure: JSON object; `series` is a list of 2 objects
  `{role, canonical_ticker, provider_identifier, observations[]}`;
  each observation has `observation_date, open_value, high_value, low_value, close_value, volume_value`.
  Select a series by `provider_identifier`.
- Missing fields: none in the sample (no null, no missing key)
- Special normalization notes:
  - set `ticker` from the canonical ticker, never write `"SPX Index"` or `"AAPL US Equity"` into a row;
  - prices may be JSON integers: convert open/high/low/close with `float(...)`;
  - convert volume with `int(...)`; `SP500` volume is `0`, which is a valid value, not a missing one;
  - keep observations in date order; the output must be a list of canonical rows
    `{date, ticker, open, high, low, close, volume}`.
- Expected canonical reference (APPROVED_SAMPLE only):
  data/sample/bloomberg_reference_expected.json (42 rows: 21 `AAPL` + 21 `SP500`)
