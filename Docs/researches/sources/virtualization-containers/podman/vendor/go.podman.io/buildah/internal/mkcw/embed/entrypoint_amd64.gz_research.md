# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/embed/entrypoint_amd64.gz

Source group: `group-035570-3ac8261e12b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/embed/entrypoint_amd64.gz`

**Purpose**
- Embedded payload for confidential-workload image assembly in `mkcw`; decompresses to a tiny `ELF64 x86_64` executable used as `/entrypoint` in the output tar.

**Important symbols / configuration**
- File is gzip-compressed (`original size ~4584 bytes`), payload is a stripped static executable.
- ELF shape: `EXEC`, entry `0x400158`, sections only `.text`, `.note.gnu.property`, `.rodata`, `.shstrtab`.
- No exported symbols/debug info (stripped).
- `.rodata` contains one message:  
  `This image is designed to be run as a confidential workload using libkrun.`
- Disassembly shows two syscalls only:
  1. `write(2, msg, 0x4b)` (writes message to stderr)
  2. `exit(1)` (non-zero exit)

**Dependencies**
- Runtime: Linux x86_64 syscall ABI only (no dynamic linker / shared libs).
- Build/integration-side: consumed as bytes via Go embed (`entrypointCompressedBytes`) and inflated with `gzip.NewReader`.

**Integration role**
- `mkcw/archive.go` decompresses this blob and writes it into generated tar as `entrypoint` with mode `0755`, owner `root:root`.
- It ships alongside `disk.img`, `krun-sev.json`, etc., in the confidential-workload artifact; behavior indicates it is a guard/stub entrypoint intended for libkrun flow.

**Risks**
- Prebuilt binary blob in vendored tree reduces auditability and provenance clarity (no source in this file).
- Architecture-specific (`amd64`) artifact; portability depends on parallel assets for other architectures.
- Hard-coded behavior (`stderr` message + `exit 1`) could surprise if invoked outside intended libkrun environment.
- No explicit integrity check at use site beyond being embedded in source tree.

**Study notes**
- Best follow-up for deeper trust review: trace upstream generation path for this binary in Buildah/libkrun sources and verify reproducibility/hash across versions.


