# Research: sources/multimedia/gstreamer/subprojects/macos-bison-binary/download-binary.py

Source group: `group-025314-880e402a9c9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/macos-bison-binary/.gitignore`
- **Purpose:** Keeps local build artifacts and editor temp files out of VCS for this subproject.
- **Important patterns:** `*.sw[op]`, `*~`, `*.tar.*`, `bison-*/`.
- **Dependencies:** None at runtime; affects Git hygiene only.
- **Integration role:** Prevents generated source trees/tarballs (`bison-*`) from polluting repo state during binary packaging workflow.
- **Risks:** Broad patterns like `*.tar.*` and `bison-*/` can hide accidentally important files if placed here manually.
- **Study notes:** Confirms this directory is intended to generate/download release tarballs and unpacked build trees locally.

### `sources/multimedia/gstreamer/subprojects/macos-bison-binary/README.md`
- **Purpose:** Minimal maintainer instructions for refreshing packaged macOS bison binaries.
- **Important workflow config:** Update `meson.build` version, run `./build-bison.sh`, do builds on both `arm64` and `x86_64`.
- **Dependencies:** Assumes Meson metadata and `build-bison.sh` are the authoritative update path.
- **Integration role:** Human process guardrail ensuring both architecture artifacts/checksums are refreshed.
- **Risks:** Very terse; does not document required toolchain (`curl`, `make`, autotools, strip) or verification steps.
- **Study notes:** Process implies per-arch deterministic tarball + checksum updates committed into Meson config.

### `sources/multimedia/gstreamer/subprojects/macos-bison-binary/build-bison.sh`
- **Purpose:** Build and package relocatable macOS bison binary tarball for the current machine arch, then update checksum in `meson.build`.
- **Important symbols/configuration:**
  - Version parsed from `meson.build`: `VER=...`.
  - Arch normalization: `arm64 -> aarch64`.
  - Source tarball: `bison-$VER.tar.gz` from GNU FTP.
  - Install prefix: `_install/`, then repack as `bison-$VER-macos-$ARCH.tar.bz2`.
  - `sed -I ''` updates checksum entry for current arch in `meson.build` (BSD/macOS sed syntax).
- **Dependencies:** `bash`, `grep`, `sed`, `curl`, `tar`, compiler toolchain, `make`, `strip`, `shasum`; network access to `ftp.gnu.org`.
- **Integration role:** Producer-side pipeline for artifacts consumed by Meson via `download-binary.py`.
- **Risks:**
  - Unquoted variables in several `rm/mv/tar` calls (low practical risk here, but shell-fragile).
  - `make -j8` is fixed parallelism, not host-adaptive.
  - Relies on macOS-specific `sed -I ''`; portability intentionally limited.
  - Uses FTP-hosted source URL over HTTPS endpoint but no signature verification beyond transport.
- **Study notes:** Script enforces subproject identity check before running, reducing accidental execution in wrong directory.

### `sources/multimedia/gstreamer/subprojects/macos-bison-binary/download-binary.py`
- **Purpose:** Download architecture/version-specific prebuilt bison tarball, verify SHA-256, extract, and print extracted dir for Meson consumption.
- **Important symbols/configuration:**
  - Naming templates: `EXTRACTDIR='bison-{}-macos-{}'`, archive `{}.tar.bz2`.
  - Source URL: `https://gstreamer.freedesktop.org/src/mirror/{archive}`.
  - Inputs: CLI args `(version, arch, tar_sha256)` plus `MESON_SOURCE_ROOT` and `MESON_SUBDIR`.
  - Output contract: prints extracted directory path to stdout without newline decoration.
- **Dependencies:** Python 3 stdlib (`ssl`, `tarfile`, `hashlib`, `urllib`), Meson-provided env vars.
- **Integration role:** Consumer-side fetch stage invoked by `meson.build` during configure.
- **Risks:**
  - TLS verification is explicitly disabled (`CERT_NONE`), enabling MITM risk; checksum check mitigates integrity only if checksum source is trusted.
  - `tarfile.extractall` without path sanitization can be risky in general; here mitigated by controlled mirrored artifact assumption.
  - Reads whole file into memory for hashing (`f.read()`), acceptable for small artifacts but not streaming-efficient.
- **Study notes:** Redownload-on-checksum-mismatch behavior plus mandatory post-download SHA check is the key trust gate.

### `sources/multimedia/gstreamer/subprojects/macos-bison-binary/meson.build`
- **Purpose:** Meson subproject metadata and bootstrap logic to make a macOS bison binary available as a program override.
- **Important symbols/configuration:**
  - Project version: `3.8.2` (drives artifact naming).
  - Arch selector: `host_machine.cpu_family()`.
  - Per-arch checksum map: keys `x86_64`, `aarch64`.
  - `run_command(py3, download-binary.py, version, arch, checksum[arch], check: true)`.
  - `meson.override_find_program('bison', ...)` points to downloaded `bin/bison`.
- **Dependencies:** Meson Python module, working Python interpreter, network and mirror availability.
- **Integration role:** Ensures build system uses a known bison binary instead of relying on host-provided tooling.
- **Risks:**
  - `checksum[arch]` assumes only listed CPU families; unsupported macOS arch would fail lookup.
  - Configure-time network/download side effects can hurt reproducibility/offline builds.
- **Study notes:** This subproject functions as a toolchain pinning mechanism for bison in GStreamer’s macOS build flow.

