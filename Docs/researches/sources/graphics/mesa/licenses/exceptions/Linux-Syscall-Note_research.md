# Research: sources/graphics/mesa/licenses/exceptions/Linux-Syscall-Note

Source group: `group-020672-76c3dca2daae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/licenses/exceptions/Linux-Syscall-Note`

**Purpose**
- Documents the SPDX license exception `Linux-syscall-note`.
- Clarifies how Linux kernel UAPI headers can be used in user-space code, including non-GPL applications, when paired correctly with specific GPL/LGPL SPDX identifiers.

**Important symbols / configuration**
- `SPDX-Exception-Identifier: Linux-syscall-note`
- `SPDX-URL: https://spdx.org/licenses/Linux-syscall-note.html`
- `SPDX-Licenses:` allowed base licenses:
  - `GPL-2.0`, `GPL-2.0+`, `GPL-1.0+`
  - `LGPL-2.0`, `LGPL-2.0+`, `LGPL-2.1`, `LGPL-2.1+`
  - `GPL-2.0-only`, `GPL-2.0-or-later`
- Required usage form:
  - `SPDX-License-Identifier: <SPDX-License> WITH Linux-syscall-note`

**Dependencies**
- Depends on SPDX tooling/processes correctly parsing `WITH <exception>`.
- Depends on the listed base license identifiers; exception is not standalone.

**Integration role in repo**
- Serves as licensing metadata reference in Mesa’s license exception catalog.
- Supports compliance workflows for files (especially kernel-derived UAPI headers) that need explicit syscall-note treatment.

**Risks / compliance pitfalls**
- Misapplying the exception to licenses not listed in `SPDX-Licenses`.
- Treating the exception as a separate license instead of a modifier.
- Using incorrect SPDX syntax (missing `WITH`).
- Assuming broader scope than stated (note is specific to syscall/UAPI context).

**Study notes**
- The embedded text emphasizes: normal syscall use by user programs is not considered derivative work.
- It also reiterates kernel GPL version expectations in this context (v2 language as written in note text).

