# Research: sources/security/libcap/goapps/captree/captree.go

Source group: `group-026763-e4912b6bd093`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/libcap/goapps/captree/captree.go`

**Purpose**
- CLI utility that walks Linux process trees from one or more roots (PID or glob-matched process name) and prints per-process capability state.
- Focuses on libcap state visibility: capability set (`cap.Set`) and IAB tuple (`cap.IAB`) across processes and threads.

**Important symbols / configuration**
- Flags:
  - `-proc` (default `/proc`): procfs root override.
  - `-depth` (`0` = unlimited): output traversal depth.
  - `-verbose`: include empty/default capability output.
  - `-color` / `-colour`: tty highlighting for requested PIDs.
- Core types/functions:
  - `task`: process/thread record (`pid`, `cmd`, `cap`, `iab`, `parent`, `threads`, `children`, cached `depth`).
  - `fill(...)`: loads `/proc/<pid>/status`, parent/name, thread list, and capability state.
  - `rDump(...)`: recursive formatter/printer for tree + per-thread differences.
  - `findPIDs(...)`: glob match against process `Name`.
  - `setDepth(...)`: computes node depth via parent recursion.
- Baselines:
  - `empty := cap.NewSet()`, `noiab := cap.IABInit()` used to suppress default/empty output unless verbose.

**Dependencies**
- Stdlib: `flag`, `fmt`, `io/ioutil`, `os`, `path/filepath`, `sort`, `strconv`, `strings`, `sync`, `log`.
- External: `kernel.org/pub/linux/libs/security/libcap/cap` (PID capability and IAB reads).

**Integration role**
- A libcap Go app/tooling example and operational diagnostic utility.
- Demonstrates how to bind procfs traversal with libcap APIs (`cap.ProcRoot`, `GetPID`, `IABGetPID`) for system capability auditing.

**Risks / edge cases**
- Thread capability sampling appears to use leader PID when reading thread caps (`thread.fill(tid, int(n), true)` where `n` is parsed from leader `pid`), which can hide true per-thread capability differences.
- Potential nil dereference in thread comparison path (`t.cap.Cf(...)`, `t.iab.Cf(...)`) if capability reads failed and returned nil.
- `setDepth` assumes parent chain exists in `pids`; missing/invalid parent links can recurse into absent map entries.
- `findPIDs` exits from goroutine (`os.Exit(1)`), causing abrupt termination path.
- Contains dead/redundant logic in numeric-arg handling (`if requested[pid] { continue }` right after setting it true).

**Study notes**
- Read `rDump` carefully first: it defines semantics of grouping (`+{...}`), differing threads (`:>-...`), and when quoted capability/IAB suffixes appear.
- Verify behavior with rapidly changing process tables and permission-restricted PIDs.
- If maintaining: prioritize correctness around per-thread cap fetch and nil-safety before output/UX refinements.

---

## FILE: `sources/security/libcap/goapps/captree/go.mod`

**Purpose**
- Defines a standalone Go module for `captree`.

**Important symbols / configuration**
- `module captree`
- `go 1.16`
- `require kernel.org/pub/linux/libs/security/libcap/cap v1.2.78`

**Dependencies**
- Single direct external dependency: libcap Go bindings package.

**Integration role**
- Pins the libcap API version used by this tool; ensures reproducible builds against the expected capability interfaces.

**Risks / study notes**
- Go version floor is relatively old (`1.16`), and code uses deprecated `io/ioutil`; modernization may be needed in newer toolchains/projects.
- Any libcap API/behavior changes beyond `v1.2.78` should be validated against output semantics and nil/error handling paths.

