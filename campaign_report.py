import csv
import statistics
import sys
from pathlib import Path

DEFAULT_CSV = Path("attachments/case4_outbound_campaign_hourly.csv")
ABANDON_THRESHOLD_PCT = 3.0
DEVIATION_THRESHOLD = 0.40
TIME_COL_CANDIDATES = ("hour", "hour_utc", "timestamp", "interval_start", "period")


def parse_float(value: str | None) -> float | None:
    if value is None:
        return None
    cleaned = value.strip()
    if not cleaned or cleaned.upper() in {"NA", "N/A", "NULL", "NONE", "-"}:
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def main() -> None:
    csv_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_CSV
    if not csv_path.exists():
        print(f"File not found: {csv_path}", file=sys.stderr)
        sys.exit(1)

    rows: list[tuple[str, float | None, float | None]] = []

    with csv_path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            print("CSV has no header row.", file=sys.stderr)
            sys.exit(1)

        field_map = {name.strip(): name for name in reader.fieldnames}
        time_col = next(
            (field_map[c] for c in TIME_COL_CANDIDATES if c in field_map),
            reader.fieldnames[0],
        )
        abandon_col = field_map.get("abandon_rate_pct")
        talk_col = field_map.get("avg_talk_time_sec")

        if not abandon_col or not talk_col:
            print(
                f"Missing required columns. Found: {list(field_map.keys())}",
                file=sys.stderr,
            )
            sys.exit(1)

        for row in reader:
            hour = (row.get(time_col) or "").strip()
            abandon = parse_float(row.get(abandon_col))
            talk_time = parse_float(row.get(talk_col))
            if hour:
                rows.append((hour, abandon, talk_time))

    if not rows:
        print("No valid rows found.")
        return

    high_abandon = list(
        dict.fromkeys(
            hour for hour, abandon, _ in rows
            if abandon is not None and abandon > ABANDON_THRESHOLD_PCT
        )
    )

    talk_values = [talk for _, _, talk in rows if talk is not None]
    outliers: list[tuple[str, float, float]] = []
    median_talk: float | None = None

    if talk_values:
        median_talk = statistics.median(talk_values)
        if median_talk != 0:
            for hour, _, talk in rows:
                if talk is None:
                    continue
                diff_ratio = (talk - median_talk) / median_talk
                if abs(diff_ratio) > DEVIATION_THRESHOLD:
                    outliers.append((hour, talk, diff_ratio * 100))

    print(
        f"Hours with abandon_rate_pct > {ABANDON_THRESHOLD_PCT:g}%: "
        + (", ".join(high_abandon) if high_abandon else "none")
    )

    if median_talk is None:
        print("Hours deviating from median avg_talk_time_sec by > 40%: n/a (no valid values)")
        return

    print(
        f"Hours deviating from median ({median_talk:.2f}s) by > {DEVIATION_THRESHOLD * 100:g}%: "
        + (
            ", ".join(f"{hour} ({diff:+.1f}%)" for hour, _, diff in outliers)
            if outliers
            else "none"
        )
    )


if __name__ == "__main__":
    main()