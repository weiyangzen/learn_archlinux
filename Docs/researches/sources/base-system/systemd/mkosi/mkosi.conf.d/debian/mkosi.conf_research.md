# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/debian/mkosi.conf

Source group: `group-008472-1b1d4a5fb01f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.conf.d/debian/mkosi.conf`

### Purpose
Debian-specific `mkosi` configuration fragment that applies only when building for Debian and sets a minimal package set for the image.

### Important symbols / configuration
- `[Match]`
  - `Distribution=debian`: activates this fragment only for Debian builds.
- `[Distribution]`
  - `Release=testing`: pins the Debian suite to `testing` (rolling, not stable).
- `[Content]`
  - `Packages=` list:
    - `coreutils`
    - `linux-perf`

### Dependencies
- `mkosi` config parser and layering behavior (`mkosi.conf.d` fragment merge model).
- Debian package repositories for the selected `testing` release.
- Package availability/naming in Debian:
  - `coreutils`
  - `linux-perf`

### Integration role
- Acts as a distro override inside the repository’s mkosi configuration tree.
- Supplies Debian-targeted defaults for release channel and baseline tooling package set.
- Likely combined with broader base/systemd mkosi config from parent/global files.

### Risks
- `Release=testing` can introduce non-determinism/regressions over time as packages move.
- `linux-perf` may have kernel-version coupling concerns in some environments.
- Minimal package list may be insufficient if other build/runtime steps implicitly expect additional tools.

### Study notes
- Verify how this fragment composes with top-level `mkosi.conf` and other `mkosi.conf.d/*` files.
- Check whether reproducibility requirements should use a fixed snapshot or stable release instead of `testing`.
- Confirm whether `linux-perf` is required at image build time vs runtime profiling use.

