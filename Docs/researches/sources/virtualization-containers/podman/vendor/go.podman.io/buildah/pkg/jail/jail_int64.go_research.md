# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/jail/jail_int64.go

Source group: `group-035586-f5ca689ca10b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/jail/jail.go`

- **Purpose**
  - FreeBSD-only jail wrapper for Buildah: builds jail parameter vectors, calls `jail_set(2)`/`jail_get(2)`, and exposes helpers for create/update/lookup plus VNET behavior gating by kernel version.

- **Important symbols/configuration**
  - `type NS` with `DISABLED/NEW/INHERIT` for namespace-like jail params (`ip4`, `ip6`, `host`, `vnet`).
  - Jail operation flags: `JAIL_CREATE`, `JAIL_UPDATE`, `JAIL_ATTACH`.
  - `config.params map[string]any` stores raw jail key/value parameters.
  - `Set(key, value)` enforces type checks:
    - `int32` keys: `jid`, `devfs_ruleset`, `enforce_statfs`, `children.max`, `securelevel`.
    - `NS` keys: `ip4`, `ip6`, `host`, `vnet` (with `host`/`vnet` not allowing `DISABLED`).
    - bool keys transformed via paired names (`persist` ↔ `nopersist`, `allow.*` ↔ `allow.no*`) using `handleBoolSetting`.
    - default non-special keys must be `string`.
  - `getIovec()` converts params into alternating key/value `syscall.Iovec` entries for kernel syscalls.
  - `NeedVnetJail()` caches result via `sync.Once`; default `true`, switches to `false` for FreeBSD `13.3+` based on `util.ReadKernelVersion()` + `parseVersion()`.

- **Dependencies**
  - Low-level syscall path: `syscall.Syscall`, `golang.org/x/sys/unix` (`SYS_JAIL_SET`, `SYS_JAIL_GET`), `unsafe`.
  - Logging/error policy: `logrus` (`Fatalf` for validation failures, `Errorf` for version detection failure).
  - Kernel version source: `go.podman.io/buildah/pkg/util.ReadKernelVersion`.

- **Integration role**
  - Acts as the FreeBSD jail abstraction layer used by higher Buildah/container setup code, especially jail lifecycle and network setup decisions around VNET jail ownership.

- **Risks / sharp edges**
  - `Set()` uses `logrus.Fatalf` on bad input, which terminates process; this is aggressive for a library-style package.
  - `getIovec()` map iteration is nondeterministic (Go map order); usually acceptable if kernel treats parameter pairs independently, but ordering assumptions would be unsafe.
  - Potential pointer-lifetime/aliasing concern: numeric entries store pointers to local `v` (`&v`) in loop; correctness relies on escape behavior and may be fragile.
  - `parseVersion()` comment claims support for `<major>-STABLE` / `<major>-CURRENT`, but implementation requires `<major>.<minor>-...`; mismatch causes parse failure and conservative fallback (`NeedVnetJail=true`).
  - Version gating ignores patch level and uses only major/minor.

- **Study notes**
  - Verify upstream/callsite expectations for fatal validation behavior.
  - Confirm whether multiple numeric jail params can be set safely in one `config` (pointer aliasing check).
  - Add/locate tests for version parsing against real FreeBSD version strings across releases.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/jail/jail_int32.go`

- **Purpose**
  - 32-bit FreeBSD (`386`/`arm`) implementation of `stringToIovec` with `Iovec.Len` as `uint32`.

- **Important symbols/configuration**
  - Build tags: `//go:build (386 || arm) && freebsd`.
  - `stringToIovec(val string)`: converts NUL-terminated byte slice from `syscall.ByteSliceFromString` into `syscall.Iovec`.

- **Dependencies**
  - `syscall.ByteSliceFromString`, `syscall.Iovec`.

- **Integration role**
  - Architecture-specific helper used by `getIovec()` in `jail.go` for jail key/value string encoding.

- **Risks / sharp edges**
  - Relies on syscall package behavior and legacy low-level APIs.
  - Any arch tag mistake would break struct field typing at compile time.

- **Study notes**
  - Confirms codebase intentionally maintains per-arch `Iovec.Len` typing instead of reflection/generic abstraction.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/jail/jail_int64.go`

- **Purpose**
  - Non-`386/arm` FreeBSD implementation of `stringToIovec` with `Iovec.Len` as `uint64`.

- **Important symbols/configuration**
  - Build tags: `//go:build !(386 || arm) && freebsd`.
  - Same logic as int32 variant, differing only in `Len` width.

- **Dependencies**
  - `syscall.ByteSliceFromString`, `syscall.Iovec`.

- **Integration role**
  - Complements `jail_int32.go` so `jail.go` can use one `stringToIovec` API across FreeBSD architectures.

- **Risks / sharp edges**
  - Duplication across two files can drift if one is modified without the other.
  - Uses `syscall` package (stable but low-level/legacy style).

- **Study notes**
  - This split is a portability shim; if refactoring, preserve build-tag semantics and `Iovec` ABI correctness.

