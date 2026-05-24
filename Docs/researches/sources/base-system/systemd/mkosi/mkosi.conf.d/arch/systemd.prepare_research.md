# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/arch/systemd.prepare

Source group: `group-008467-1249eb117478`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.conf.d/arch/mkosi.conf`

**Purpose**
- Arch-specific `mkosi` configuration fragment.
- Activates only when `Distribution=arch`, and defines package content for image builds.

**Important symbols / configuration**
- `[Match] Distribution=arch`: gates this fragment to Arch builds.
- `[Content] PrepareScripts=systemd.prepare`: runs the companion prep script during mkosi lifecycle.
- `VolatilePackages=`: explicitly lists `systemd` package set to be handled specially.
- `Packages=`: baseline package set for the image (boot/system tooling, networking, crypto, storage, debugging/perf, virtualization helpers, test tooling).

**Dependencies**
- Depends on Arch package ecosystem (`pacman`) and package names staying valid.
- Depends on `systemd.prepare` existing and being executable.

**Integration role**
- Feeds package intent to mkosi: stable base packages plus a deferred/volatile systemd package group.
- Works with `systemd.prepare` to compute/install dependencies before volatile packages are installed later.

**Risks**
- Hardcoded package list can drift as Arch renames/splits packages.
- Large package surface increases build fragility and maintenance overhead.
- Comment indicates intentional inclusion for feature support (`virt-firmware` for `kernel-bootcfg --add-uri=`).

**Study notes**
- `VolatilePackages` vs `Packages` separation is central: systemd stack is intentionally isolated.
- Useful follow-up: inspect other distro fragments for parity and rationale differences.


## FILE: `sources/base-system/systemd/mkosi/mkosi.conf.d/arch/systemd.prepare`

**Purpose**
- Pre-install dependency resolver/installer for packages listed in `VolatilePackages` from mkosi config.
- Avoids directly installing volatile packages here; installs only their deps (and optional deps unless restricted).

**Important symbols / configuration**
- `if [[ "$1" == "build" ]]; then exit 0; fi`: skips work for `build` phase.
- `PACKAGES` loaded via `jq` from `$MKOSI_CONFIG` (`.VolatilePackages[]`).
- `SYSTEMD_REQUIRED_DEPS_ONLY` env var toggles whether optional deps are included.
- Parses `pacman --sync --info` output:
  - `Depends On` always included.
  - `Optional Deps` included unless `SYSTEMD_REQUIRED_DEPS_ONLY` is nonzero.
- Final pipeline normalizes, removes original volatile package names and `None`, dedupes, then calls `mkosi-install`.

**Dependencies**
- Runtime tools: `bash`, `jq`, `pacman`, `sed`, `tr`, `grep`, `sort`, `xargs`, `mkosi-install`.
- Requires valid `MKOSI_CONFIG` path and expected JSON shape.

**Integration role**
- Bridges declarative mkosi config and concrete dependency installation.
- Ensures required supporting packages are in place before deferred installation of systemd volatile set.

**Risks**
- Relies on parsing human-readable `pacman --info` output; format/localization changes could break extraction.
- Regex built from package names in `grep --regexp "$(IFS=\| ; echo "${PACKAGES[*]}")"` could misbehave if names contain regex metacharacters.
- Optional-deps parsing may miss edge formatting cases (multi-line descriptions, unusual separators).
- Silent behavior differences if `SYSTEMD_REQUIRED_DEPS_ONLY` is unset vs set to non-numeric value (arithmetic context).

**Study notes**
- Key design choice: dependency preinstallation without installing volatile roots.
- Good candidate for hardening via machine-readable package metadata if available, to reduce fragile text parsing.

