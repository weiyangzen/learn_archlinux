# Research: sources/virtualization-containers/podman/vendor/github.com/sirupsen/logrus/hooks/syslog/README.md

Source group: `group-035490-8351205c769a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/sirupsen/logrus/hooks/syslog/README.md`

### Purpose
Documents how to attach Logrus syslog hooks for remote (`udp`/`tcp`) and local syslog sockets, and how to customize level routing.

### Important symbols/configuration
- `NewSyslogHook(network, raddr, priority, tag)`
  - `network`, `raddr`: transport target; both empty for local syslog autodial.
  - `priority`: syslog facility/severity seed passed at dial time.
  - `tag`: syslog tag.
- `log.Hooks.Add(hook)` / `log.AddHook(...)`: integration point with Logrus.
- Custom level filtering via overriding `Levels()` on a wrapper type around `*logrus_syslog.SyslogHook`.

### Dependencies
- Go stdlib: `log/syslog`
- External: `github.com/sirupsen/logrus`, `github.com/sirupsen/logrus/hooks/syslog`

### Integration role
Acts as usage contract for vendored hook behavior and highlights an important nuance: by default the hook handles all Logrus levels unless `Levels()` is narrowed.

### Risks
- Potential operator confusion: `priority` in `NewSyslogHook` does not by itself limit emitted Logrus levels.
- Remote endpoint examples (`localhost:514`) assume running syslog listener; silent non-use if hook creation fails and error is ignored.

### Study notes
- Keep in mind dual-level strategy pattern: local logger level can be broader than syslog hook level by custom `Levels()`.
- Empty `network`/`raddr` is intentional for local Unix socket paths.

---

## `sources/virtualization-containers/podman/vendor/github.com/sirupsen/logrus/hooks/syslog/syslog.go`

### Purpose
Implements the actual Logrus hook that forwards log entries to syslog on non-Windows/non-nacl/non-plan9 platforms.

### Important symbols/configuration
- Build tag: `// +build !windows,!nacl,!plan9` (platform exclusion).
- `type SyslogHook`:
  - `Writer *syslog.Writer`
  - `SyslogNetwork string`
  - `SyslogRaddr string`
- `NewSyslogHook(...)`:
  - Calls `syslog.Dial(...)`.
  - Returns hook even when `err != nil` (caller must gate usage on error).
- `Fire(entry *logrus.Entry) error`:
  - Serializes via `entry.String()`.
  - Level mapping:
    - `Panic/Fatal -> Crit`
    - `Error -> Err`
    - `Warn -> Warning`
    - `Info -> Info`
    - `Debug/Trace -> Debug`
- `Levels() []logrus.Level` returns `logrus.AllLevels`.

### Dependencies
- Stdlib: `fmt`, `log/syslog`, `os`
- External: `github.com/sirupsen/logrus`

### Integration role
Core adapter between Logrus entry model and syslog writer API; intended to be attached as a Logrus hook in application bootstrap.

### Risks
- `hook.Writer` may be nil if construction error is ignored; `Fire` would panic on method call.
- `entry.String()` format depends on current formatter; syslog receives formatted text, not raw structured fields.
- Error reporting in `Fire` writes to `stderr` on serialization failure, which may duplicate/escape normal logging paths.

### Study notes
- Behavior confirms README note: all levels are hooked by default; selective syslog emission requires custom `Levels()`.
- Stored `SyslogNetwork`/`SyslogRaddr` are informational only in this file (no reconnect/retry logic).

