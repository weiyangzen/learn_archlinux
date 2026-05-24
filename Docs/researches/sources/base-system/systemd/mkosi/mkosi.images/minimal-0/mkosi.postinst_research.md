# Research: sources/base-system/systemd/mkosi/mkosi.images/minimal-0/mkosi.postinst

Source group: `group-008514-1161225670f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.images/minimal-0/mkosi.conf`

**Purpose**
Defines a mkosi image profile (`minimal-0`) that builds a **non-bootable portable artifact** from an existing base tree.

**Important symbols / configuration**
- `[Config] Dependencies=minimal-base`  
  Requires the `minimal-base` image/profile to be built first.
- `[Output] Format=portable`  
  Produces a systemd portable service image format.
- `[Output] SplitArtifacts=yes`  
  Emits split output artifacts (layout/details depend on mkosi behavior).
- `[Build] Environment=SYSTEMD_REPART_OVERRIDE_FSTYPE=squashfs`  
  Forces repart filesystem type override to `squashfs` during build.
- `[Content] BaseTrees=%O/minimal-base`  
  Uses output from `minimal-base` as input filesystem tree.
- `[Content] Bootable=no`  
  Explicitly not a bootable OS image.

**Dependencies**
- Direct: `minimal-base` build output.
- Tooling/runtime: mkosi + systemd-repart behavior (implied by env var).

**Integration role**
- Acts as a derived image layer in the mkosi image graph, tailored for portable service deployment rather than full system boot.

**Risks**
- Tight coupling to `minimal-base` output path/layout.
- `squashfs` requirement may fail if host build tooling/kernel support is missing.
- `SplitArtifacts=yes` can complicate downstream consumers if they expect monolithic artifacts.

**Study notes**
- Verify how this profile is referenced in higher-level mkosi build orchestration.
- Confirm expected artifact names/locations when split artifacts are enabled.


## `sources/base-system/systemd/mkosi/mkosi.images/minimal-0/mkosi.postinst`

**Purpose**
Post-install customization script for the `minimal-0` image root, preparing metadata and duplicate service unit names for portable service tests/use.

**Important symbols / behavior**
- `set -eux`  
  Strict mode: fail fast, echo commands, error on unset vars.
- `mkdir -p "$BUILDROOT/var/lib/app1"`  
  Seeds state directory inside image root.
- Appends to `"$BUILDROOT/usr/lib/os-release"`:
  - `MARKER=1`
  - `PORTABLE_PREFIXES=app0 minimal minimal-app0`
  - `PORTABLE_SCOPE=any`
- If `/etc/os-release` is not a symlink, copies the updated `usr/lib/os-release` into it.
- Copies service units to `*-foo.service` variants in both system and user unit dirs:
  - `minimal-app0.service` → `minimal-app0-foo.service`

**Dependencies**
- Requires `BUILDROOT` env var from mkosi execution environment.
- Assumes presence of:
  - `/usr/lib/os-release`
  - `minimal-app0.service` in both system and user unit directories.
- Uses standard POSIX shell tools (`mkdir`, `cat`, `cp`, test operators).

**Integration role**
- Injects portable-service identification metadata (`PORTABLE_*`) into image OS metadata.
- Creates additional service aliases (by file duplication) likely for activation/attach scenario coverage in systemd portable workflows.

**Risks**
- Script hard-fails if source service unit files are missing (`cp` under `-e`).
- Repeated runs append duplicate keys to `usr/lib/os-release` (non-idempotent append).
- Copying `/etc/os-release` only when not symlinked may lead to divergence between `/etc` and `/usr/lib` depending on base layout.

**Study notes**
- Check whether duplicate `os-release` keys are tolerated/expected in the consuming tests.
- Verify where `minimal-app0.service` is generated to ensure ordering guarantees before postinst runs.

