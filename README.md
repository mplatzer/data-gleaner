# data-gleaner

Small, automatically refreshed public datasets.

## Austrian Lotto 6 aus 45 history (`lotto-at/`)

[`lotto-at/lotto-history.csv`](lotto-at/lotto-history.csv) holds every Lotto draw in Austria
since 7 September 1986, newest first, one row per draw.

| Column | Meaning |
| --- | --- |
| `Datum` | Draw date (YYYY-MM-DD) |
| `Zahl 1` … `Zahl 6` | The six winning numbers, sorted ascending |
| `Zusatzzahl` | Bonus number |
| `Gesamt - Ausbezahlt` | Total paid out across all prize tiers, in EUR |
| `<tier> - Gewinner` | Number of winners in a tier (`6er`, `5er ZZ`, `5er`, `4er ZZ`, `4er`, `3er ZZ`, `3er`, `ZZ`). For `6er` and `5er ZZ` a jackpot is shown as `JP`, `DJP` (double), `3JP`, `4JP`, … |
| `<tier> - Betrag` | Prize per winner, in EUR (amounts before 2001 converted from ATS at the official rate of 13.7603) |
| `<tier> - Ausbezahlt` | Winners × prize for the tier, in EUR |
| `6er - Pott Start` | Jackpot carried over from the previous draw, if there was one |
| `6er - Pott Bonus` | `6er - Betrag` minus `6er - Pott Start` |

Tiers that did not exist yet (for example `4er ZZ` before 2011) are empty.

### Sources

* 1986–2017: archived exports in [`lotto-at/orig/`](lotto-at/orig/)
* 2018 onwards: yearly CSVs from win2day (`https://statics.win2day.at/media/NN_W2D_STAT_Lotto_<year>.csv`), downloaded fresh on every run

### How it updates

The [Update Lotto History](.github/workflows/lotto-history.yml) workflow runs daily at 04:17 UTC,
regenerates the CSV and commits it when it changed. It can also be started by hand from the Actions tab.

### Run it locally

Dependencies are managed with [uv](https://docs.astral.sh/uv/) (`pyproject.toml` + `uv.lock`).

```sh
uv sync                          # creates .venv with Python 3.13 and the locked dependencies
uv run lotto-at/lotto-at.py      # rewrites lotto-at/lotto-history.csv
uv run pytest                    # offline regression test against the archived files
```

To upgrade dependencies: `uv lock --upgrade`, then run the tests.
