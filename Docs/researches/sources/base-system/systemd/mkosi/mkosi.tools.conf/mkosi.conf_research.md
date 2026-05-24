# Research: sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf

Source group: `group-008549-9b8d1ecace69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf`

### Purpose
Defines an mkosi configuration fragment for a “tools” environment used in systemd’s build/test image flow. It pulls shared package-env settings, a sync script, and adds developer/debug tooling packages.

### Important symbols / configuration
- `[Include]`
  - `Include=%D/mkosi/mkosi.pkgenv`
  - Reuses common package-environment settings from another mkosi config file.
- `[Content]`
  - `SyncScripts=%D/mkosi/mkosi.sync`
  - Registers a sync script, likely used to stage project sources or related content into the image.
  - `Packages= ...`
    - `gdb`
    - `llvm`
    - `meson` (explicit comment: needed even in `NO_BUILD` case)
    - `valgrind`

### Dependencies
- External file dependency:
  - `%D/mkosi/mkosi.pkgenv`
- Script dependency:
  - `%D/mkosi/mkosi.sync`
- Package-manager availability for listed packages inside the mkosi build context.

### Integration role
Acts as a focused overlay for tooling on top of base mkosi settings. It ensures debugging/instrumentation/build-system tools are present in images used for development, diagnostics, or CI-like workflows, including scenarios where normal build steps are skipped (`NO_BUILD`).

### Risks / caveats
- If included files/scripts move or break, this config may fail early.
- Package names are distro/repo dependent; mismatches can break image creation.
- Tooling packages can increase image size and build time.
- Keeping `meson` here is intentional; removing it may regress `NO_BUILD` workflows.

### Study notes
- `%D` is a path macro in mkosi configs; validate its resolved directory in this repo’s mkosi layout.
- Check `mkosi.pkgenv` and `mkosi.sync` next to understand inherited defaults and sync behavior.
- The inline comment is a strong signal that this file encodes a known edge case (`NO_BUILD`) and should be preserved during refactors.

