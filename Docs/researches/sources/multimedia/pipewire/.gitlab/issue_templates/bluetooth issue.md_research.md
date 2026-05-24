# Research: sources/multimedia/pipewire/.gitlab/issue_templates/bluetooth issue.md

Source group: `group-025520-86b7b3f443fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/.gitlab/issue_templates/.gitkeep`
- **Purpose**: Empty placeholder to keep the `issue_templates/` directory tracked in Git when no other files are present.
- **Important symbols/configuration**: None (empty file).
- **Dependencies**: Git behavior around tracking directories (Git tracks files, not folders).
- **Integration role**: Repository hygiene; ensures GitLab issue template directory exists in tree layout.
- **Risks**: None functionally; low-value noise if directory always has real template files.
- **Study notes**: Treat as structural metadata, not source logic.

### `sources/multimedia/pipewire/.gitlab/issue_templates/bluetooth issue.md`
- **Purpose**: GitLab issue template specialized for PipeWire Bluetooth bug reports; enforces collection of reproducibility and environment diagnostics.
- **Important symbols/configuration**:
  - Requested fields: `pipewire --version`, `/etc/os-release` `PRETTY_NAME`, DE, `uname -r`, `bluetoothctl --version`, `lsusb`, `bluetoothctl devices`.
  - Attachment guidance: `pw-dump > pw-dump.log` and Bluetooth debug log via linked troubleshooting wiki.
  - Explicit prompt to test `master` and compare with PulseAudio (`pulseaudio --version`).
- **Dependencies**:
  - GitLab issue template discovery via `.gitlab/issue_templates/`.
  - Runtime tools expected on reporter system: PipeWire, BlueZ tools, usbutils, optionally PulseAudio.
- **Integration role**: Front-door triage quality control; increases signal for maintainers by standardizing data needed to diagnose Bluetooth stack interactions.
- **Risks**:
  - User friction from many required commands can reduce report completion quality.
  - External wiki link dependency may drift or become stale.
  - Potential privacy leakage in logs/device listings if users paste sensitive identifiers.
- **Study notes**: Good example of subsystem-specific bug intake; compare with generic template to see minimum vs specialized diagnostic baseline.

### `sources/multimedia/pipewire/.gitlab/issue_templates/issue.md`
- **Purpose**: General PipeWire issue template for non-Bluetooth reports.
- **Important symbols/configuration**:
  - Baseline environment fields: PipeWire version, distro, DE, kernel.
  - Structured bug-report sections: description, reproducibility, steps, actual vs expected.
  - Attachment hint: `pw-dump > pw-dump.log`.
- **Dependencies**:
  - GitLab issue template mechanism.
  - Availability of `pipewire` and `pw-dump` on reporter system.
- **Integration role**: Default triage contract for maintainers; ensures reports include minimum actionable runtime context.
- **Risks**:
  - Less subsystem detail than specialized templates may lead to follow-up back-and-forth.
  - Same potential for incomplete reports if users skip command output.
- **Study notes**: This is the baseline template; specialized templates (like Bluetooth) layer additional diagnostics on top of this pattern.

