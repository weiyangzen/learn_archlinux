# Research: sources/base-system/systemd/mkosi/mkosi.images/minimal-1/mkosi.postinst

Source group: `group-008518-581c1e77341a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.images/minimal-1/mkosi.conf`

**Purpose**
- Defines a mkosi image variant `minimal-1` that builds on `minimal-base` and emits a portable artifact.

**Important symbols/configuration**
- `[Config] Dependencies=minimal-base`: build depends on another image/profile named `minimal-base`.
- `[Output] Format=portable`: output is a systemd portable service image format.
- `[Output] SplitArtifacts=yes`: artifact outputs are split (likely multiple build outputs instead of one monolith).
- `[Build] Environment=SYSTEMD_REPART_OVERRIDE_FSTYPE=squashfs`: forces repart filesystem type override to `squashfs` during build.
- `[Content] BaseTrees=%O/minimal-base`: content tree is seeded from the minimal-base output tree.
- `[Content] Bootable=no`: explicitly non-bootable image, consistent with portable/service payload use.

**Dependencies**
- Hard dependency on the `minimal-base` build product and its output location `%O/minimal-base`.
- Implicit dependency on mkosi/systemd-repart behavior honoring `SYSTEMD_REPART_OVERRIDE_FSTYPE`.

**Integration role**
- Acts as a derived, non-bootable portable image layer for downstream systemd portable service workflows/tests.
- Provides a controlled filesystem format (`squashfs`) and split outputs for consumption by later steps.

**Risks**
- Tight coupling to `minimal-base` path/layout; upstream changes can break content import.
- `squashfs` override may hide issues that appear with other fs types.
- Split artifacts can complicate consumers that assume single output.

**Study notes**
- Verify how `SplitArtifacts=yes` is consumed in this repo’s mkosi pipeline.
- Trace where `%O/minimal-base` is produced and validated.
- Confirm expected runtime/attach semantics for `Format=portable` in related test harness.

---

### `sources/base-system/systemd/mkosi/mkosi.images/minimal-1/mkosi.postinst`

**Purpose**
- Post-install customization script for the `minimal-1` image root (`$BUILDROOT`): adds marker metadata, prepares app state dir, and duplicates service unit names.

**Important symbols/configuration**
- `set -eux`: fail-fast with command echo and unset-var errors.
- `mkdir -p "$BUILDROOT/var/lib/app1"`: ensures application data directory exists.
- Appends to `usr/lib/os-release`:
  - `MARKER=2`
  - `PORTABLE_PREFIXES=app0 minimal minimal-app0`
  - `PORTABLE_SCOPE=any`
- Conditional sync: if `/etc/os-release` is not a symlink, copy updated `usr/lib/os-release` into it.
- Copies service units:
  - `minimal-app0.service` -> `minimal-app0-bar.service` (system and user unit dirs).

**Dependencies**
- Requires source unit files to already exist in both:
  - `usr/lib/systemd/system/minimal-app0.service`
  - `usr/lib/systemd/user/minimal-app0.service`
- Depends on `$BUILDROOT` being set by mkosi postinst environment.

**Integration role**
- Injects portable-image identity/selection metadata via `os-release` keys.
- Expands service aliases/variants by duplicating unit files under alternate names.
- Keeps `/etc/os-release` aligned when it is a regular file (not symlinked).

**Risks**
- Repeated runs append duplicate metadata lines to `usr/lib/os-release` (non-idempotent append).
- `cp` operations fail if source unit files are missing, due to `set -e`.
- Copying `/usr/lib/os-release` to `/etc/os-release` may overwrite local divergence when `/etc/os-release` is a file.

**Study notes**
- Check whether postinst is guaranteed single-run per build artifact.
- Inspect consumers of `PORTABLE_PREFIXES`/`PORTABLE_SCOPE` in this codebase.
- Verify whether unit duplication is intended as explicit alias testing vs. real service variants.

