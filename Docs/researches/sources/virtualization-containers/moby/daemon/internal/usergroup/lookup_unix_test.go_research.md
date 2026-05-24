# Research: sources/virtualization-containers/moby/daemon/internal/usergroup/lookup_unix_test.go

Source group: `group-032502-f4a96058448f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/usergroup/add_linux.go`
- Purpose: Linux-only creation of a system user/group for user-namespace remapping, then provisioning `/etc/subuid` and `/etc/subgid` ranges.
- Important symbols/config:
  - `AddNamespaceRangesUser(name)` is the main entrypoint.
  - `defaultRangeLen=65536`, `defaultRangeStart=100000` control subordinate ID allocation.
  - `once` + `userCommand` cache whether `adduser` or `useradd` is available.
  - `idOutRegexp` parses `id <name>` output for uid/gid.
- Dependencies:
  - External commands: `adduser`/`useradd`, `id`, `usermod`.
  - `github.com/moby/sys/user` for global subuid/subgid parsing.
  - `lazyregexp` for regex compilation/use.
- Integration role: Supplies the remap account bootstrap used before identity mapping (`LoadIdentityMapping`) can succeed.
- Risks:
  - Heavy dependence on distro command behavior/flags and `id` output format.
  - Global `userCommand` chosen once per process; path/tooling changes later are ignored.
  - Range overlap check is simplistic boundary logic; correctness depends on sorted complete range data.
  - Requires elevated privileges and writable passwd/group/subid files.
- Study notes:
  - Verify compatibility of `adduser` flags across distros.
  - Confirm `wouldOverlap` boundary semantics for exact end/start adjacency.
  - Check if concurrent processes could race while picking next available sub-range.

### `sources/virtualization-containers/moby/daemon/internal/usergroup/add_linux_test.go`
- Purpose: Root-required integration tests for Linux user creation, identity mapping usability, and lookup parity by name vs ID.
- Important symbols/config:
  - `TestNewIDMappings` validates created mapping can own/access filesystem objects via mapped root uid/gid.
  - `TestLookupUserAndGroup` validates lookup consistency.
  - `delUser` cleanup helper uses `userdel`.
- Dependencies:
  - Host tools/users DB (`userdel`, system account DB).
  - `moby/sys/user.MkdirAllAndChown`.
  - `gotest.tools` (`assert`, `cmp`, `skip`).
- Integration role: End-to-end safety net for account bootstrap + mapping + lookup path.
- Risks:
  - Mutates host user database; safe only in isolated test environments.
  - Fixed username `tempuser` can collide with preexisting accounts.
  - Tests skipped unless run as root, reducing default coverage.
- Study notes:
  - Consider randomized usernames and stronger cleanup guarantees.
  - Evaluate running in disposable namespace/VM to avoid host pollution.

### `sources/virtualization-containers/moby/daemon/internal/usergroup/add_unsupported.go`
- Purpose: Non-Linux stub for `AddNamespaceRangesUser`.
- Important symbols/config: Always returns `(-1, -1, error)` with unsupported-OS message.
- Dependencies: `fmt` only.
- Integration role: Keeps cross-platform build behavior explicit while limiting feature to Linux.
- Risks:
  - Any caller not handling this error on non-Linux will fail at runtime.
- Study notes:
  - Confirm higher layers gate/feature-detect before invoking on unsupported platforms.

### `sources/virtualization-containers/moby/daemon/internal/usergroup/lookup_unix.go`
- Purpose: User/group lookup on Unix via local file parsing first, then `getent`; also builds ID mappings from `/etc/subuid` and `/etc/subgid`.
- Important symbols/config:
  - Lookup APIs: `LookupUser`, `LookupUID`, `LookupGroup`, `LookupGID`.
  - Fallback path: `callGetent(database,key)` with mapped exit-code errors.
  - Mapping API: `LoadIdentityMapping(name)` + `lookupSubRangesFile(path, usr)`.
  - Subrange filter matches either username or numeric UID string.
- Dependencies:
  - `github.com/moby/sys/user` lookup/parsers and `IdentityMapping` types.
  - External `getent` command resolved via `resolveBinary`.
  - `syscall.WaitStatus` for exit code extraction.
- Integration role: Central identity resolution layer used by daemon components needing host account/group and remap range data.
- Risks:
  - Requires `getent` availability for non-files NSS backends; minimal fallback if absent.
  - `lookupSubRangesFile` error text always says “no subuid ranges” even when called for `/etc/subgid`.
  - Uses `CombinedOutput`; parsing assumes standard passwd/group line format.
- Study notes:
  - Check call sites for user-friendly surfacing of getent-specific errors.
  - Consider refining error messages by file/database context (`subuid` vs `subgid`).

### `sources/virtualization-containers/moby/daemon/internal/usergroup/lookup_unix_test.go`
- Purpose: Validates error behavior when looking up nonexistent users/groups/IDs.
- Important symbols/config:
  - `TestLookupUserAndGroupThatDoesNotExist` asserts exact error for missing named entries.
  - UID/GID negative lookups only assert non-nil error (`ErrorContains("", ...)` pattern).
- Dependencies: `gotest.tools` assert/cmp.
- Integration role: Protects expected failure contracts for callers handling missing identities.
- Risks:
  - Assertions rely on exact message strings from `callGetent`, which may be brittle if wording changes.
- Study notes:
  - Could strengthen UID/GID negative-path assertions with deterministic message checks where possible.

### `sources/virtualization-containers/moby/daemon/internal/usergroup/parser.go`
- Purpose: Thin wrappers for parsing `/etc/subuid` and `/etc/subgid` entries by exact username.
- Important symbols/config:
  - Constants: `subuidFileName`, `subgidFileName`.
  - Functions: `parseSubuid(username)`, `parseSubgid(username)`.
- Dependencies: `github.com/moby/sys/user.ParseSubIDFileFilter`.
- Integration role: Internal helper used during subordinate-range creation checks.
- Risks:
  - Filters only by `sid.Name == username`; does not include UID-string alias behavior used elsewhere.
- Study notes:
  - Compare semantics with `lookupSubRangesFile` to ensure intentional differences.

### `sources/virtualization-containers/moby/daemon/internal/usergroup/parser_test.go`
- Purpose: Verifies parser behavior with comments/blank lines in subid-format files.
- Important symbols/config:
  - Constructs temp file with mixed entries/comments.
  - Asserts filtered result count and exact `SubID`/`Count`.
- Dependencies: stdlib temp file APIs + `moby/sys/user.ParseSubIDFileFilter`.
- Integration role: Regression coverage for tolerant subid file parsing.
- Risks:
  - Test bypasses local wrappers and directly tests `moby/sys/user` parser behavior.
- Study notes:
  - Consider adding direct tests for `parseSubuid`/`parseSubgid` wrappers for completeness.

### `sources/virtualization-containers/moby/daemon/internal/usergroup/utils_unix.go`
- Purpose: Secure-ish binary resolution helper that ensures looked-up path resolves to expected basename.
- Important symbols/config:
  - `resolveBinary(binname)` uses `exec.LookPath` then `filepath.EvalSymlinks`, and validates final basename.
- Dependencies: stdlib `os/exec`, `filepath`, `fmt`.
- Integration role: Shared guard for invoking system tools (`adduser`, `useradd`, `getent`, etc.).
- Risks:
  - Basename check may reject wrapper/proxy binaries that intentionally resolve to differently named targets.
  - PATH trust and symlink resolution behavior still depend on runtime environment.
- Study notes:
  - Review whether basename strictness is a deliberate security constraint vs portability tradeoff.

