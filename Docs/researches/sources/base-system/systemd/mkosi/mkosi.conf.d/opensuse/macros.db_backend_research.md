# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/opensuse/macros.db_backend

Source group: `group-008478-08b5c467f251`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.conf.d/opensuse/macros.db_backend`

### Purpose
Sets the RPM macro `%_db_backend` to `ndb`, forcing RPM DB backend choice during image/package operations.

### Important symbols / configuration
- `%_db_backend ndb`: global RPM macro override.

### Dependencies
- Consumed by RPM tooling behavior (indirectly via mkosi build environment).
- Mounted into image build via `SandboxTrees` in the OpenSUSE mkosi config.

### Integration role
Acts as a small policy file injected into `/etc/rpm/macros.db_backend` to make dependency/package operations deterministic for this distribution profile.

### Risks
- Backend mismatch risk if host/tools expect a different RPM DB backend.
- Behavior is backend-specific but file contains no compatibility checks.

### Study notes
- Verify why `ndb` is required in this pipeline (performance/compatibility/history).
- Check if OpenSUSE release defaults changed and whether this override is still necessary.

---

## `sources/base-system/systemd/mkosi/mkosi.conf.d/opensuse/mkosi.conf`

### Purpose
Defines mkosi build profile for OpenSUSE Tumbleweed images used by systemd, including repos, package set, volatile package policy, and a prepare script hook.

### Important symbols / configuration
- `[Match] Distribution=opensuse`: activates this profile for OpenSUSE builds.
- `[Distribution] Release=tumbleweed`, `Repositories=non-oss`: target distro and repo channel.
- `[Build] SandboxTrees=macros.db_backend:/etc/rpm/macros.db_backend`: injects RPM macro override.
- `[Content] PrepareScripts=systemd.prepare`: pre-install dependency expansion hook.
- `VolatilePackages=...`: systemd/udev package set treated specially.
- `Packages=...`: explicit baseline package list; comment indicates preference for full GNU tools over busybox variants.

### Dependencies
- Depends on `systemd.prepare` script logic.
- Depends on injected `macros.db_backend`.
- Requires OpenSUSE package ecosystem (`zypper`, package names/groups like `group(wheel)` and `patterns-base-minimal_base`).

### Integration role
This is the main OpenSUSE mkosi profile: it composes base OS content plus systemd-related packages and tooling needed for development/testing images.

### Risks
- Tumbleweed is rolling; package names, recommends, and dependency graph can drift.
- Large package surface increases breakage probability and image variance.
- `Repositories=non-oss` plus package mix could create repo resolution edge cases.
- Volatile package handling relies on prepare-script parsing, which may be fragile.

### Study notes
- Track package list freshness against current Tumbleweed naming.
- Confirm why each volatile package is excluded from direct install and instead dependency-expanded.
- Validate whether busybox avoidance list is still complete.

---

## `sources/base-system/systemd/mkosi/mkosi.conf.d/opensuse/systemd.prepare`

### Purpose
Prepares package installation by resolving dependencies of `VolatilePackages` from mkosi config and installing only derived deps (not the volatile packages themselves), with optional dependency scope control.

### Important symbols / configuration
- Early exit for `build` phase:
  - `if [[ "$1" == "build" ]]; then exit 0; fi`
- Reads mkosi config JSON:
  - `jq --raw-output .VolatilePackages[] <"$MKOSI_CONFIG"`
- Dependency mode control:
  - `SYSTEMD_REQUIRED_DEPS_ONLY` toggles between `--requires` only vs adding `--recommends --suggests`.
- Dependency extraction pipeline:
  - `zypper info ... | sed ...` parses non-machine-readable output.
- Filters:
  - Excludes original volatile package names and anything matching `qemu`.
- Final install:
  - `mkosi-install` via `xargs` on unique dependency list.

### Dependencies
- Runtime tools: `bash`, `jq`, `zypper`, `sed`, `grep`, `sort`, `xargs`, `mkosi-install`.
- Environment: `MKOSI_CONFIG`, optional `SYSTEMD_REQUIRED_DEPS_ONLY`.

### Integration role
Bridge between declarative `VolatilePackages` and actual image content: it installs dependency closure selectively, helping avoid directly pinning/installing volatile package set while still bringing needed libs/tools.

### Risks
- Parsing `zypper` human output is brittle to formatting/localization changes.
- Regex filter built from package names may mis-handle special regex characters in names.
- Broad `qemu` exclusion may omit needed packages unintentionally.
- Suggests/recommends inclusion can increase nondeterminism across distro updates.

### Study notes
- Prefer machine-readable dependency query if available in zypper/rpm stack.
- Audit filtering strategy (`grep` regex composition) for escaping correctness.
- Document intent of excluding volatile packages directly (likely to avoid hard coupling).

