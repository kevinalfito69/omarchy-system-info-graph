### Repository URL

https://github.com/kevinalfito69/omarchy-system-info-graph

### Category

System

### Tags

bar, quickshell, system

### Suggest a missing tag

_No response_

### Maintainer notes

DRAFT — review all checklist statements and mark them checked only after owner confirmation. Marketplace submission is pending.

System Graphs adds live CPU, RAM and network traffic history to the Omarchy Quattro bar. It follows the active theme and can show Wi-Fi signal quality instead of network traffic. It supports horizontal and vertical bars. Root preview.png is an actual desktop screenshot of the same graph UI, captured from the local prototype.

The only external executable used by the runtime is python3, running the bundled collect.py. It reads Linux /proc and /sys metrics once per second and emits JSON through stdout. No remote downloads, network requests, credentials, elevated privileges, persistent metrics or extra services are used. Installation/removal use standard Omarchy plugin commands. Compatibility target: Omarchy Quattro; tested with 4.0.4-1. The plugin is new and uses the permanent ID io.github.kevinalfito69.system-graphs; the original local prototype was vinfix.system-graphs.

### Submission checklist

- [ ] The repository is public and contains installation and removal instructions.
- [ ] I have documented the plugin license and any external dependencies.
- [ ] I confirm that I own or have permission to submit this plugin and its preview assets.
- [ ] The plugin does not overwrite user configuration without explicit consent.
- [ ] I understand that approval is for listing and is not a security review.
