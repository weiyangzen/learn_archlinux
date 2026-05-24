# Research: sources/virtualization-containers/buildah/internal/mkcw/embed/entrypoint_ppc64le.s

Source group: `group-027267-35032161c73d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/internal/mkcw/embed/check.sh`
- **Purpose**: Cross-arch validation script for minimal `entrypoint_*` binaries used by `mkcw` embedding flow.
- **Important symbols/config**:
  - `expected`: exact stderr text expected from each entrypoint.
  - `GOARCH` loop: `amd64 arm64 ppc64le s390x`.
  - `QEMUARCH` mapping: translates Go arch names to QEMU binary names (`amd64 -> x86_64`, `arm64 -> aarch64`).
  - Invokes `make -C ../../.. internal/mkcw/embed/entrypoint_$GOARCH`.
- **Dependencies**:
  - Build system target in top-level `Makefile`.
  - QEMU user emulators (`qemu-x86_64`, `qemu-aarch64`, etc.).
  - Bash.
- **Integration role**: CI/local guard ensuring generated per-arch launcher stubs produce the exact user-facing message.
- **Risks**:
  - Brittle string equality: newline/whitespace/message edits break test.
  - Requires QEMU binaries installed for all listed arches.
  - Assumes relative path layout and make target stability.
- **Study notes**: Good indicator that message text is a compatibility contract, not just informational logging.

### `sources/virtualization-containers/buildah/internal/mkcw/embed/doc.go`
- **Purpose**: Package doc context for the tiny custom entrypoint approach.
- **Important symbols/config**:
  - Comment explains design: custom `_start` avoids full stdlib startup; runtime may still be linked.
  - `package main`.
- **Dependencies**: Go toolchain/package doc conventions.
- **Integration role**: Documents why assembly `_start` files exist in this directory.
- **Risks**: Comment can drift from actual linker/runtime behavior across Go versions.
- **Study notes**: Motivates binary-size-focused architecture-specific assembly stubs.

### `sources/virtualization-containers/buildah/internal/mkcw/embed/entrypoint.go`
- **Purpose**: Minimal Go package anchor (`package main`) for assembling/linking entrypoint artifacts.
- **Important symbols/config**: No functions; relies on external assembly-defined `_start`.
- **Dependencies**: Go build/link pipeline.
- **Integration role**: Enables Go build target to include architecture-specific `.s` startup code.
- **Risks**: If build tags/arch selection are misconfigured elsewhere, this file alone gives no safeguards.
- **Study notes**: Intentional “empty” Go source is a scaffold for assembly-first executable output.

### `sources/virtualization-containers/buildah/internal/mkcw/embed/entrypoint_amd64.gz`
- **Purpose**: Compressed binary artifact for amd64 entrypoint stub.
- **Important symbols/config**: Binary gzip payload (not human-readable source).
- **Dependencies**: Decompression/embedding path in build system (not shown here).
- **Integration role**: Likely shipped/embedded runtime blob consumed by `mkcw` flows.
- **Risks**:
  - Opaque artifact in source tree complicates review/auditing.
  - Potential drift from `.s` source if regeneration process is not enforced.
- **Study notes**: Treat as generated output; verify provenance via build targets/scripts before trusting changes.

### `sources/virtualization-containers/buildah/internal/mkcw/embed/entrypoint_amd64.s`
- **Purpose**: amd64 custom process entrypoint that prints fixed guidance text and exits.
- **Important symbols/config**:
  - `msg` static data (75 bytes, includes trailing `\n`).
  - `_start` performs `write(2, msg, 75)` then `exit(1)`.
  - Syscall numbers: `write=1`, `exit=60` for x86_64 Linux.
- **Dependencies**: Go assembler syntax and Linux syscall ABI for amd64.
- **Integration role**: User-facing failure/help message when image is run outside expected confidential-workload runtime.
- **Risks**:
  - Hardcoded syscall numbers/register usage are architecture/ABI fragile.
  - Hardcoded message length must match literal length.
- **Study notes**: Uses stderr (`fd=2`) intentionally so message is visible in failure paths.

### `sources/virtualization-containers/buildah/internal/mkcw/embed/entrypoint_arm64.s`
- **Purpose**: arm64 equivalent of minimal `_start` message+exit behavior.
- **Important symbols/config**:
  - Same 75-byte `msg`.
  - Registers: `R8` syscall number, `R0-R2` args.
  - Syscalls: `write=64`, `exit=93` (AArch64 Linux).
- **Dependencies**: Go asm + AArch64 Linux syscall convention.
- **Integration role**: Maintains behavior parity with amd64 on arm64 images.
- **Risks**: Same hardcoded ABI/message-length coupling.
- **Study notes**: Confirms per-arch syscall table differences handled explicitly.

### `sources/virtualization-containers/buildah/internal/mkcw/embed/entrypoint_ppc64le.s`
- **Purpose**: ppc64le entrypoint stub with same stderr message and exit code.
- **Important symbols/config**:
  - `write` then `exit` via `R0` syscall number, args in `R3-R5`.
  - Syscalls: `write=4`, `exit=1` (ppc64 Linux ABI).
- **Dependencies**: Go asm + ppc64le syscall ABI.
- **Integration role**: Extends consistent confidential-workload guidance to ppc64le.
- **Risks**: ABI details are non-portable; easy to break during refactors.
- **Study notes**: Shows why per-arch files are required instead of one shared assembly implementation.

### `sources/virtualization-containers/buildah/internal/mkcw/embed/entrypoint_s390x.s`
- **Purpose**: s390x implementation of the same tiny entrypoint contract.
- **Important symbols/config**:
  - Uses `R1` syscall number, args `R2-R4`.
  - Syscalls: `write=4`, `exit=1` for s390x Linux ABI.
- **Dependencies**: Go asm + s390x Linux syscall conventions.
- **Integration role**: Ensures message/exit semantics are uniform across supported architectures.
- **Risks**:
  - Register/syscall assumptions tightly bound to ABI specifics.
  - Message/string length drift risk remains.
- **Study notes**: Cross-file pattern indicates strict behavioral consistency is intentional and tested by `check.sh`.

