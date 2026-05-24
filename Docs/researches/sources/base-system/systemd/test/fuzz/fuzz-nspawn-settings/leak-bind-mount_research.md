# Research: sources/base-system/systemd/test/fuzz/fuzz-nspawn-settings/leak-bind-mount

Source group: `group-008932-69875fa768e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/test/fuzz/fuzz-nspawn-settings/basic-config`

**Purpose**
- High-coverage “valid-ish” seed for the `fuzz-nspawn-settings` parser: exercises many supported `systemd-nspawn` settings across multiple sections (`[Exec]`, `[Files]`, `[Network]`).

**Important symbols/configuration**
- `[Exec]`: lifecycle/runtime knobs (`Boot`, `Ephemeral`, `Parameters`, `User`, `WorkingDirectory`, `PivotRoot`, `NotifyReady`, `SuppressSync`).
- Capability handling: `Capability`, `DropCapability`, `AmbientCapability`, `NoNewPrivileges`.
- Resource limits: large set of `Limit*` keys plus `OOMScoreAdjust`, `CPUAffinity`.
- Identity/env: `Environment`, `MachineID`, `Hostname`, `PrivateUsers`.
- `[Files]`: mount/fs-related keys (`Bind`, `BindReadOnly`, `TemporaryFileSystem`, `Overlay`, `OverlayReadOnly`, `Inaccessible`, `PrivateUsersOwnership`).
- `[Network]`: network namespace and link setup knobs (`Private`, `VirtualEthernet`, `VirtualEthernetExtra`, `Interface`, `MACVLAN`, `IPVLAN`, `Bridge`, `Zone`, `Port` including negative value case).

**Dependencies**
- Depends on nspawn settings parser accepting INI sections/keys and value grammars (lists, ranges, booleans, paths, capabilities, signals, IDs).
- Implicit dependency on parser-side validation tables for enum-like values (`ResolvConf=copy-host`, `LinkJournal=try-guest`, etc.).

**Integration role**
- Corpus seed for fuzzing breadth: intended to reach many parsing branches and normalization/validation paths in one input.

**Risks surfaced by this input**
- Type/range edge handling (`Port=-1`, limit ranges like `10:20`).
- Multi-token/list parsing (`Interface=eth1 enp0s1`, `CPUAffinity=1,2,3-4`).
- Path/mount syntax complexity in overlay and bind options.
- Enum acceptance/rejection consistency for less common keys.

**Study notes**
- Useful baseline when tracing parser behavior because it combines “mostly structured” values with a few suspicious edge values.
- Good candidate to diff against minimized crash reproducers to isolate which key class triggers faults.

---

## `sources/base-system/systemd/test/fuzz/fuzz-nspawn-settings/leak-bind-mount`

**Purpose**
- Malformed fuzz seed targeting robustness of section/key parsing and bind-mount-related handling; likely crafted/minimized from a crash or sanitizer finding.

**Important symbols/configuration**
- Invalid section header `[/../]`.
- Corrupted/concatenated token line (`ProcessTwo=off` with non-printable byte and trailing `ParameFilters=write` fragment).
- `[Files]` includes malformed `Bind=` value with embedded NUL bytes and garbled text.
- `PrivateUsersChown=no` appears as a key variant to test key recognition/compat behavior.

**Dependencies**
- Parser must safely process arbitrary bytes (including control chars/NULs) in lines and values.
- String handling/mount option parsing code paths are stressed, especially where C-string assumptions can break.

**Integration role**
- Negative corpus entry for memory-safety fuzzing (ASan/UBSan/leak checks), especially around bind/overlay parsing.

**Risks surfaced by this input**
- NUL-byte truncation issues.
- Out-of-bounds reads/writes from malformed key/value splitting.
- Unexpected section-name/path normalization behavior (`/../`).
- Potential leaks on early parse-abort paths.

**Study notes**
- Prioritize reviewing allocation/free flow on parse failure in bind-mount parsing.
- Confirm parser behavior for non-UTF/non-printable bytes is deterministic and bounded.

---

## `sources/base-system/systemd/test/fuzz/fuzz-nspawn-settings/oss-fuzz-13691`

**Purpose**
- Very small reproducer tied to OSS-Fuzz issue `13691`; targets overlay parsing with degenerate delimiter-only syntax.

**Important symbols/configuration**
- `[Files]`
- `Overlay=/:`:` (root path plus empty/partial fields separated by `:`).

**Dependencies**
- Overlay value parser that tokenizes colon-separated components and validates required fields.

**Integration role**
- Regression seed: ensures previously discovered OSS-Fuzz failure remains covered in continuous fuzz runs/tests.

**Risks surfaced by this input**
- Empty token handling and off-by-one logic in colon-split parser.
- Incorrect assumptions about mandatory non-empty mount segments.
- Possible null dereference or leak in partially parsed overlay specs.

**Study notes**
- Map this input to the exact parser function that consumes `Overlay=` and verify explicit checks for empty components before dereference/allocation-dependent steps.


