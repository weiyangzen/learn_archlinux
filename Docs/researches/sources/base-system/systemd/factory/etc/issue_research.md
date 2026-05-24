# Research: sources/base-system/systemd/factory/etc/issue

Source group: `group-008426-a2bb9ae56837`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/factory/etc/issue`

### Purpose
Defines the pre-login console banner template (`/etc/issue`) used by `agetty`/TTY login prompts. It presents basic host/runtime identity before authentication.

### Important Symbols / Configuration
Template content:
- `\S`: Operating system name (from system identification metadata)
- `\r`: Kernel release
- `\m`: Machine hardware name/architecture
- `\l`: TTY line name

Rendered format is effectively:
`<OS name>`
`Kernel <kernel-release> on an <machine> (<tty>)`

### Dependencies
- `agetty` (or compatible getty) must be configured to display `/etc/issue`.
- Escape expansion depends on getty/system login tooling behavior.
- Runtime values come from kernel/uname and OS metadata.

### Integration Role
Part of base-system identity UX in early local login flow (physical/virtual console). It helps operators verify environment/arch/kernel at first prompt, especially during provisioning, recovery, or multi-host operations.

### Risks / Caveats
- Minor information disclosure: kernel version, architecture, and terminal line are visible pre-auth.
- Wording assumes English grammar (“on an …”), which may read awkwardly for some machine strings/locales.
- If getty config disables issue display, this file has no effect.

### Study Notes
- Useful to compare with `/etc/issue.net` for remote banners (if present).
- Verify whether this repository’s `systemd/factory` pipeline installs this verbatim or patches per distro profile.
- If hardening is required, consider reducing exposed version details while retaining operator utility.

