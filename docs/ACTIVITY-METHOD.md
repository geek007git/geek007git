# Contribution dashboard method

The source is the public GitHub contribution calendar. Counts can include different types of contributions and may change as GitHub updates the calendar. This is not a code-quality score or a measure of how fast a project runs.

- **365-day total:** sum of all daily counts in the trailing 365-day window.
- **Active days:** count of days where the daily total is greater than zero.
- **Profile trend:** twelve adjacent 30-day totals (trailing 360 days), using straight lines between bucket endpoints. The summary metrics above it use the stated 365- and 7-day windows.
- **30-day bars:** counts per calendar day, on a linear scale.
- **7-day rate:** trailing mean of the current day and previous six days, not an estimate of future work.
- **Heatmap:** fixed bins of 0, 1–2, 3–7, 8–15 and 16+ contributions. The current UTC day may be partial.

Reproduce the plot with `python3 scripts/profile_dashboard.py --handle geek007git`. For a saved GitHub calendar response, use `--end YYYY-MM-DD --html calendar.html`. The generator refuses incomplete windows instead of substituting missing dates with zero. The JSON includes the daily counts and a SHA-256 digest of the canonical JSON before the digest field is added.

Refresh: GitHub Actions checks hourly when scheduled jobs are available. It commits only when the calendar data changes. GitHub may delay scheduled jobs. The date on the chart identifies the latest calendar day included, not the time at which it was last fetched.

[Daily source data](../assets/dashboard/activity.json) · [Generator](../scripts/profile_dashboard.py) · [Tests](../scripts/test_profile_dashboard.py) · [Workflow](../.github/workflows/profile-dashboard.yml)
