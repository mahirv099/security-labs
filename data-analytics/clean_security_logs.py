"""
Clean a raw security-event log export.

General-purpose cleaner for the problems security log exports always have:
mixed timestamp formats, malformed IPs, punctuation in numeric ports,
casing drift in categoricals, whitespace-only nulls, and duplicate rows.

Usage:
    python3 clean_security_logs.py raw_logs.csv cleaned_logs.csv

Works on any CSV with some of these columns; it only touches the ones that
exist. Written to be read and reused, not tied to one dataset.
"""

import sys
import ipaddress
import pandas as pd

# Columns the cleaner knows how to handle, if present.
TIMESTAMP_COLS = ["timestamp", "time", "datetime", "date"]
IP_COLS = ["src_ip", "dst_ip", "source_ip", "destination_ip", "ip"]
PORT_COLS = ["src_port", "dst_port", "source_port", "destination_port", "port"]
CATEGORICAL_MAP = {
    # protocol synonyms -> canonical
    "protocol": {"udp": "UDP", "tcp": "TCP", "icmp": "ICMP"},
    # action synonyms -> canonical
    "action": {"deny": "DENY", "denied": "DENY", "allow": "ALLOW",
               "allowed": "ALLOW", "accept": "ALLOW", "drop": "DROP"},
}


def profile(df, label):
    print(f"\n=== {label} ===")
    print(f"rows: {len(df)}  cols: {len(df.columns)}")
    print("nulls per column:")
    print(df.isna().sum().to_string())


def parse_timestamp(series):
    """Coerce a column that mixes YYYY-MM-DD and DD/MM/YYYY into datetimes."""
    # First pass: ISO-like, day-first off.
    out = pd.to_datetime(series, errors="coerce", format="mixed")
    # Second pass for whatever failed: day-first (DD/MM/YYYY).
    mask = out.isna() & series.notna()
    if mask.any():
        out.loc[mask] = pd.to_datetime(
            series[mask], errors="coerce", dayfirst=True
        )
    return out


def clean_ip(value):
    """Return a valid IPv4 string, or NA if it isn't one."""
    if pd.isna(value):
        return pd.NA
    try:
        return str(ipaddress.IPv4Address(str(value).strip()))
    except (ipaddress.AddressValueError, ValueError):
        return pd.NA


def clean_port(value):
    """Strip punctuation, keep valid 0-65535 ports, else NA."""
    if pd.isna(value):
        return pd.NA
    digits = "".join(ch for ch in str(value) if ch.isdigit())
    if not digits:
        return pd.NA
    port = int(digits)
    return port if 0 <= port <= 65535 else pd.NA


def whitespace_to_null(df):
    """Turn whitespace-only strings into real nulls."""
    return df.replace(r"^\s*$", pd.NA, regex=True)


def main(in_path, out_path):
    df = pd.read_csv(in_path, dtype=str)  # read as str so nothing is coerced wrongly yet
    profile(df, "RAW")

    df = whitespace_to_null(df)

    for col in df.columns:
        low = col.lower()
        if low in TIMESTAMP_COLS:
            df[col] = parse_timestamp(df[col])
        elif low in IP_COLS:
            df[col] = df[col].map(clean_ip)
        elif low in PORT_COLS:
            df[col] = df[col].map(clean_port).astype("Int64")
        elif low in CATEGORICAL_MAP:
            mapping = CATEGORICAL_MAP[low]
            df[col] = (
                df[col].str.strip().str.lower().map(mapping).fillna(df[col])
            )

    before = len(df)
    df = df.drop_duplicates()
    print(f"\ndropped {before - len(df)} duplicate rows")

    profile(df, "CLEANED")
    df.to_csv(out_path, index=False)
    print(f"\nwrote {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
