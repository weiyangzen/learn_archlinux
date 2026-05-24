# Research: sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.conf

Source group: `group-008527-43c9e8091c46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.conf`

**Purpose**
- Defines a `mkosi` build profile for a `systemd` initrd image variant.
- Keeps the build minimal while injecting shared test/debug capabilities and a small utility package set.

**Important symbols / configuration**
- `[Include]`
  - `Include=%D/mkosi/mkosi.sanitizers`
  - `Include=%D/mkosi/mkosi.coverage`
  - Pulls in sanitizer and coverage-related defaults from sibling config fragments.
- `[Build]`
  - `Environment=SYSTEMD_REQUIRED_DEPS_ONLY=1`
  - Signals build logic to restrict content to required `systemd` dependencies only.
- `[Content]`
  - `ExtraTrees=%D/mkosi/mkosi.extra.common`
  - Adds shared filesystem content into the image tree.
  - `Packages=` list:
    - `findutils`, `grep`, `sed`, `tar`: basic shell/tooling support.
    - `swtpm`: software TPM support, likely for TPM-aware boot/test flows.

**Dependencies**
- Relies on external mkosi fragments/paths resolved via `%D`:
  - `mkosi.sanitizers`
  - `mkosi.coverage`
  - `mkosi.extra.common`
- Depends on distro package availability for listed packages (especially `swtpm`).

**Integration role**
- Acts as a layered config in systemd’s mkosi-based image pipeline.
- Likely used for initrd/test artifacts where minimal dependency closure is desired, but with optional instrumentation (sanitizers/coverage) and common extra files.

**Risks**
- Included fragments may significantly alter behavior; this file alone does not reveal final build flags.
- `SYSTEMD_REQUIRED_DEPS_ONLY=1` can omit tools/features expected by downstream tests unless explicitly added.
- `swtpm` adds TPM emulation dependency surface and may fail on builders lacking required runtime support.

**Study notes**
- To fully understand effective config, inspect merged output from included fragments and any higher-priority mkosi config layers.
- Verify where `SYSTEMD_REQUIRED_DEPS_ONLY` is consumed in build scripts to confirm exact pruning behavior.
- Check how `swtpm` is exercised in initrd/systemd tests to justify inclusion in this profile.

