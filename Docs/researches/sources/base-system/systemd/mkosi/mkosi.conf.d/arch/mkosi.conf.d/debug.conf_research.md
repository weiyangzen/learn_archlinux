# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/arch/mkosi.conf.d/debug.conf

Source group: `group-008468-45d380580a2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.conf.d/arch/mkosi.conf.d/debug.conf`

**Purpose**
Enables a debug-oriented package set for Arch mkosi builds, but only when explicitly requested via environment.

**Important symbols / configuration**
- `[Match] Environment=WITH_DEBUG=1`
- `[Content] VolatilePackages=systemd-debug`

This means the fragment is conditionally activated and adds `systemd-debug` as a volatile package.

**Dependencies**
- `mkosi` config-fragment matching/merging behavior.
- Build environment must pass `WITH_DEBUG=1`.
- Arch package availability for `systemd-debug`.

**Integration role**
Acts as an opt-in config overlay in `mkosi.conf.d/arch/...`, so normal builds stay lean while debug builds gain extra systemd debug artifacts.

**Risks / caveats**
- If `WITH_DEBUG` is unset or differs from `1`, this file is ignored.
- If `systemd-debug` is missing/renamed in repos, debug builds may fail.
- Volatile package usage can reduce reproducibility across time/repo states.

**Study notes**
- Confirm mkosi fragment precedence and whether other fragments override `VolatilePackages`.
- Verify what `systemd-debug` installs in this distro snapshot and whether downstream tooling expects it.

