# Research: sources/virtualization-containers/moby/daemon/libnetwork/resolvconf/resolvconf.go

Source group: `group-032598-c5543f7cc9c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/resolvconf/resolvconf.go`

### Purpose
This file is a thin public wrapper that exposes `Path()` for resolving the host `resolv.conf` location, while the real implementation lives in an internal package.

### Important symbols / configuration
- `func Path() string`
  - Delegates directly to `internal/resolvconf.Path()`.
  - Exists as a compatibility bridge.
- Inline `FIXME` documents intended future refactor:
  - Remove this wrapper.
  - Either move internal resolver logic into `daemon/internal`, or move `Path` into `daemon/config`.

### Dependencies
- Imports: `github.com/moby/moby/v2/daemon/libnetwork/internal/resolvconf`.
- No local config/state; behavior fully depends on internal package implementation.

### Integration role
- Provides access to resolver path logic from code that cannot import `internal/...` directly.
- Comment says current caller is `daemon.setupResolvConf`, so this file mainly works as a boundary adapter for daemon startup/configuration flow.

### Risks
- Architectural debt: wrapper can mask proper ownership of resolver-path logic.
- Refactor risk: removing/moving it may break daemon initialization paths if call sites are not updated carefully.
- Limited discoverability: users of this wrapper may not realize they depend on libnetwork-internal behavior.

### Study notes
- This file contains no path selection logic itself; to understand real behavior, inspect `daemon/libnetwork/internal/resolvconf`.
- Track references to this exported `Path()` to estimate migration impact before removing it.
- The FIXME is high-signal for future module-boundary cleanup.

