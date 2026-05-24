# Research: sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/proc/cmdline.go

Source group: `group-035176-85fde3cc3130`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `attr.go`
- **Purpose**: Reads `/proc/<pid>/attr/current` to obtain Linux security label context (e.g., SELinux/AppArmor style label exposure from procfs).
- **Key symbol**: `ParseAttrCurrent(pid string) (string, error)`.
- **Behavior details**:  
  - Returns trimmed label on success.  
  - If reading fails, checks `/proc/<pid>` existence.  
  - Returns `""` + error when PID is gone (`os.ErrNotExist` / `unix.ESRCH`).  
  - Returns `"?"` when PID exists but label interface appears unsupported.
- **Dependencies**: `os`, `fmt`, `strings`, `errors`, `golang.org/x/sys/unix`.
- **Integration role**: Provides resilient label lookup so higher-level process formatting can degrade gracefully on hosts without LSM labeling support.
- **Risks / study notes**: `"?"` is a sentinel with semantic meaning; downstream consumers must distinguish it from real labels and hard errors.

### `cmdline.go`
- **Purpose**: Parses `/proc/<pid>/cmdline` into argv-like tokens.
- **Key symbol**: `ParseCmdLine(pid string) ([]string, error)`.
- **Behavior details**: Reads raw NUL-delimited cmdline and splits using `bytes.SplitSeq(data, []byte{0})`, appending each segment as a string.
- **Dependencies**: `os`, `fmt`, `bytes`.
- **Integration role**: Supplies command/argument display data for ps-like output.
- **Risks / study notes**: proc cmdline commonly ends with a trailing NUL, so splitting may include a final empty string; callers may need filtering if strict argv semantics are required.

### `ns.go`
- **Purpose**: Namespace and user/group mapping helpers for procfs.
- **Key symbols**:  
  - `ParsePIDNamespace(pid)` reads `/proc/<pid>/ns/pid` symlink target.  
  - `ParseUserNamespace(pid)` reads `/proc/<pid>/ns/user` symlink target.  
  - `ReadMappings(path)` parses uid/gid map files into `[]idtools.IDMap`.
- **Behavior details**: `ReadMappings` line-scans `"<containerID> <hostID> <size>"`, returns parsed mappings, EOF as normal completion.
- **Dependencies**: `os`, `fmt`, `bufio`, `io`, `go.podman.io/storage/pkg/idtools`.
- **Integration role**: Foundational for user-namespace-aware identity remapping in status parsing.
- **Risks / study notes**: Strict `fmt.Sscanf` parsing fails hard on malformed/nonstandard lines; good for correctness, but brittle if kernel format unexpectedly changes.

### `pids.go`
- **Purpose**: PID discovery from `/proc` and from the target process cgroup membership.
- **Key symbols**:  
  - `GetPIDs()` enumerates numeric directory names under `/proc`.  
  - `GetPIDsFromCgroup(pid)` dispatches to v1/v2 logic using `cgroups.IsCgroup2UnifiedMode()`.  
  - `getPIDsFromCgroupV1`, `getPIDsFromCgroupV2`.
- **Behavior details**:  
  - v1: parses `/proc/<pid>/cgroup` for `pids` controller path, reads `cgroup.procs`.  
  - v1 fallback: if computed path missing but PID still exists, retries root `.../pids/cgroup.procs` to handle OCI runtime mount quirks.  
  - v2: parses unified entry (`fields[1] == ""`) and reads `<cgroupRoot>/<slice>/cgroup.procs`.
- **Dependencies**: `os`, `bufio`, `fmt`, `filepath`, `strconv`, `strings`, internal `cgroups`.
- **Integration role**: Enables container/process-tree scoping for psgo queries beyond global `/proc` scans.
- **Risks / study notes**: Scanner errors are not explicitly checked after loops; potential silent truncation if unusually long lines or I/O interruption.

### `stat.go`
- **Purpose**: Partial parser for `/proc/<pid>/stat` into a typed struct for core scheduler/memory/process metadata.
- **Key symbols**:  
  - `type Stat` (fields 1–23 subset).  
  - `readStat` var (test seam / mockable reader).  
  - `ParseStat(pid)` parsing function.
- **Behavior details**: Handles executable name in parentheses correctly by locating first `(` and last `)`, then tokenizes remaining fields via `strings.Fields`.
- **Dependencies**: `os`, `fmt`, `strings`, `errors`.
- **Integration role**: Supplies stable low-level process facts used by higher-level formatting/reporting.
- **Risks / study notes**: No explicit field-count validation before indexing `fieldAt(23)`; malformed/truncated data can panic via out-of-range access.

### `status.go`
- **Purpose**: Rich parser for `/proc/<pid>/status` plus optional user-namespace ID remapping.
- **Key symbols**:  
  - `type Status` (broad coverage of status keys).  
  - `ParseStatus(pid, mapUserNS)` orchestration entrypoint.  
  - `parseStatus` line-to-field mapper.  
  - `mapStatus`, `mapStatusField`, `overflowIds`.
- **Behavior details**:  
  - Parses key/value lines with `strings.Fields`, filling known fields.  
  - Validates `Uid:` and `Gid:` must have 4 values.  
  - Optional remap uses `/proc/<pid>/uid_map` + `gid_map` and `idtools.RawToContainer`.  
  - Overflow IDs cached once from `/proc/sys/kernel/overflowuid` and `overflowgid`.
- **Dependencies**: `os`, `bufio`, `fmt`, `strings`, `strconv`, `sync`, `go.podman.io/storage/pkg/idtools`, and local `ReadMappings`.
- **Integration role**: Primary human-readable metadata source; with remapping enabled, presents IDs relative to target user namespace for container-accurate reporting.
- **Risks / study notes**:  
  - `readStatus` does not close opened file (resource leak risk in high-volume calls).  
  - Many fields store only first token (`State`, etc.), intentionally dropping descriptive suffix text.  
  - Unknown/new kernel keys are ignored (forward-compatible but lossy).

