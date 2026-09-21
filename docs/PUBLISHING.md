# Marketplace publication preparation

Prepared on 2026-09-21 against the [Omarchy publishing guide](https://plugins.omarchy.org/publish.html), [development guide](https://plugins.omarchy.org/develop.html) and [marketplace submission instructions](https://github.com/omacom/omarchy-plugin-marketplace/blob/main/SUBMISSION.md).

## Listing metadata

| Field | Prepared value |
| --- | --- |
| Name | System Graphs |
| Permanent ID | `io.github.kevinalfito69.system-graphs` |
| Version | `1.0.0` |
| Author | Kevin Alfito |
| License | MIT |
| Category | `System` |
| Tags | `bar`, `quickshell`, `system` |
| Public repository | `https://github.com/kevinalfito69/omarchy-system-info-graph` |
| Issue title | `[Plugin]: System Graphs` |
| Preview | Root `preview.png` |

The repository is public. The ID was not found in the marketplace registry downloaded on 2026-09-21, including retired IDs. Recheck before submitting because names can be registered later.

## Prepared locally

- One plugin, with `manifest.json` and its QML entry point at repository root.
- README with requirements, usage, settings, installation, removal, update and data-access descriptions.
- MIT license and author information.
- Actual desktop capture at `preview.png`; contextual capture at `docs/screenshots/bar.png`.
- Validation and repeatable metric/QML tests.
- Submission body in `SUBMISSION.md`, kept as a draft with unconfirmed checkboxes.

The root preview is a 242 × 26 PNG, about 2.2 KiB. The marketplace accepts optional root previews named `preview.png`, `.jpg`, `.jpeg`, `.webp` or `.avif`, limited to 50 MB / 40 megapixels, and performs its own optimization. The small original screenshot is intentionally retained without a fabricated frame or simulated statistics.

## Remaining publication steps

1. Confirm the permanent ID, MIT licensing and author name.
2. Keep the repository public, with `manifest.json`, `Widget.qml`, `collect.py`, `README.md`, `LICENSE` and `preview.png` at the repository root.
3. Check installation using the published repository URL in README.
4. Run the validation commands in `VALIDATION.md` on the exact revision to be submitted. Test enable/disable and removal on the published ID in a desktop session. Recheck the ID against the current registry.
5. Review all five submission checklist statements, including ownership of code and screenshot assets. Only mark statements checked when confirmed.
6. Submit through the [marketplace issue form](https://github.com/omacom/omarchy-plugin-marketplace/issues/new?template=submit-plugin.yml), using the prepared title and `SUBMISSION.md` body. For CLI submission, `gh issue create --repo omacom/omarchy-plugin-marketplace --title "[Plugin]: System Graphs" --body-file docs/SUBMISSION.md` is the equivalent after review.
7. Follow automated validation and maintainer feedback on that issue. Local validation does not imply marketplace acceptance or verification.

Marketplace submission remains pending; this document is preparation for the owner to review.
