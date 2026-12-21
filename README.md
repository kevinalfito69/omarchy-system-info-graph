# System Graphs for Omarchy

Compact, live CPU, RAM and network graphs for the Omarchy Quattro bar. The graphs follow your active Omarchy theme automatically.

![System Graphs running on the Omarchy desktop](preview.png)

The screenshot is an actual capture of the running widget, using the user's gray theme. It is not a mockup. Colors and activity depend on your theme and workload.

## Features

- One-second updates with a configurable 15–180 second history.
- CPU utilization across all cores and RAM usage based on available memory.
- Stacked download/upload traffic with an automatically scaled range.
- Optional Wi-Fi signal history instead of traffic.
- Hover details with CPU/RAM percentages, memory totals, transfer rates and available Wi-Fi signal quality.
- Horizontal and vertical bar layouts; no popup or click action.
- Theme colors, no fixed green palette: accent for CPU/RAM/download, urgent for upload, foreground/background for text and borders.

## Requirements

Omarchy Quattro with its Quickshell plugin API (`qs.Ui.BarWidget`, `qs.Ui.WidgetButton`, `qs.Commons.Color` and `qs.Commons.Style`), Linux `/proc` and `/sys`, and Python 3 on PATH. No pip packages, root access, API keys or separate system service are needed. Tested against Omarchy **4.0.4-1**. This is not a Waybar module.

## Install

```sh
omarchy plugin add https://github.com/kevinalfito69/omarchy-system-info-graph.git --enable
```

For local development, copy this repository's files into a new folder at `~/.config/omarchy/plugins/io.github.kevinalfito69.system-graphs/`, then run:

```sh
omarchy plugin validate ~/.config/omarchy/plugins/io.github.kevinalfito69.system-graphs
omarchy-shell shell rescanPlugins
omarchy plugin enable io.github.kevinalfito69.system-graphs --section right --index 0
```

If you used the original local prototype, disable it first to avoid showing two widgets:

```sh
omarchy plugin disable vinfix.system-graphs
```

Installation and placement are handled by Omarchy. The plugin itself does not rewrite your shell configuration, add keybindings, download software or install a systemd service.

## Usage and configuration

Hover over a graph to read its details. The first sample arrives after approximately one second, and the history fills gradually. A dot after a label means data is not ready or has become unavailable; the tooltip provides status. A failed sampler is retried after five seconds.

Settings live directly on this widget's entry in `~/.config/omarchy/shell.json`, under `bar.layout.left`, `center` or `right`:

```json
{
  "id": "io.github.kevinalfito69.system-graphs",
  "graphWidth": 76,
  "historySeconds": 60,
  "networkMode": "traffic",
  "netFloorKiB": 1
}
```

| Setting | Default | Meaning |
| --- | --- | --- |
| `graphWidth` | `76` | Width of each horizontal graph; clamped to 48–160 pixels. |
| `historySeconds` | `60` | Retained one-second samples; clamped to 15–180. |
| `networkMode` | `traffic` | `traffic` for download/upload, or `signal` for Wi-Fi quality (0–100%). |
| `netFloorKiB` | `1` | Combined download + upload noise floor in KiB/s. The graph subtracts it once per sample before auto-scaling; tooltip rates stay exact. `0` disables the floor. |
| `showLabels` | `true` | Show the CPU/RAM/NET caption over each graph. `false` renders the graphs only. |

The default horizontal widget is 236 pixels wide. A vertical bar stacks the three graphs. To move it:

```sh
omarchy bar move io.github.kevinalfito69.system-graphs --section left
```

The third graph displays traffic by default. Its Wi-Fi percentage is a signal-quality estimate, not link speed or internet reliability. Wired connections have traffic data but no Wi-Fi signal value. Network rates remain available in the tooltip in signal mode.

## Metrics and limitations

- **CPU:** delta of Linux aggregate CPU counters; idle and I/O wait are treated as idle. Guest time is not counted a second time. Range: 0–100% across all cores.
- **RAM:** `MemTotal - MemAvailable` (falling back to `MemFree` if unavailable). This is memory pressure-oriented usage, not the sum of process RSS.
- **Traffic:** received/transmitted byte-counter deltas divided by elapsed monotonic time. Units are B/s, KiB/s and MiB/s. The plotted stack scales to the largest RX+TX sample in the visible history, with a minimum range of 1 KiB/s; graph height is not a percentage of connection capacity.
- **Interface:** the default IPv4 route with the lowest metric, otherwise IPv6, otherwise an active non-loopback interface. Counters reset safely when the selected interface changes. Complex VPN split tunnels and policy routing may not be represented completely.
- **Wi-Fi:** driver-reported link quality from `/proc/net/wireless`, normalized against 70. Driver support and quality scales vary. Ethernet, some drivers and VPN interfaces have no value; no synthetic signal value is shown.
- Each bar instance starts one lightweight Python sampler, so multiple monitors may each have a sampler. History is in memory and resets when reloaded.

## Permissions and data

The QML widget launches only the included Python script. The script reads `/proc/stat`, `/proc/meminfo`, `/proc/net/dev`, `/proc/net/route`, `/proc/net/ipv6_route`, `/proc/net/wireless` and `/sys/class/net/*/operstate`. Samples are sent to the widget through stdout. No telemetry, remote requests, credential access, persistent metric storage or privileged operations are used. Omarchy plugins run in the user's desktop session.

## Disable, update and remove

```sh
omarchy plugin disable io.github.kevinalfito69.system-graphs
omarchy plugin enable io.github.kevinalfito69.system-graphs
omarchy plugin update io.github.kevinalfito69.system-graphs
omarchy plugin remove io.github.kevinalfito69.system-graphs
```

`update` requires a Git-installed copy. Removal is handled by Omarchy's confirmation flow and removes the widget's plugin files and layout entry. There is no background service or saved metrics to clean up.

## Troubleshooting and development

If missing from the bar, run `omarchy-shell shell rescanPlugins`, check `omarchy plugin list --json`, and enable the published ID. Old Waybar-based Omarchy versions are unsupported. Check that `python3` exists and the listed `/proc` paths are readable if the tooltip reports an unavailable sampler.

```sh
python3 -m unittest discover -s tests -v
omarchy plugin validate .
python3 tests/qml_smoke.py
```

See [validation notes](docs/VALIDATION.md), [publication checklist](docs/PUBLISHING.md), and [submission draft](docs/SUBMISSION.md). [Panduan Bahasa Indonesia](docs/README.id.md).

## License

[MIT](LICENSE), copyright 2026 Kevin Alfito. Omarchy and Quickshell are external dependencies; this project does not bundle them.
