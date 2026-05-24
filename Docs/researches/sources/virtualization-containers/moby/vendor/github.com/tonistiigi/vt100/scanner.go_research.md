# Research: sources/virtualization-containers/moby/vendor/github.com/tonistiigi/vt100/scanner.go

Source group: `group-034044-7507c8768638`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/vt100/.travis.yml`
- **Purpose**: Minimal CI declaration for upstream package; indicates Go-based build/test environment.
- **Important config**: `language: go` only; no pinned Go version, matrix, or custom script.
- **Dependencies**: Travis CI + default Go toolchain behavior.
- **Integration role**: Historical upstream metadata; usually inert inside vendored code in Moby.
- **Risks**: No reproducibility guarantees from this file alone; CI behavior depends on Travis defaults at the time.
- **Study notes**: Ignore for runtime behavior; focus on Go sources for functional analysis.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/vt100/LICENSE`
- **Purpose**: MIT license grant/disclaimer for the vendored vt100 package.
- **Important terms**: Broad reuse rights (copy/modify/distribute/sublicense/sell) with attribution requirement; warranty/liability disclaimer.
- **Dependencies**: None (legal text).
- **Integration role**: Governs legal use of this vendor subtree within Moby distribution.
- **Risks**: Compliance risk if copyright/permission text is omitted in redistribution.
- **Study notes**: Track this when auditing third-party notices.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/vt100/README.md`
- **Purpose**: High-level package description and scope.
- **Important claims**: Supports cursor movement, erasing, text properties, 16 colors, save/restore cursor, UTF-8, scrolling; explicitly unstable API (`v0`).
- **Dependencies**: Mentions lineage from `jaguilar/vt100`; references GoDoc.
- **Integration role**: Sets expectation that this is a “quick-and-dirty” screen reader/emulator, not full terminal fidelity.
- **Risks**: Feature gaps are intentional (no prompts/cooked mode), so consumers may mis-handle complex terminal apps.
- **Study notes**: Treat README as capability boundary; verify behavior against `command.go` and `vt100.go`.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/vt100/command.go`
- **Purpose**: Command model and execution for parsed terminal operations (printable runes, control chars, escape sequences).
- **Important symbols/configuration**:
  - `Command` interface with `display(*VT100) error`.
  - `UnsupportedError` + `supportErrors` expvar map (`vt100-unsupported-operations`) for telemetry.
  - `intHandlers` dispatch table for supported escape commands (`A/B/C/D/H/f/J/K/m/s/u/7/8`).
  - `updateAttributes` handles SGR subset (intensity, underscore, blink, inverse, conceal, 16-color fg/bg, defaults).
  - `sanitize` + `home` clamp cursor to bounds and return out-of-bounds error.
  - `argInts` parses `;`-separated numeric args.
- **Dependencies**: `expvar`, `image/color`, `regexp`, `strconv`, `strings`; tight coupling to `VT100` methods in `vt100.go`.
- **Integration role**: Core interpreter layer between byte-stream parsing (`scanner.go`) and state mutation (`vt100.go`).
- **Risks**:
  - Partial ANSI support; unknown commands/attributes produce `UnsupportedError`.
  - Some control chars defined but not implemented (`tab`, `vertical tab`, `formfeed` no-ops).
  - `linefeed` resets `X=0`, which differs from some terminal newline modes.
  - `Negative` field exists in `Format` but SGR uses `Inverse`; potential naming drift/confusion.
- **Study notes**: If behavior mismatches target apps, extend `intHandlers`/SGR cases first and add tests around unsupported counters.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/vt100/scanner.go`
- **Purpose**: Streaming decoder from `io.RuneScanner` into `Command` objects.
- **Important symbols/configuration**:
  - `Decode` routes rune to `scanEscapeCommand`, `controlCommand`, or `runeCommand`.
  - Rejects invalid UTF-8 via replacement-char check (`size==1`).
  - Supports both ESC (`\u001b`) and single-rune CSI (`\u009b`).
  - `csEnd` identifies CSI terminator range `[64..126]`.
  - Quote toggle handling in `scanEscapeCommand` delays terminator detection inside `"..."`.
- **Dependencies**: `bytes`, `io`, `unicode`.
- **Integration role**: Parser front-end consumed by `VT100.Write` loop.
- **Risks**:
  - On malformed/incomplete sequences, caller behavior determines recovery (`Write` stores small leftovers only).
  - Escape parsing is permissive/minimal and may not match all real terminal edge cases.
- **Study notes**: For parser bugs, inspect interaction with `Write` buffering policy in `vt100.go`.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/vt100/vt100.go`
- **Purpose**: Terminal state model and mutators; provides write/process pipeline and HTML rendering.
- **Important symbols/configuration**:
  - Core types: `VT100`, `Cursor`, `Format`, `Intensity`.
  - Color constants and `Format.css()` for HTML styling.
  - `NewVT100(y,x)` initializes content/format grids; panics on zero dimensions.
  - `Write([]byte)` decodes commands, applies with `Process`, and keeps short undecoded tail in `unparsed`.
  - Cursor/state ops: `put`, `advance`, `scrollIfNeeded`, `home`, `backspace`, `save/unsave`.
  - Erase ops: `eraseColumns`, `eraseLines`, `eraseRegion`, `clear`.
  - `Resize` grows/shrinks buffers with minimum clamps (`x>=6`, `y>=1`).
- **Dependencies**: `scanner.Decode`, command handlers, stdlib `bytes`, `fmt`, `image/color`, `sort`, `strings`.
- **Integration role**: Execution engine for parsed terminal streams; vendored utility likely used where Moby needs ANSI-screen emulation/snapshotting.
- **Risks**:
  - `Write` ignores decode/process errors and returns `(n, nil)`; failures can be silent.
  - `scrollIfNeeded` scrolls `Content` only, not `Format` rows, risking style/content desync during scroll.
  - `clear` bounds-check uses `len(v.Content[0])` for all rows; assumes rectangular invariant.
  - HTML output is for debugging, not a full/secure rendering layer.
- **Study notes**:
  - Highest-value audit points: scroll correctness (`Content` vs `Format`), silent error handling in `Write`, ANSI coverage gaps vs consumer needs.
  - If modifying behavior, add targeted tests around resize, wrap/scroll, erase semantics, and partial escape buffering.

