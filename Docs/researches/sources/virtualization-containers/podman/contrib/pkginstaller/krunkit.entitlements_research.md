# Research: sources/virtualization-containers/podman/contrib/pkginstaller/krunkit.entitlements

Source group: `group-034602-e42cd4335cae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/contrib/pkginstaller/.gitignore`
- **Purpose**: Excludes generated packaging artifacts and local IDE/build scratch from VCS.
- **Important entries**: `out`, `Distribution`, `welcome.html`, `tmp-bin`, `root`, `.vscode`.
- **Dependencies**: Mirrors outputs created by `Makefile`/`package.sh` rules.
- **Integration role**: Keeps repo clean while allowing reproducible regeneration of installer assets.
- **Risks**: Ignoring `root`/`Distribution` can hide accidental manual edits to generated-but-important intermediates during debugging.
- **Study notes**: Treat all ignored paths here as ephemeral build state for macOS pkg assembly.

### `sources/virtualization-containers/podman/contrib/pkginstaller/Distribution.in`
- **Purpose**: Template for macOS `productbuild` distribution XML.
- **Important symbols/config**:
  - `__VERSION__` placeholder replaced at build time.
  - `hostArchitectures="x86_64,arm64"` allows both arch installers at metadata level.
  - Single choice tree (`podman`) with `pkg-ref id="podman.pkg"`.
  - UI/resource hooks: `banner.svg`, `welcome.html`, `conclusion.html`, `LICENSE.txt`.
- **Dependencies**: Consumed by `productbuild`; generated into `Distribution` via Make pattern rule.
- **Integration role**: Defines installer UX, package selection model, and install domains.
- **Risks**: Arch metadata may diverge from actual packaged binaries if build only emits one arch payload.
- **Study notes**: Validate that referenced resources exist in `Resources/` and generated top-level files before `productbuild`.

### `sources/virtualization-containers/podman/contrib/pkginstaller/Makefile`
- **Purpose**: Orchestrates macOS installer build pipeline: fetch helper binaries, stage root, generate metadata/templates, invoke packaging script, optional notarization.
- **Important symbols/config**:
  - Arch mapping: `ARCH=aarch64 -> GOARCH=arm64`.
  - External versions/URLs: `GVPROXY_VERSION` (from Go module), `VFKIT_VERSION`, `KRUNKIT_VERSION`.
  - Staging dirs: `TMP_BIN`, `PACKAGE_ROOT`, `PACKAGE_DIR`.
  - Targets: `package_root`, `packagedir`, `pkginstaller`, `_notarize`, `notarize`, cleanup targets.
  - Template expansion rule `%: %.in podman_version`.
- **Dependencies**:
  - Toolchain: `go`, `curl`, `tar`, `pkgbuild`, `xcrun`.
  - Upstream files/binaries from GitHub releases.
  - Podman repo version generator `../../test/version/version`.
- **Integration role**: Entry point used by README commands; sets filesystem layout expected by `package.sh`.
- **Risks**:
  - Network fetches are mutable supply-chain points unless checksums/signatures are verified.
  - `clean` removes `../../test/version/version`; potentially surprising cross-dir deletion.
  - `Distribution`/`welcome.html` regeneration depends on version script availability.
- **Study notes**: Confirm whether x86_64 path is truly supported end-to-end (script currently only handles `arm64` build branch for podman binary copy).

### `sources/virtualization-containers/podman/contrib/pkginstaller/README.md`
- **Purpose**: Operator guide for building unsigned/signed/notarized macOS installer packages.
- **Important symbols/config**:
  - Build env vars: `ARCH`, `NO_CODESIGN`, `CODESIGN_IDENTITY`, `PRODUCTSIGN_IDENTITY`, notarization credentials/team.
  - Output naming statement: `out/podman-macos-installer-*.pkg`.
  - Installed payload claim: `podman`, `vfkit`, `gvproxy`, `podman-mac-helper` under `/opt/podman`.
- **Dependencies**: Assumes Apple signing/notarization tooling and identities are configured.
- **Integration role**: Human-facing contract for invoking `Makefile` targets.
- **Risks**:
  - Output filename in README (`podman-macos-installer`) appears inconsistent with script (`podman-installer-macos-*`).
  - Uninstall guidance (`rm -rf /opt/podman`) is blunt and bypasses package receipts.
- **Study notes**: Reconcile docs with actual artifact names and consider documenting receipt-based uninstall/check commands.

### `sources/virtualization-containers/podman/contrib/pkginstaller/krunkit.entitlements`
- **Purpose**: macOS entitlements plist used when signing `krunkit` binary.
- **Important symbols/config**:
  - `com.apple.security.hypervisor` enabled.
  - `com.apple.security.cs.disable-library-validationr` present (note trailing `r` in key name).
- **Dependencies**: Consumed by `sign()` in `package.sh` when filename matches `krunkit`.
- **Integration role**: Governs runtime capabilities for virtualization-related helper.
- **Risks**:
  - Entitlement key appears misspelled (`...validationr`), likely ignored by codesign/runtime and could break expected behavior.
- **Study notes**: Verify intended entitlement key spelling and runtime requirements against Apple entitlement docs.

### `sources/virtualization-containers/podman/contrib/pkginstaller/package.sh`
- **Purpose**: Builds podman client/helper binaries, signs binaries/libs, creates component pkg and final product pkg (optionally signed).
- **Important symbols/config**:
  - Strict shell mode: `set -euxo pipefail`.
  - Build/sign controls: `CODESIGN_IDENTITY`, `PRODUCTSIGN_IDENTITY`, `NO_CODESIGN`.
  - Install paths: `/opt/podman/bin`, `/opt/podman/config`.
  - Reads `VERSION`/`ARCH` staged by Make; maps `aarch64 -> arm64`.
  - `sign()` auto-attaches `*.entitlements` by basename if file exists.
- **Dependencies**:
  - Podman top-level make targets (`podman-remote-darwin-docs`, `podman-remote`, `podman-mac-helper`).
  - Apple tools: `codesign`, `pkgbuild`, `productbuild`, `productsign`.
  - Pre-staged root content including `gvproxy`, `vfkit`, krunkit libs.
- **Integration role**: Core packager invoked from `Makefile` target `pkginstaller`.
- **Risks**:
  - `build_podman()` handles only `arm64` branch; other `goArch` values log “Unknown arch” but continue, potentially producing incomplete payload.
  - Signing step is unconditional for multiple files; missing artifacts will hard-fail due to `-e`.
  - Entitlements coupling by filename convention can silently skip if naming drifts.
- **Study notes**: Add explicit failure for unsupported arch and preflight checks for expected binaries/libs before signing.

### `sources/virtualization-containers/podman/contrib/pkginstaller/vfkit.entitlements`
- **Purpose**: Entitlements for signing `vfkit` binary.
- **Important symbols/config**:
  - Network server/client entitlements.
  - `com.apple.security.virtualization` entitlement.
- **Dependencies**: Picked up by `package.sh sign()` for `vfkit`.
- **Integration role**: Enables virtualization/network capabilities needed by vfkit at runtime.
- **Risks**: Over-entitlement risk if capabilities exceed minimal runtime needs.
- **Study notes**: Validate minimal entitlement set for hardened runtime compliance and notarization stability.

### `sources/virtualization-containers/podman/contrib/pkginstaller/welcome.html.in`
- **Purpose**: Template for installer welcome page HTML.
- **Important symbols/config**:
  - `__VERSION__` placeholder replaced by Make template rule.
  - Inline styling with Helvetica and fixed small font sizes.
- **Dependencies**: Generated into `welcome.html`; referenced by `Distribution`.
- **Integration role**: Installer UX text shown before install.
- **Risks**:
  - Typographic quote mismatch in `“Continue"` string.
  - Hardcoded styling may render inconsistently across macOS installer contexts.
- **Study notes**: Keep content short and static; ensure template replacement and HTML validity after version injection.

