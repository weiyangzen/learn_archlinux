# Research: sources/virtualization-containers/buildah/internal/mkcw/embed/asm/entrypoint_amd64.s

Source group: `group-027268-b4aab04c53ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/internal/mkcw/embed/asm/doc.md`

**Purpose**
- Tiny design note: if a target toolchain can compile plain assembly, this path should be built with that toolchain.

**Important symbols/configuration**
- No code symbols.
- Implies a build-time decision around target toolchain capability.

**Dependencies**
- Depends conceptually on availability of a target assembler/toolchain for plain `.s` sources.

**Integration role**
- Documentation cue for how this assembly-based embed path is expected to be compiled in cross/target builds.

**Risks**
- Very minimal guidance; lacks concrete build flags/tool names, so behavior may be ambiguous across environments.

**Study notes**
- Treat as intent-only documentation; confirm actual build logic elsewhere (Makefile/Go build scripts) before drawing conclusions.


### `sources/virtualization-containers/buildah/internal/mkcw/embed/asm/entrypoint_amd64.s`

**Purpose**
- Defines a minimal x86_64 Linux `_start` entrypoint that prints a fixed error/info message to `stderr` and exits with status `1`.

**Important symbols/configuration**
- `msg`: rodata string:  
  `"This image is designed to be run as a confidential workload using libkrun.\n"`
- `_start`: process entry symbol.
- Syscalls used directly:
  - `write` (`rax=1`) to `fd=2` (`stderr`)
  - `exit` (`rax=60`) with `status=1`
- Hardcoded message length: `rdx=75`.

**Dependencies**
- Linux x86_64 syscall ABI.
- Assembler/linker support for ELF sections and symbols.
- No libc/runtime dependency (raw syscall-only startup).

**Integration role**
- Acts as a guard/fallback executable payload for AMD64 images produced in this embed path, signaling the image should run as a confidential workload (libkrun context) rather than normal execution.

**Risks**
- Hardcoded byte length (`75`) can become wrong if message text changes, causing truncation or extra bytes.
- Architecture-specific (`amd64`) and syscall-number-specific; non-portable to other OS/arch.
- Uses direct `_start`; bypasses runtime init and error handling conventions.

**Study notes**
- If modified, recompute string length or derive it via labels to avoid drift.
- Verify linker entrypoint and section placement in surrounding build rules.
- Confirm whether equivalent stubs exist for other architectures for behavior parity.

