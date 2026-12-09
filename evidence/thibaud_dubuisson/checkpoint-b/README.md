# Checkpoint B

## Student

- Name: Thibaud Dubuisson
- GitHub: @Lokaatme

## Contribution

- Branch: `feature/yahoo-provider` (and `feature/market-comparison`)
- Main commits:
  - `eec99ad` (`src/providers/yahoo_provider.py`)
  - `cb9f0f4` (TD07 market comparison analytics)
- Pull Request: #1
- Reviewed Pull Request: #10

## Work completed

Implemented the Yahoo Finance provider (`fetch_yahoo_prices` in `src/providers/yahoo_provider.py`) to retrieve daily 1-month market data for AAPL and S&P 500 (`^GSPC`) and normalize it into MarketPulse canonical rows, keeping `src/analytics.py` provider-neutral.

## Main difficulty

Normalizing the Yahoo Finance pandas DataFrame into the exact 7 canonical keys and types (`date`, `ticker`, `open`, `high`, `low`, `close`, `volume`) while keeping provider-specific logic isolated from `analytics.py`.

## Evidence

- `01_pull_request.png`
- `02_code_review.png`
- `03_yahoo_market_data.png`
- `04_instrument_benchmark.png`
