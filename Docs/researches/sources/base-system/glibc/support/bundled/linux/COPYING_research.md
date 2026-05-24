# Research: sources/base-system/glibc/support/bundled/linux/COPYING

Source group: `group-002617-b17d9c0e8d56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/support/bundled/linux/COPYING`

- **Purpose**: Declares licensing terms for the bundled Linux kernel material in this tree. It is a legal notice, not functional code.
- **Important symbols/configuration**:
  - `SPDX-License-Identifier: GPL-2.0 WITH Linux-syscall-note`
  - References canonical license texts:
    - `LICENSES/preferred/GPL-2.0`
    - `LICENSES/exceptions/Linux-syscall-note`
  - Points to `Documentation/process/license-rules.rst` for multi-license handling and rules.
- **Dependencies**: Depends on referenced license/rules documents for full interpretation of obligations and exceptions.
- **Integration role**: Serves as the governing contribution/license umbrella for Linux kernel content bundled under `glibc/support/bundled/linux`; establishes legal compatibility boundaries for reuse and distribution.
- **Risks**:
  - Misreading “GPL-2.0 only + syscall exception” can cause incorrect downstream licensing assumptions.
  - File explicitly says additional licenses may apply; relying only on this notice is incomplete.
  - If referenced docs are absent in a trimmed/bundled snapshot, compliance review may be weakened.
- **Study notes**:
  - Treat this as an entry point; verify actual per-file SPDX headers in bundled kernel sources.
  - For compliance work, follow through to the cited `LICENSES/*` and license-rules documentation rather than stopping at this summary notice.

