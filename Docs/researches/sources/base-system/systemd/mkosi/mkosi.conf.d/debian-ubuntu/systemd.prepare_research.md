# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/debian-ubuntu/systemd.prepare

Source group: `group-008473-21687b32ef39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf`

**Purpose**
- Debian/Ubuntu-specific mkosi overlay that applies only when `Distribution` matches `debian` or `ubuntu`.
- Defines two package sets:
  - `VolatilePackages`: systemd-related packages treated specially by the prepare script.
  - `Packages`: baseline tooling/runtime packages for the built image (storage, networking, crypto, test/debug, TPM/virt, SSH, etc.).

**Important symbols / configuration**
- `[Match] Distribution=|debian` and `Distribution=|ubuntu`: gates this config to those distros.
- `[Content] PrepareScripts=systemd.prepare`: hooks the companion script into mkosi content preparation.
- `VolatilePackages=` list: extensive systemd component list (`systemd`, `udev`, `systemd-resolved`, `systemd-timesyncd`, etc.).
- `Packages=` list: broad utility stack, including `apt`, `dbus-broker`, `iproute2`, `openssh-*`, `python3-pexpect`, `stress-ng`, `tpm2-tools`, `virtiofsd`.

**Dependencies**
- Relies on mkosi’s config parsing and prepare-script mechanism.
- Runtime dependency on Debian/Ubuntu package naming and apt resolver behavior.
- Coupled to `systemd.prepare` logic through `VolatilePackages`.

**Integration role**
- Acts as distro-specific package policy for systemd image builds.
- Separates “volatile/systemd family” handling from normal package installation to allow custom dependency-resolution behavior.

**Risks**
- Package name drift across Debian/Ubuntu releases can break builds.
- Large package surface increases chance of dependency conflicts or repo availability issues.
- Tight coupling to apt query semantics used by `systemd.prepare`.

**Study notes**
- This file is declarative and serves as input data for `systemd.prepare`; understanding behavior requires reading the script.
- `VolatilePackages` appears intentionally exhaustive to drive reverse-dependency installation logic rather than direct package install only.

---

## `sources/base-system/systemd/mkosi/mkosi.conf.d/debian-ubuntu/systemd.prepare`

**Purpose**
- Bash prepare hook that dynamically installs packages related to listed systemd packages via apt query patterns.
- Skips action during `build` phase (`if [[ "$1" == "build" ]]; then exit 0`), implying it runs in other mkosi phases.

**Important symbols / logic**
- `set -e`: fail fast on command errors.
- `PACKAGES` loaded from `"$MKOSI_CONFIG"` via `jq .VolatilePackages[]`.
- `SYSTEMD_REQUIRED_DEPS_ONLY`: env-controlled toggle; when false, includes recommends/suggests in addition to depends.
- `COMMON` pattern string:
  - excludes virtual packages,
  - excludes packages conflicting/breaking systemd source-package,
  - excludes systemd source-package members directly.
- Pattern generation per package:
  - always `?reverse-depends(?exact-name($PACKAGE))`,
  - optionally `?reverse-recommends(...)` and `?reverse-suggests(...)`.
- Final install call: `mkosi-install "${PATTERNS[@]}"`.

**Dependencies**
- External tools/commands: `bash`, `jq`, `mkosi-install`.
- Environment inputs: `MKOSI_CONFIG`, `SYSTEMD_REQUIRED_DEPS_ONLY`, script phase arg `$1`.
- Depends on apt pattern language behavior (`?reverse-depends`, `?source-package`, etc.).

**Integration role**
- Procedural counterpart to `mkosi.conf`: consumes `VolatilePackages` and computes install targets at build-prep time.
- Encodes distro-specific workaround logic documented in comments (notably around `systemd-sysusers` providers).

**Risks**
- Fragile to apt pattern semantics changes; script behavior is query-language dependent.
- Unset/non-numeric `SYSTEMD_REQUIRED_DEPS_ONLY` could cause arithmetic-test surprises (`((...))`) if not controlled by caller.
- If `jq`/`MKOSI_CONFIG` is unavailable or malformed, prepare stage hard-fails due to `set -e`.
- Reverse dependency expansion can pull a broad package set, potentially causing non-deterministic image composition across distro versions.

**Study notes**
- Key design intent: avoid directly trusting naive reverse-dependency results; filter aggressively to prevent conflicting providers and virtual-package installation failures.
- Most important operational knob is `SYSTEMD_REQUIRED_DEPS_ONLY` for controlling dependency breadth.

