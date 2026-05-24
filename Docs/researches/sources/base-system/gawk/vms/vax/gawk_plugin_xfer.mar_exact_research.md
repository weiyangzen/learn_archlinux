# Research: sources/base-system/gawk/vms/vax/gawk_plugin_xfer.mar_exact

Source group: `group-002194-206ca6df4c06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/gawk/vms/vax/ChangeLog](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/vms/vax/ChangeLog)
- **Purpose:** Historical log for the `vms/vax` support directory in gawk.
- **Important symbols/config:** No code symbols; key content is release-tag entries (`4.1.1` through `5.4.0`) and dates.
- **Dependencies:** Human-maintained metadata only.
- **Integration role:** Shows this directory is mostly release-maintenance tracked by Arnold Robbins, with the initial 2013 entry by John Malmberg introducing experimental VAX/VMS plugin-support files.
- **Risks:** Limited technical detail; cannot infer behavior changes beyond “release tar ball made.” Not a reliable source for implementation-level decisions.
- **Study notes:** The 2013-12-29 entry is the anchor: it explicitly states these files were experimental for future dynamic extension support on VAX/VMS.

### [sources/base-system/gawk/vms/vax/gawk_plugin_xfer.mar_exact](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/vms/vax/gawk_plugin_xfer.mar_exact)
- **Purpose:** Macro-32 source defining an exact-case transfer vector section for plugin-related symbols.
- **Important symbols/config:**
  - `.PSECT GAWK_PLUGIN_XFERVECTORS ...` defines the shared/executable vector psect.
  - `.EXTERNAL plugin_is_GPL_compatible` references GPL-compatibility marker symbol.
  - `.TRANSFER dl_load` plus `JMP L^dl_load+2` creates a transfer entry for `dl_load`.
- **Dependencies:** VAX Macro-32 assembler semantics, linker behavior for transfer vectors/universal symbols.
- **Integration role:** Likely enables plugin loader symbol exposure with preserved case expectations for VMS/VAX dynamic extension plumbing.
- **Risks:** Architecture/toolchain-specific; fragile if assembler/linker conventions differ. The `+2` jump convention is low-level and easy to break if calling conventions change.
- **Study notes:** Very small, focused shim; behavior is mostly in symbol/export mechanics, not business logic.

### [sources/base-system/gawk/vms/vax/gawk_plugin_xfer.opt](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/vms/vax/gawk_plugin_xfer.opt)
- **Purpose:** VMS linker/options file controlling symbol export and case handling.
- **Important symbols/config:**
  - `CASE_SENSITIVE=YES` enforces exact symbol case.
  - `UNIVERSAL=plugin_is_GPL_compatible`
  - `UNIVERSAL=dl_load`
  - Commented `CLUSTER`/`COLLECT` lines suggest optional section grouping not currently active.
- **Dependencies:** OpenVMS linker option-file processing.
- **Integration role:** Complements the `.mar_exact` transfer-vector source by ensuring required plugin symbols are universally visible with exact case.
- **Risks:** Case sensitivity can break compatibility with components expecting folded/uppercase symbol names. Commented directives may hide unresolved layout/packaging decisions.
- **Study notes:** This file is the policy side; the `.mar_exact` file is the mechanism side.

### [sources/base-system/gawk/vms/vax/macro32_exactcase.com](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/vms/vax/macro32_exactcase.com)
- **Purpose:** DCL helper script to create/use a patched Macro-32 compiler binary for exact-case behavior.
- **Important symbols/config:**
  - `patched_macro = "sys$disk:[]macro32_exactcase.exe"`
  - Copies `sys$system:macro32.exe` and applies patch `@[.vms]macro32_exactcase.patch` if missing.
  - If `p1` exists, defines user `macro32` to patched binary and runs `macro/lis 'p1'`.
- **Dependencies:** OpenVMS DCL, `patch` utility, system Macro-32 binary, patch file path.
- **Integration role:** Build-time tooling wrapper; injects patched assembler behavior before assembling transfer-vector source.
- **Risks:** Binary patching is brittle across Macro-32 versions/builds; path assumptions (`@[.vms]...`) can fail by directory layout. Silent no-op if input file not found.
- **Study notes:** Script is intentionally conservative (patches a copy, not system binary), but still tightly coupled to binary offsets in the patch file.

### [sources/base-system/gawk/vms/vax/macro32_exactcase.patch](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/vms/vax/macro32_exactcase.patch)
- **Purpose:** Patch script for `macro32_exactcase.exe` to alter one instruction controlling case behavior.
- **Important symbols/config:**
  - Targets binary location `^X00012B1D`.
  - Replaces `BICB2 #^X00000020,R3` with `BICB2 #^X00000000,R3`.
  - Patch script structure appears in VMS patch utility command format (`SE`, `RE /I`, `EXIT`, `U`).
- **Dependencies:** Exact binary layout of target Macro-32 executable and compatible patch tool syntax.
- **Integration role:** Core enabler behind “exact case” workflow referenced by the DCL script and experimental plugin export files.
- **Risks:** Extremely version-sensitive; offset mismatch can corrupt or invalidate patched compiler. No validation/checksum guards shown in this snippet.
- **Study notes:** The semantic intent is clear: disable bit-clearing mask `0x20` (likely ASCII case-folding path), forcing case preservation during assembly/symbol handling.

