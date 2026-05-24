# Research: sources/virtualization-containers/qemu/linux-headers/LICENSES/exceptions/Linux-syscall-note

Source group: `group-036471-72b49f4238fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/linux-headers/LICENSES/exceptions/Linux-syscall-note`

### Purpose
Defines the SPDX license exception `Linux-syscall-note`, used to mark Linux UAPI headers so they may be included by user-space programs (including non-GPL applications) without treating normal syscall usage as creating a derived work.

### Important Symbols / Configuration
- `SPDX-Exception-Identifier: Linux-syscall-note`
- `SPDX-URL: https://spdx.org/licenses/Linux-syscall-note.html`
- `SPDX-Licenses:` allowed base licenses this exception can be combined with (notably GPL/LGPL variants).
- Usage pattern:
  - `SPDX-License-Identifier: <SPDX-License> WITH Linux-syscall-note`
- Embedded legal note clarifies:
  - Normal syscall use by user programs is not considered derivative work.
  - Kernel licensing baseline is GPLv2 for relevant code unless explicitly stated otherwise.

### Dependencies
- Depends on SPDX tooling/conventions for parsing and compliance.
- Semantically tied to the listed base licenses; exception is invalid without one of them.

### Integration Role
- Acts as legal/compliance metadata in the kernel header licensing tree.
- Enables downstream projects (like QEMU consuming Linux headers) to distribute/use UAPI headers while keeping user-space licensing flexibility.
- Important for automated license scanners to avoid false GPL contamination conclusions for syscall-interface headers.

### Risks
- Misapplying the exception to non-UAPI code could create compliance errors.
- Omitting `WITH Linux-syscall-note` on eligible UAPI headers may cause overly restrictive or incorrect license interpretation.
- Legal nuance: this text is guidance for syscall/interface usage, not a blanket exception for all kernel code reuse.

### Study Notes
- Treat this as a narrowly scoped exception for interface headers, not implementation code.
- For audits, verify both parts are present: valid base SPDX license + `WITH Linux-syscall-note`.
- Cross-check with SPDX URL content when building compliance automation rules.

