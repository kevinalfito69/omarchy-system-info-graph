# Validation record

Date: 2026-09-21. Host: Omarchy 4.0.4-1.

| Check | Result |
| --- | --- |
| `omarchy plugin validate .` | Passed with exit code 0. |
| `python3 -m unittest discover -s tests -v` | Six tests passed: CPU/RAM, rate timing, interface change, reset counters, unchanged CPU counters and unavailable signal. |
| `python3 tests/qml_smoke.py` | Passed: actual Widget.qml loaded in isolated offscreen Quickshell, produced live samples, switched horizontal/vertical geometry and processed a theme palette change. |
| QML lint | Passed without warnings using a temporary `qs` import mapping to installed Omarchy Ui/Commons. This is included in the smoke test. |
| Actual desktop screenshot | Captured with grim directly from the installed prototype widget; CPU, RAM and traffic were visible on the live bar. |
| ID availability | Not found in the marketplace registry snapshot downloaded on 2026-09-21, including retired IDs; recheck before publication. |
| Public install / marketplace submission | Public repository exists at the README URL; install from Git and marketplace submission remain pending. |

The smoke test creates its temporary module aliases outside the repository and does not alter the desktop or change the user's theme. The package contains no symlinks. It uses `qmllint` (or Arch's `/usr/lib/qt6/bin/qmllint`) and `quickshell`, in addition to Python 3. These are test tools, not additional runtime processes on the desktop.

Screenshots show the existing local prototype (`vinfix.system-graphs`). The prepared publication copy uses `io.github.kevinalfito69.system-graphs`, scoped QML bindings, the equivalent direct font-family property, and a process-state handler compatible with QML lint. These changes retain the visible layout. The final publication copy was tested separately using the smoke test.

Actual Wi-Fi hardware quality, multi-monitor lifecycle, complex VPN routing, a full desktop theme change, and install/remove of the public Git URL remain manual checks. Current screenshots do not demonstrate Wi-Fi signal because the selected connection exposes traffic without a wireless quality value.

## Repeat locally

```sh
omarchy plugin validate .
python3 -m unittest discover -s tests -v
node --test tests/test_traffic_canvas.cjs
python3 tests/qml_smoke.py
```

## Desktop release check

After installing the publication copy, confirm it appears in `omarchy plugin list --json`; hover each graph; select signal mode on Wi-Fi hardware; move the bar vertically if desired; switch themes and confirm the palette follows; disable and re-enable the widget. Finally remove the test installation with `omarchy plugin remove io.github.kevinalfito69.system-graphs` and confirm the bar remains usable. Take any additional screenshots from that final public-ID installation before submission if needed.
