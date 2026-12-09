import json
from pathlib import Path


# Must match the access mode recorded in docs/BLOOMBERG_FIELD_MAPPING.md.
ACCESS_MODE = "APPROVED_SAMPLE"  # or "LIVE"

# Canonical MarketPulse ticker -> Bloomberg identifier.
# Provider identifiers never leave this module.
BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index",
}

REFERENCE_SAMPLE = Path("data/sample/bloomberg_reference_sample.json")


# ---- APPROVED_SAMPLE path ----
def load_bloomberg_reference_sample(path=REFERENCE_SAMPLE):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def find_reference_series(payload, provider_identifier):
    for series in payload["series"]:
        if series["provider_identifier"] == provider_identifier:
            return series
    raise ValueError(
        f"Approved Bloomberg-stage series not found: {provider_identifier}"
    )


def normalize_reference_series(series):
    # Teaching wrapper keys -> canonical keys. NOT Bloomberg field mnemonics.
    return [
        {
            "date": obs["observation_date"],
            "ticker": series["canonical_ticker"],
            "open": float(obs["open_value"]),
            "high": float(obs["high_value"]),
            "low": float(obs["low_value"]),
            "close": float(obs["close_value"]),
            "volume": int(obs["volume_value"]),
        }
        for obs in series["observations"]
    ]


# ---- LIVE path: body supplied or demonstrated by the instructor ----
def fetch_raw_bloomberg_history(identifier, start_date, end_date):
    # Never replace with a guessed internet package.
    raise NotImplementedError(
        "LIVE Bloomberg access is not available in this repository"
    )


def normalize_bloomberg_history(raw_data, canonical_ticker):
    # Use ONLY the field names recorded in docs/BLOOMBERG_FIELD_MAPPING.md.
    # No LIVE field name has been observed yet, so nothing is mapped here.
    raise NotImplementedError(
        "No LIVE Bloomberg field names recorded in docs/BLOOMBERG_FIELD_MAPPING.md"
    )


# ---- Public entry point ----
def fetch_bloomberg_prices(canonical_ticker):
    if canonical_ticker not in BLOOMBERG_IDENTIFIERS:
        raise ValueError(f"Unsupported canonical ticker: {canonical_ticker}")

    identifier = BLOOMBERG_IDENTIFIERS[canonical_ticker]

    if ACCESS_MODE == "APPROVED_SAMPLE":
        series = find_reference_series(
            load_bloomberg_reference_sample(),
            identifier,
        )
        if series["canonical_ticker"] != canonical_ticker:
            raise ValueError(f"Sample ticker mismatch for {identifier}")
        return normalize_reference_series(series)

    # LIVE: the instructor provides the 1-month window for the classroom setup.
    raw_data = fetch_raw_bloomberg_history(
        identifier,
        start_date=None,
        end_date=None,
    )
    return normalize_bloomberg_history(raw_data, canonical_ticker)


def provider_label():
    if ACCESS_MODE == "LIVE":
        return "Bloomberg - LIVE"
    return "Bloomberg stage - APPROVED_SAMPLE"
