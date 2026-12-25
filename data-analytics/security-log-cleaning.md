# Cleaning messy security log data

Before you can detect anything or train a model, the data has to be
trustworthy. Security logs arrive from many hosts and tools, and the raw
export is almost always inconsistent. This is the groundwork step: taking
a dirty log export and turning it into something analysis can rely on.

I worked through a raw security-event export with the kinds of problems
these files always have, documented each one, and wrote a repeatable
cleaning routine. The script is [`clean_security_logs.py`](clean_security_logs.py).

## Data-quality issues I handle

| Problem | Why it matters |
|---|---|
| **Mixed timestamp formats** (`YYYY-MM-DD` and `DD/MM/YYYY` in one column) | Breaks datetime parsing, so sorting, timeline reconstruction and time-series analysis all fail or go silently wrong. |
| **Malformed IPv4 values** (negative, non-four-octet, placeholders) | Breaks subnet tracking, geolocation and the ability to pivot on or block a specific host. |
| **Commas inside numeric ports** (`44,440`) | Forces the column to read as text, so you can't range-filter (e.g. well-known ports 0–1023) or sort numerically. |
| **Casing drift in categoricals** (`UDP` / `Udp` / `udp`; `DENY` / `DENIED`) | The same value gets counted as several, splitting group-bys and skewing any aggregate. |
| **Whitespace-only cells masked as values** | Look populated but are effectively null, hiding real missingness in critical fields like source/destination port. |
| **Full-row duplicates** | Inflate counts and bias any statistic computed over the set. |

## The approach

1. **Profile first** — row/column counts, dtypes, null counts, unique
   values per categorical. You can't fix what you haven't measured.
2. **Normalise types** — coerce timestamps through both known formats,
   strip punctuation from numerics, validate IPs with a real parser and
   null out the ones that fail.
3. **Standardise categoricals** — uppercase and map synonyms to one
   canonical value.
4. **Handle missingness honestly** — convert whitespace-only to true
   null, then decide per-column whether to drop or keep, rather than
   hiding it.
5. **De-duplicate** and record how many rows went.
6. **Report** — a short before/after summary so the cleaning itself is
   auditable.

## The point

None of this is glamorous, but a model or a dashboard built on uncleaned
logs produces confident nonsense. This step is why the
[network attack classifier](https://github.com/mahirv099/network-attack-classifier)
results in the next repo are reported honestly — the data going in was
understood first.

## Skills

Data profiling, pandas cleaning (type coercion, validation, categorical
normalisation, null handling, de-duplication), and documenting data
quality so the pipeline is reproducible.
