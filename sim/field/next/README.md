# Queued field plans

`tools/autopilot.py` (every 10 minutes, spice-autopilot.timer) publishes the first `*.json` here, by name, as the
next plan version once the current plan is settled, then moves it to `done/`. A file is a plan.json without
`version` (the autopilot sets it). A plan that gets no helper rows within 45 minutes goes to `failed/` and the
previous plan comes back. Test a plan locally before queueing it: helpers pull main every cycle.
