# data-gleaner

Small, automatically refreshed public datasets.

## Austrian Lotto 6 aus 45 history (`lotto-at/`)

[`lotto-at/lotto-history.csv`](lotto-at/lotto-history.csv) holds every Lotto draw in Austria
since 7 September 1986, newest first, one row per draw.

| Column | Meaning |
| --- | --- |
| `date` | Draw date (YYYY-MM-DD) |
| `number_1` … `number_6` | The six winning numbers, sorted ascending |
| `bonus_number` | Bonus number (Zusatzzahl) |
| `total_paid_out` | Total paid out across all prize tiers, in EUR |
| `<tier>_winners` | Number of winners in a tier. For `match6` and `match5_bonus` a jackpot (no winner) is shown as `JP`, `DJP` (double), `3JP`, `4JP`, … |
| `<tier>_prize` | Prize per winner, in EUR (amounts before 2001 converted from ATS at the official rate of 13.7603) |
| `<tier>_paid_out` | Winners × prize for the tier, in EUR |
| `match6_jackpot_carryover` | Jackpot carried over from the previous draw, if there was one |
| `match6_jackpot_increase` | `match6_prize` minus `match6_jackpot_carryover` |

The tiers are `match6` (6 correct), `match5_bonus` (5 + bonus number), `match5`, `match4_bonus`, `match4`,
`match3_bonus`, `match3` and `bonus_only` (bonus number only; "ZZ" in the source data).

Tiers that did not exist yet (for example `match4_bonus` before 2011) are empty.

### Sources

* 1986–2017: archived exports in [`lotto-at/orig/`](lotto-at/orig/)
* 2018 onwards: yearly CSVs from win2day (`https://statics.win2day.at/media/NN_W2D_STAT_Lotto_<year>.csv`), downloaded fresh on every run

### How it updates

The [Update Lotto History](.github/workflows/lotto-history.yml) workflow runs daily at 04:17 UTC,
regenerates the CSV and commits it when it changed. It can also be started by hand from the Actions tab.

### Run it locally

Dependencies are managed with [uv](https://docs.astral.sh/uv/) (`pyproject.toml` + `uv.lock`).

```sh
uv sync                          # creates .venv with Python 3.15 and the locked dependencies
uv run lotto-at/lotto-at.py      # rewrites lotto-at/lotto-history.csv
uv run pytest                    # offline regression test against the archived files
```

To upgrade dependencies: `uv lock --upgrade`, then run the tests.
