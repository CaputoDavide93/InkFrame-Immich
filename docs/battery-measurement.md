# 🔋 Measuring battery life

There is no measured battery figure for InkFrame yet. This page says how to produce one. Until someone does, treat every duration as a claim, not a result.

## What is claimed

| Claim | Source | Status |
|---|---|---|
| About 3 months on 2000 mAh, deep sleep, refreshing every 6 hours | [Seeed's wiki](https://wiki.seeedstudio.com/xiao_075inch_epaper_panel/) | Vendor claim, not measured here |
| Awake about 7 s per check and 35 s per draw | This project's docs | Timed on the author's panel, not a current measurement |
| "Many months" at the default 3-day draw | [Hardware](hardware.md#battery) | Estimate, unmeasured |

The panel's battery voltage is not wired to the ESP32, so the firmware cannot report it, and none can be added in software ([why](wake-and-sleep.md#battery-and-why-there-is-no-battery-sensor)). The measurement therefore has to be external.

## Method A: count wakes until it dies

Needs nothing but patience. Fully charge the cell, then log every wake until the frame stops checking in.

1. Charge over USB-C until the charger LED says full, unplug, note the date.
2. Every day, record the renderer's heartbeat. This appends one line per day (run from cron on the renderer host):

   ```bash
   echo "$(date -Is) $(curl -s -H "Authorization: Bearer $(cat ~/Secrets/inkframe_token)" http://localhost:8099/status | python3 -c 'import json,sys; s=json.load(sys.stdin); print(s.get("last_wake_at"), s.get("on_panel"))')" >> inkframe-wakes.log
   ```

3. Also keep the renderer's `wake:` log lines (`docker compose logs`), which count each check and draw.
4. When `last_wake_at` stops advancing, count wakes and draws in the log. Charge it, note the date, and ask whether it was the battery: see [the dead-battery story](troubleshooting.md#a-dead-battery-looks-identical-to-a-healthy-frame).

Report: days to failure, number of checks, number of draws, your `sleep_hours` and `refresh_days`.

## Method B: measure current

Faster, needs a meter that reads microamps (a USB power monitor will not).

1. Put a microammeter in series with the cell.
2. Record deep-sleep current (the long flat part), and the charge of one check (about 7 s) and one draw (about 35 s). Integrate current over time for mAh per wake.
3. Estimate: `days = capacity_mAh * usable_fraction / (draws_per_day * mAh_per_draw + checks_per_day * mAh_per_check + sleep_mA * 24)`. Use a usable fraction below 1; a Li-Po cannot be drawn to zero.

## What to publish

Deep-sleep current, mAh per check, mAh per draw, the settings, the room temperature if unusual, and the resulting draws per charge. Open an issue or pull request, and fill in the table below.

| Settings | Deep-sleep current | mAh per check | mAh per draw | Days or draws per charge | Reported by |
|---|---|---|---|---|---|
| (none yet) | | | | | |
