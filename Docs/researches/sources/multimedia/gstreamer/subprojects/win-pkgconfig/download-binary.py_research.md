# Research: sources/multimedia/gstreamer/subprojects/win-pkgconfig/download-binary.py

Source group: `group-025334-583f13e5f87e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/win-pkgconfig/download-binary.py`

**Purpose**
- Downloads a specific `pkg-config` Windows ZIP from GStreamer mirror, verifies SHA-256, and extracts it into the subproject source dir during Meson configuration.

**Important symbols / configuration**
- `MIRROR_URL`: template URL `https://gstreamer.freedesktop.org/src/mirror/pkg-config/pkg-config-{}.zip`.
- CLI args:
  - `sys.argv[1]` = version (from Meson project version).
  - `sys.argv[2]` = expected ZIP SHA-256.
- Uses Meson-provided env vars:
  - `MESON_SOURCE_ROOT`
  - `MESON_SUBDIR`
- TLS behavior:
  - Disables hostname and certificate validation (`ssl.CERT_NONE`) with comment that Windows cert checking fails.
- `get_sha256(zipf)`: full-file SHA256 helper.
- Re-download logic:
  - If file exists and checksum matches, exits early.
  - If mismatch, re-downloads.
- Extracts with `ZipFile.extractall(path=source_dir)`.

**Dependencies**
- Python stdlib only: `os`, `sys`, `ssl`, `zipfile`, `hashlib`, `urllib.request`, `urllib.error`.
- Network dependency on `gstreamer.freedesktop.org` mirror.

**Integration role**
- Invoked by `meson.build` via `run_command(...)` during configure step.
- Produces local extracted `pkg-config.exe` payload so Meson can override `pkg-config` program resolution afterward.

**Risks**
- TLS verification is disabled; integrity relies entirely on pinned SHA-256.
- On `URLError`, script prints guidance but does not immediately `sys.exit`; later checksum/open behavior may fail less explicitly.
- `extractall` has no explicit path sanitization checks (depends on trusted archive + hash pin).
- Reads entire file into memory for hashing and download write path uses `f.read()` at once.

**Study notes**
- Security model is “hash-pinned artifact over potentially untrusted transport.”
- This is a bootstrap convenience layer for Windows hosts, not a general package manager flow.
- Good place to inspect if Windows setup fails at configure time (`MESON_*` env + mirror availability + hash drift).

---

## `sources/multimedia/gstreamer/subprojects/win-pkgconfig/meson.build`

**Purpose**
- Meson subproject that fetches and wires a Windows `pkg-config.exe` binary into build tool discovery.

**Important symbols / configuration**
- `project('win-pkgconfig', version : '0.29.2')`:
  - Version is reused as download artifact version.
- `py3 = import('python3').find_python()`:
  - Requires Python 3 interpreter at configure time.
- Host gate:
  - `if host_machine.system() != 'windows' error(...)`.
- Pinned hash:
  - `zip_hash = '28fe807d...1b944bc7'`.
- Execution:
  - `run_command(py3, files('download-binary.py'), meson.project_version(), zip_hash, check: true)`.
- Tool override:
  - `meson.override_find_program('pkg-config', find_program('pkg-config.exe'))`.

**Dependencies**
- Meson Python module and runtime Python.
- Local helper script `download-binary.py`.
- Downloaded/extracted `pkg-config.exe`.

**Integration role**
- Early configure-time bootstrap for Windows environments lacking system `pkg-config`.
- Ensures subsequent Meson dependency checks asking for `pkg-config` resolve to the downloaded binary.

**Risks**
- Hard-pinned version/hash must be maintained together; mirror artifact change breaks configure.
- `check: true` already enforces command success, so extra `ret.returncode()` branch is somewhat redundant.
- Windows-only guard makes this subproject intentionally non-portable.

**Study notes**
- Subproject acts as tooling shim, not library code.
- Version pin + `override_find_program` are the key control points for reproducibility and toolchain behavior.


