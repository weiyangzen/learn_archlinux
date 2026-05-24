# Research: sources/multimedia/gstreamer/subprojects/win-nasm/download-binary.py

Source group: `group-025333-6fecbf3b3008`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/win-nasm/.gitignore`
- **Purpose**: Keeps downloaded/extracted NASM artifacts out of version control.
- **Key patterns**:
  - `nasm-*/`: ignores extracted NASM directories.
  - `nasm-*.zip`: ignores downloaded NASM zip archives.
- **Dependencies**: Relies on naming conventions used by `download-binary.py` and `meson.build` (`nasm-<version>-<arch>.zip`, extracted `nasm-<version>/`).
- **Integration role**: Supports reproducible, clean subproject checkouts while allowing local binary bootstrap during Meson configure.
- **Risks**:
  - Broad wildcard could hide unintended files if similarly named.
- **Study notes**:
  - Pattern design confirms this subproject is a binary-fetch helper, not source-built NASM.

### `sources/multimedia/gstreamer/subprojects/win-nasm/download-binary.py`
- **Purpose**: Downloads prebuilt NASM zip for Windows, verifies SHA256, and extracts it into the subproject source dir.
- **Important symbols/config**:
  - `BASENAME = 'nasm-{}-{}.zip'`
  - `UPSTREAM_URL` + `GSTREAMER_URL` mirror-first fallback order.
  - `ctx` disables TLS cert validation (`check_hostname=False`, `CERT_NONE`).
  - `version`, `arch`, `zip_sha256` come from CLI args (from Meson).
  - `MESON_SOURCE_ROOT` + `MESON_SUBDIR` determine destination path.
  - `get_sha256()` performs whole-file hash.
- **Dependencies**:
  - Python stdlib: `ssl`, `zipfile`, `hashlib`, `urllib`.
  - Meson-provided environment vars and args.
  - Network availability to GStreamer mirror / nasm.us.
- **Integration role**:
  - Acts as provisioning step run by `meson.build`; ensures deterministic binary via pinned checksum and unpacks expected `nasm-<version>` tree for `find_program`.
- **Risks**:
  - TLS verification is intentionally disabled; integrity relies solely on SHA256 pin.
  - If both URLs fail, script prints manual instructions but still proceeds to checksum read; absent file could trigger unhandled file error path.
  - Reads full files into memory for hashing/downloading (`f.read()`), acceptable here but non-streaming.
- **Study notes**:
  - Security model is “transport can be insecure, artifact hash is trust anchor.”
  - Mirror-first strategy likely improves reliability in restricted/corporate/CI networks.

### `sources/multimedia/gstreamer/subprojects/win-nasm/meson.build`
- **Purpose**: Meson wrapper project that fetches a Windows NASM binary and exposes it as `nasm` program override.
- **Important symbols/config**:
  - `project('win-nasm', version : '2.15.04')` pins NASM version.
  - Guard: `host_machine.system() != 'windows'` hard-fails on non-Windows hosts.
  - `arch = host_machine.cpu_family()`; maps to one of two hardcoded SHA256 hashes.
  - `run_command(py3, download-binary.py, version, arch, zip_hash, check: true)` executes fetch/verify/extract during configure.
  - `meson.override_find_program('nasm', find_program(join_paths('nasm-<version>', 'nasm')))` injects local NASM into dependency resolution.
- **Dependencies**:
  - Meson `python3` module and Python runtime.
  - `download-binary.py` behavior and artifact layout.
  - Host CPU family semantics (`x86_64` vs fallback branch).
- **Integration role**:
  - Provides hermetic-ish NASM tool acquisition for Windows builds, avoiding external preinstall requirement and ensuring version/hash consistency.
- **Risks**:
  - Non-`x86_64` architectures collapse to the 32-bit hash path; unsupported variants may fail unexpectedly.
  - Configure-time network dependency can break offline or firewalled builds.
  - Tool path assumes extracted executable name/location remains stable across NASM releases.
- **Study notes**:
  - This subproject is a build-tool bootstrapper, not a runtime dependency.
  - Hash pinning in Meson and hash check in Python together form the core reproducibility mechanism.

