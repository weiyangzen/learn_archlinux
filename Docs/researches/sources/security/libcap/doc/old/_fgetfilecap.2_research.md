# Research: sources/security/libcap/doc/old/_fgetfilecap.2

Source group: `group-026759-c11552432eb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/libcap/doc/old/README`
### Purpose
States this entire `doc/old` set is not relevant to the current release.

### Important symbols/configuration
No symbols; only a maintenance/status note.

### Dependencies
None.

### Integration role
Acts as a guardrail for maintainers: these files are archival/legacy docs, not active release documentation.

### Risks
High risk of confusion if indexed by tooling or read as current API reference.

### Study notes
Treat everything under `doc/old/` as historical context unless corroborated by current manpages/docs.

---

## `sources/security/libcap/doc/old/_fgetfilecap.2`
### Purpose
Troff redirect stub to another manpage.

### Important symbols/configuration
Uses `.so man2/_setfilecap.2` (manpage include directive).

### Dependencies
Depends entirely on `man2/_setfilecap.2` content.

### Integration role
Provides alias/entry-point for `_fgetfilecap(2)` while centralizing text in one canonical page.

### Risks
If the target page is moved/removed, this alias breaks silently for readers/builds.

### Study notes
Read `_setfilecap.2` for real semantics.

---

## `sources/security/libcap/doc/old/_fsetfilecap.2`
### Purpose
Redirect stub for `_fsetfilecap(2)` docs.

### Important symbols/configuration
`.so man2/_setfilecap.2`.

### Dependencies
`man2/_setfilecap.2`.

### Integration role
Avoids duplicated documentation for related file-capability syscalls.

### Risks
Same alias fragility as above.

### Study notes
Canonical details are in `_setfilecap.2`.

---

## `sources/security/libcap/doc/old/_getfilecap.2`
### Purpose
Redirect stub for `_getfilecap(2)` docs.

### Important symbols/configuration
`.so man2/_setfilecap.2`.

### Dependencies
`man2/_setfilecap.2`.

### Integration role
Name-specific manpage entry pointing to shared syscall family documentation.

### Risks
Potential reader confusion if they expect standalone content.

### Study notes
Use `_setfilecap.2` as source of truth.

---

## `sources/security/libcap/doc/old/_getproccap.2`
### Purpose
Redirect stub for `_getproccap(2)` docs.

### Important symbols/configuration
`.so man2/_setproccap.2`.

### Dependencies
`man2/_setproccap.2`.

### Integration role
Alias into shared process-capability syscall documentation.

### Risks
Alias target coupling; stale if target is outdated.

### Study notes
Read `_setproccap.2` for behavior/errors.

---

## `sources/security/libcap/doc/old/_setfilecap.2`
### Purpose
Legacy manpage for Linux-specific low-level file capability syscalls:
`_setfilecap`, `_getfilecap`, `_fsetfilecap`, `_fgetfilecap`.

### Important symbols/configuration
- Header: `<sys/capability.h>`
- Linkage note: `cc ... -lcap`
- Core args: `usize`, `__cap_s` sets (`iset`, `pset`, `eset`)
- Capability requirements: `CAP_FSETCAP`, `CAP_FOWNER`
- Documents effective-file-cap as a single-bit flag behavior.

### Dependencies
- Linux kernel POSIX.1e capability support (`ENOSYS` if absent)
- Filesystem support for file capabilities (`EINVAL` if unsupported)
- libcap user-space types/APIs.

### Integration role
Historical documentation for direct syscall-style interfaces; points users to portable libcap APIs (`cap_set_file`, `cap_get_file`, `cap_set_fd`, `cap_get_fd`).

### Risks
- Marked old/irrelevant to release; may not match modern kernel/libcap behavior.
- Apparent synopsis inconsistencies (`_getproccap`/`_fgetproccap` names appear where file variants are expected), indicating potential doc drift/errors.
- Encourages non-portable interfaces if read without context.

### Study notes
Use this mainly to understand historical capability model and error surface; prefer current portable libcap interfaces in active code.

---

## `sources/security/libcap/doc/old/_setproccap.2`
### Purpose
Legacy manpage for process capability syscalls `_setproccap` and `_getproccap`.

### Important symbols/configuration
- Header: `<sys/capability.h>`
- `usize` allows user/kernel capability-set size mismatch handling (truncate/zero-fill).
- Permission model: cannot add to `Permitted` arbitrarily; `Effective`/`Inheritable` constrained by `Permitted`.

### Dependencies
- Linux POSIX.1e capability kernel support
- libcap capability set structures.

### Integration role
Historical low-level process-capability reference; maps to portable interfaces `cap_set_proc(3)` and `cap_get_proc(3)`.

### Risks
Outdated semantics risk if used as authoritative for modern systems; Linux-specific and non-portable.

### Study notes
Useful for conceptual grounding of `Permitted`/`Effective`/`Inheritable` constraints; validate against current manpages before implementation.

