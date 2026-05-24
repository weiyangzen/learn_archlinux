# Research: sources/virtualization-containers/qemu/scripts/coverity-scan/coverity-scan.docker

Source group: `group-036628-0cf8e49dce4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/scripts/coverity-scan/COMPONENTS.md`
- **Purpose**: Defines Coverity Scan component mapping rules (regex-based) so findings are categorized by subsystem/architecture.
- **Important symbols/config**:
  - Component names like `arm`, `riscv`, `block`, `migration`, `tcg`, `system`, `tests`, etc.
  - Regex rules prefixed by `~` matching QEMU source paths.
  - Special case: `hexagon-gen` is explicitly marked “should be ignored in analysis”.
  - Catch-all style groups exist (`headers`, `tests`, `util`) alongside arch/device-specific groups.
- **Dependencies**: Depends on Coverity server/component configuration consuming these path patterns; tightly coupled to QEMU tree layout.
- **Integration role**: Governs how uploaded scan results are split by ownership/domain; directly affects triage workflow and reporting clarity.
- **Risks**:
  - Path/layout drift in QEMU can silently misclassify files.
  - Overlapping regexes may produce ambiguous ownership.
  - Broad buckets (`tests`, `headers`) can hide subsystem-specific issues.
- **Study notes**:
  - Treat this as policy, not code.
  - Validate regexes whenever directories are renamed/added.
  - Keep `hexagon` vs `hexagon-gen` separation intact to avoid generated-code noise.

### `sources/virtualization-containers/qemu/scripts/coverity-scan/coverity-scan.docker`
- **Purpose**: Reproducible container image for Coverity scanning with a fixed dependency set and bundled Coverity tools.
- **Important symbols/config**:
  - Base image: `fedora:37`.
  - Installs large build/runtime dependency matrix via `dnf`.
  - `nosync` wrapper reduces sync overhead during package operations.
  - `CCACHE_WRAPPERSDIR` with symlinked compiler wrappers (`gcc`, `clang`, etc.).
  - Env defaults: `LANG`, `MAKE`, `NINJA`, `PYTHON`, `QEMU_CONFIGURE_OPTS=--meson=internal`.
  - Expects `coverity_tool.tgz` and `run-coverity-scan` copied into image.
- **Dependencies**:
  - Fedora package repos/network access.
  - `coverity_tool.tgz` artifact availability.
  - `run-coverity-scan` script behavior.
- **Integration role**: Used by `run-coverity-scan --docker` path to standardize build environment and avoid host-dependent scan coverage variance.
- **Risks**:
  - Package list/version changes can alter build feature coverage.
  - Large dependency surface increases maintenance burden and image size.
  - Tool tarball handling is opaque binary dependency.
- **Study notes**:
  - This intentionally does not inherit from generic QEMU Fedora dockerfile to avoid accidental config drift.
  - `/packages.txt` snapshot helps environment auditing/reproducibility checks.

### `sources/virtualization-containers/qemu/scripts/coverity-scan/model.c`
- **Purpose**: Coverity user model improving static-analysis precision for GLib/QEMU patterns and taint assumptions not visible to analyzer.
- **Important symbols/config**:
  - Local type stubs (`uint8_t`, `bool`, `va_list`, etc.) because model files cannot include headers.
  - Taint/sanitization model: `get_keysym()` sanitizes `name` when lookup succeeds.
  - Trust model: `replay_get_byte()` treats replay data as trusted.
  - GLib alloc/free models:
    - `g_malloc*_n`, `g_malloc*`, `g_realloc*`, `g_try_*`, `g_free`.
    - Coverity intrinsics: `__coverity_alloc__`, `__coverity_free__`, `__coverity_panic__`, AFM annotations, initialized/uninitialized buffer marking.
  - Other modeled functions: `g_poll()`, `g_io_channel_unix_new()`, `g_assertion_message_expr()`.
- **Dependencies**:
  - Coverity intrinsic API and AFM semantics.
  - Alignment with actual GLib/QEMU behavior assumptions.
- **Integration role**: Uploaded into Coverity project settings; influences defect classification (especially leaks/null/taint) across all scans.
- **Risks**:
  - Model inaccuracies can suppress real defects or create false confidence.
  - Intentional simplifications (e.g., ignoring some zero-size allocation semantics) trade precision for noise reduction.
  - Drift from upstream GLib behavior may degrade result quality over time.
- **Study notes**:
  - This is analysis metadata, not runtime code.
  - Review model edits with high scrutiny; small changes can globally alter findings.

### `sources/virtualization-containers/qemu/scripts/coverity-scan/run-coverity-scan`
- **Purpose**: End-to-end orchestration script: permission check, tool update/download, optional Dockerized run, in-tree build capture, tarball creation, optional upload to Coverity Scan.
- **Important symbols/config**:
  - Modes/options: `--check-upload-only`, `--dry-run`, `--docker`, `--docker-engine`, `--update-tools-only`, `--no-update-tools`, `--tokenfile`, `--srcdir`, `--results-tarball`, `--src-tarball`, `--version`, `--description`.
  - Key env vars: `COVERITY_TOKEN`, `COVERITY_EMAIL`, `COVERITY_BUILD_CMD`, `COVERITY_TOOL_BASE`.
  - Workflow functions: `upload_permitted`, `check_upload_permissions`, `update_coverity_tools`, `build_docker_image`.
  - Fixed configure enable-set before `cov-build` to preserve analysis scope consistency.
  - Upload endpoint usage via `curl` and token/email metadata.
- **Dependencies**:
  - External tools: `wget`, `curl`, `git`, `md5sum`, `tar`, `xz`, `nproc`, build toolchain.
  - Coverity Scan APIs and downloadable closed-source analyzer bundle.
  - QEMU helper scripts: `tests/docker/docker.py`, `scripts/archive-source.sh`.
- **Integration role**: Primary operational entrypoint for maintainers to produce reproducible Coverity submissions and component-usable path layouts.
- **Risks**:
  - Security/trust: downloads and executes closed-source tools.
  - Token handling: mitigated in Docker mode via temp dir + restrictive umask, but still sensitive.
  - In-tree build cleanup (`rm -rf +build`) assumes controlled source tree context.
  - JSON parsing is string-based and brittle in `upload_permitted()`.
- **Study notes**:
  - In-tree build requirement is critical for component regex matching.
  - `--update-tools-only` and Docker/src-tarball compatibility constraints are explicitly enforced.
  - Exit code behavior distinguishes quota reached (non-error stop) from auth/API failure.

