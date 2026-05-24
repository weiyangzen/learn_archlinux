# Research: sources/base-system/glibc/support/bundled/linux/LICENSES/exceptions/Linux-syscall-note

Source group: `group-002618-ea32b56fe75b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/support/bundled/linux/LICENSES/exceptions/Linux-syscall-note`

### Purpose
Defines the SPDX license exception **`Linux-syscall-note`** used for Linux kernel UAPI headers. It documents that including these headers in user-space programs does not, by itself, impose GPL obligations on the user-space program.

### Important Symbols / Configuration
- `SPDX-Exception-Identifier: Linux-syscall-note`
- `SPDX-URL: https://spdx.org/licenses/Linux-syscall-note.html`
- `SPDX-Licenses:` allowed base licenses this exception can attach to (GPL/LGPL variants listed).
- `Usage-Guide:` requires SPDX syntax:
  - `SPDX-License-Identifier: <SPDX-License> WITH Linux-syscall-note`
- `License-Text:` kernel-specific clarification attributed to Linus Torvalds about syscall use and GPL version expectations.

### Dependencies
- Relies on SPDX license-expression parsing/validation in tooling.
- Semantically depends on being paired with one of the listed base licenses (`WITH Linux-syscall-note`), not used standalone.
- Used alongside Linux UAPI header licensing practice.

### Integration Role
- Acts as a legal metadata component in the bundled Linux licensing tree under glibc support files.
- Supports compliance tooling and downstream redistribution by clearly marking exception-bearing headers.
- Helps keep automated scans from over-attributing GPL copyleft effects to user-space consumers of UAPI headers.

### Risks
- Mislabeling risk: applying this exception outside intended UAPI/header contexts can create compliance errors.
- Expression risk: missing `WITH Linux-syscall-note` or pairing with unsupported base licenses may break SPDX validation.
- Interpretation risk: text is guidance, not a substitute for project-specific legal review.

### Study Notes
- Treat this as a **license exception descriptor**, not executable/config runtime code.
- For audits, verify:
  1. Exception appears only where UAPI intent is valid.
  2. Base license is in the allowed set.
  3. SPDX expression format is exact.
- Useful follow-up: cross-check with the canonical SPDX exception page for any wording/version updates.

