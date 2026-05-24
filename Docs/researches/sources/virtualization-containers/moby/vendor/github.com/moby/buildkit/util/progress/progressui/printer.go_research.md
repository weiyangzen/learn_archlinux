# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/progressui/printer.go

Source group: `group-033682-48ab877f32e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/progressui/colors.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/progressui/colors.go)
- **Purpose:** Parses and applies `BUILDKIT_COLORS` overrides for progress UI status colors.
- **Important symbols/config:**
  - `termColorMap`: named ANSI color lookup (`default`, base colors, `light-*` variants).
  - `setUserDefinedTermColors`: main env parser for `key=value` entries.
  - `parseKeys`: supported keys are only `run`, `cancel`, `error`, `warning`.
  - `readRGB` + `isValidRGB`: supports custom `R,G,B` (0-255 each).
- **Dependencies:** `aec` for ANSI color values, `csvvalue` for robust CSV-style parsing, `bklog` for warnings.
- **Integration role:** Writes package globals (`colorRun`, `colorCancel`, `colorError`, `colorWarning`) used by tty rendering in `display.go`.
- **Risks:** Invalid entries are silently ignored except logs; unknown keys are accepted syntactically but dropped; color parsing behavior depends on CSV escaping rules (colon/comma separators).
- **Study notes:** Verify exact `BUILDKIT_COLORS` grammar (colon-separated entries, comma-separated RGB) and test quoting/escaping edge cases.

### [/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/progressui/display.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/progressui/display.go)
- **Purpose:** Core progress rendering engine; ingests `client.SolveStatus` stream and renders in tty, plain text, raw JSON, or discard mode.
- **Important symbols/config:**
  - `Display`, `display` interface, `DisplayMode`, `NewDisplay`.
  - `UpdateFrom`: event loop with ticker refresh + rate limiter; honors `TTY_DISPLAY_RATE`.
  - `trace`/`vertex`/`vertexGroup`: in-memory model of vertices, statuses, logs, warnings, grouped progress.
  - `mergeIntervals`: merges overlapping `(start,stop)` execution windows (including open-ended intervals).
  - `ttyDisplay.print`: main terminal repaint with counters, per-job lines, optional embedded VT100 snippets.
  - `termPad`, `termHeightInitial`, `termHeight`: layout controls shared across tty logic.
- **Dependencies:** BuildKit client types, `containerd/console`, `vt100`, `aec`, `go-digest`, `units`, `x/time/rate`.
- **Integration role:** Central adapter between solver status events and user-visible progress output; feeds plain mode via `textMux` and prints buffered error logs at end.
- **Risks:**
  - Package globals (`termHeight`) are mutated at runtime; multiple displays in one process could interfere.
  - Internal maps/slices are not synchronized; assumes single update goroutine.
  - Terminal rendering depends on console size and VT100 behavior; malformed log streams may degrade formatting.
  - Grouped progress visibility (`hidden`/weak groups) can make activity appear delayed or missing if group metadata is unusual.
- **Study notes:** Good entry points are `UpdateFrom` → `trace.update` → `displayInfo` → renderer; test with mixed grouped/non-grouped vertices and long-running open intervals.

### [/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/progressui/init.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/progressui/init.go)
- **Purpose:** One-time package initialization for default colors and tty log height.
- **Important symbols/config:**
  - `NO_COLOR`: disables ANSI color globals by leaving them `nil`.
  - OS-specific defaults: Windows uses cyan for run; non-Windows uses blue.
  - `BUILDKIT_COLORS`: applies user overrides via `setUserDefinedTermColors`.
  - `BUILDKIT_TTY_LOG_LINES`: sets initial tty embedded-log height.
- **Dependencies:** `os`, `runtime`, `strconv`, `aec`.
- **Integration role:** Initializes global rendering behavior consumed later by tty output and color application.
- **Risks:** Global mutable state affects all displays in-process; invalid `BUILDKIT_TTY_LOG_LINES` silently ignored.
- **Study notes:** Confirm init order interactions in tests when env vars are set/changed across test cases.

### [/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/progressui/printer.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/progressui/printer.go)
- **Purpose:** Plain-text progress multiplexer selecting which active vertex to print and when, while reducing flicker/noise.
- **Important symbols/config:**
  - `textMux`: stateful printer (`current`, per-status `last`, numbering/indexing, optional `desc`).
  - Throttling heuristics: `antiFlicker`, `maxDelay`, `minTimeDelta`, `minProgressDelta`.
  - `printVtx`: prints events, status deltas, warnings, logs, and terminal completion markers (`DONE`, `CACHED`, `ERROR`, `CANCELED`).
  - `sortCompleted`: deterministic ordering by completion time.
  - `logsBufferSize` ring: keeps recent lines for post-failure dump.
  - `PROGRESS_NO_TRUNC`: controls vertex name truncation behavior in output.
- **Dependencies:** `go-digest`, `units`, `ring`, standard IO/time/sort/context.
- **Integration role:** Used by `plainDisplay` in `display.go`; consumes `trace` updates and produces human-readable incremental logs.
- **Risks:**
  - Heuristic scheduling can starve low-activity vertices from visibility.
  - Behavior of `PROGRESS_NO_TRUNC == "0"` is non-obvious from variable name and may confuse operators.
  - Partial-log handling is delicate; malformed line boundaries can produce awkward prefixes.
- **Study notes:** Validate fairness and readability under many concurrent vertices, especially with sparse status updates and high log volume.

