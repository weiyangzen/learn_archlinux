# Research: sources/virtualization-containers/moby/daemon/events/testutils/testutils.go

Source group: `group-032419-f8c3400fec32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/events/testutils/testutils.go`

**Purpose**
- Provides test-side parsing helpers for Docker/Moby CLI event output strings.
- Converts a formatted event line into:
  - a named-capture map (`ScanMap`)
  - a typed `events.Message` (`Scan`)

**Important symbols / configuration**
- Regex fragments:
  - `reTimestamp`, `reEventType`, `reAction`, `reID`, `reAttributes`
- `eventCliRegexp`:
  - Built once with `lazyregexp.New(...)`
  - Anchored with `\A ... \z` to require full-line matches.
- `ScanMap(text string) map[string]string`:
  - Returns named capture groups from one matched event line.
  - Returns empty map when no match.
- `Scan(text string) (*events.Message, error)`:
  - Validates via `ScanMap`.
  - Parses timestamp with `timestamp.Parse(..., time.Now())`.
  - Parses attributes from `"(k=v, ...)"` string using `strings.SplitSeq` + `strings.Cut`.
  - Builds `events.Message` with `Time`, `TimeNano`, `Type`, `Action`, and `Actor`.

**Dependencies**
- External/internal packages:
  - `github.com/moby/moby/api/types/events` (target struct/types)
  - `github.com/moby/moby/v2/daemon/internal/lazyregexp` (compiled regex helper)
  - `github.com/moby/moby/v2/daemon/internal/timestamp` (timestamp parsing behavior)
- Stdlib:
  - `fmt`, `strings`, `time`

**Integration role**
- Sits in `daemon/events/testutils`, so this is a reusable testing utility for event-output assertions.
- Bridges human-readable CLI event format to typed event data used by daemon/event tests.

**Risks / edge cases**
- Attribute parsing when no attributes:
  - Optional regex group can produce empty `md["attributes"]`; split loop may still add `attrs[""] = ""`.
- Attribute value format assumptions:
  - Split delimiter is hardcoded `", "`; different spacing/escaping can misparse.
  - `strings.Cut` ignores missing `=` errors (`_`), silently producing partial/empty values.
- Regex strictness vs format drift:
  - Parser is tightly coupled to current CLI output ordering/spacing.
  - `reTimestamp` uses `.` before nanoseconds (matches any char, not literal dot), which may be broader than intended.
- Only first match is used (`matches[0]`), despite `FindAll...`; effectively single-line/single-event parsing.

**Study notes**
- Good example of “golden-format” test parser: strict full-line regex + typed conversion.
- If reused beyond tests, attribute parsing and timestamp regex would benefit from tighter validation and explicit empty-group handling.

