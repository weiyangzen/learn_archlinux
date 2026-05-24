# Research: sources/security/libcap/contrib/bug216610/package_fns.sh

Source group: `group-026749-af66d9facd8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/libcap/contrib/bug216610/.gitignore`
- **Purpose**: Keeps local build artifacts and generated files out of version control for this experiment directory.
- **Important entries**:
  - `*~`: editor backup files.
  - `arms`: marker file created by `make arms`.
  - `Dockerfile`: generated from `mkdocker.sh` (not intended as canonical source).
- **Dependencies/Integration**: Matches Makefile behavior (`arms` target touches `arms`; `Dockerfile` can be generated).
- **Risks**: Generated `Dockerfile` is ignored, so local Docker changes can be lost or diverge silently from script-generated content.
- **Study notes**: Treat `mkdocker.sh` as source of truth for container build recipe.

---

### `sources/security/libcap/contrib/bug216610/Dockerfile`
- **Purpose**: Cross-compilation container image for ARM/ARM64 toolchains.
- **Important configuration**:
  - Base: `debian:latest`.
  - Installs: `gcc/binutils` for `arm-linux-gnueabi` and `aarch64-linux-gnu`.
  - Creates `/shared` mount point.
  - Adds `builder` user with fixed UID/GID `1000`.
- **Dependencies**: Requires Debian package repositories; intended for Docker runtime with bind-mounted source.
- **Integration role**: Used by `make arms` flow to build non-native `.syso` artifacts via containerized toolchains.
- **Risks**:
  - `debian:latest` is non-reproducible over time.
  - Hardcoded UID/GID may mismatch host user.
  - User creation via direct `/etc/passwd`/`/etc/shadow` edits is brittle.
- **Study notes**: Compare with `mkdocker.sh`; this file appears generated/static variant, while script emits host-mapped UID/GID.

---

### `sources/security/libcap/contrib/bug216610/Makefile`
- **Purpose**: Orchestrates building a Go binary (`CGO_ENABLED=0`) that links C object code via `.syso`.
- **Important symbols/config**:
  - `GOTARGET=$(GOHOSTOS)_$(GOARCH)` via `go env`.
  - `all: go/fib`.
  - `go/fib` depends on Go sources, arch-specific assembly, generated `.syso`, and generated linkage Go file.
  - Native build rule uses `GCC=gcc ./c/gcc.sh ... -> fib_<target>.syso`.
  - `package_fns.sh` generates `go/fibber/linkage.go` from symbols in `.syso`.
  - `arms` target runs Docker cross-build and moves `c/*.syso` into `go/fibber/`.
- **Dependencies**:
  - Go toolchain, GCC, objdump/binutils, shell scripts (`c/gcc.sh`, `package_fns.sh`, `mkdocker.sh`, `c/build.sh`), Docker for cross-arch.
- **Integration role**: Central glue between C compilation, symbol-export wrapping, Go linker inputs, and optional cross-arch preparation.
- **Risks**:
  - Tight coupling to file naming conventions (`fibs_<target>.s`, `fib_<target>.syso`).
  - Cross-build path depends on Docker image/tag `expt` and interactive flags.
  - Potential portability issues (`-v ...:z` SELinux-specific usage appears elsewhere).
- **Study notes**: Key experimental flow is “compile C to `.syso` + generate Go symbol bridge + build Go without cgo.”

---

### `sources/security/libcap/contrib/bug216610/README.md`
- **Purpose**: Explains experiment motivation and method for linking C into non-cgo Go binaries, tied to libcap `psx` bug context.
- **Key technical points**:
  - Target problem: avoid `CGO_ENABLED=1`/`libc`/`libpthread` dependency for embedded-like scenarios.
  - Uses `.syso` object embedding and custom wrapper (`c/gcc.sh`) to make objects acceptable to Go internal linker.
  - Documents suspected linker issue around `R_X86_64_PC32` relocations into `.rodata.cst8`; workaround rewrites references to `.text`.
  - Architecture coverage claimed: `linux_amd64` and `linux_arm`; cross-compilation via Docker; arm64 intent noted as future.
- **Dependencies**: References Go runtime behavior, Go linker internals, libcap `psx` package, Docker for cross builds.
- **Integration role**: Authoritative rationale + build/run instructions for this contrib experiment.
- **Risks**:
  - Explicitly described as fragile and unsupported by Go team.
  - Behavior may break across Go/GCC/linker version changes.
  - Documentation includes historical/future statements that may drift from current repo state.
- **Study notes**: Treat as design memo; verify claims against current scripts and actual supported arch files before relying in production.

---

### `sources/security/libcap/contrib/bug216610/mkdocker.sh`
- **Purpose**: Generates `Dockerfile` content dynamically for cross-compilation setup.
- **Important symbols/config**:
  - Heredoc emits Debian base + ARM/ARM64 cross toolchains.
  - Injects host `id -u`/`id -g` into generated `builder` user entry.
- **Dependencies**: Requires `bash`, `id`; output consumed by Makefile target `Dockerfile`.
- **Integration role**: Provides reproducible way (within current environment) to regenerate ignored `Dockerfile`.
- **Risks**:
  - Still depends on `debian:latest` and apt availability.
  - Direct `/etc/passwd` edits remain fragile.
  - Output can vary by invoking user IDs, affecting portability/caching.
- **Study notes**: This script is the maintainable source; checked-in Dockerfile may be stale relative to current host IDs.

---

### `sources/security/libcap/contrib/bug216610/package_fns.sh`
- **Purpose**: Auto-generates Go bridge code to call C functions embedded in a `.syso` object.
- **Important symbols/config**:
  - Inputs: `<package> <file.syso>`.
  - Validates second arg exists and has `.syso` suffix.
  - Emits Go code:
    - `func syso(cFn, state unsafe.Pointer)` declaration (indirect call gateway).
    - `sysoCaller` wrapper with `.call(...)`.
    - Per-symbol bindings using `//go:linkname _<sym> <sym>` and `var syso__<sym>`.
  - Symbol discovery pipeline: `objdump -x | grep 'g     F' | awk '{print $6}'`.
- **Dependencies**: `bash`, `objdump`, standard text tools (`grep`, `awk`), Go compiler support for `//go:linkname`.
- **Integration role**: Generates `go/fibber/linkage.go` used by Makefile build; bridges C symbol addresses into Go-callable pointers without cgo.
- **Risks**:
  - Relies on specific `objdump -x` output format; toolchain differences can break parsing.
  - `//go:linkname` is low-level and version-sensitive.
  - No filtering/namespace checks on extracted symbols; unintended global functions could be exposed.
- **Study notes**: Core mechanism for “nocgo + C” integration is symbol-address plumbing, not type-safe FFI; correctness depends on calling convention glue elsewhere.

