# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/log/nopformatter.go

Source group: `group-032914-bc6dc6700e32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [context.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/log/context.go)
- Purpose: Context-scoped `logrus.Entry` management so logs can carry request/span metadata without global mutation.
- Important symbols/config: `L` (shared base entry), aliases `G/S/U`, private context key `_entryContextKey`; `GetEntry`, `SetEntry`, `UpdateContext`, `WithContext`.
- Dependencies: Go `context`, `github.com/sirupsen/logrus`.
- Integration role: Upstream callers stash and retrieve entries from `context.Context`; `UpdateContext` rebinds entry context after additional context values (like tracing) are attached.
- Risks: Misuse of global `L` fields is explicitly unsafe; repeated `WithContext` copies can hide stale parent contexts if callers forget `UpdateContext`; `context.WithValue` keying is package-private but still runtime type-based.
- Study notes: The API is intentionally copy-on-write (`WithFields`, `WithContext`) to avoid field leakage across goroutines.

## [format.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/log/format.go)
- Purpose: Deterministic formatting helpers for timestamps, durations, I/O endpoints, and generic values to compact JSON strings.
- Important symbols/config: `TimeFormat` (fixed-width RFC3339Nano variant), `DurationFormat*` functions, `FormatIO`, `Format`, internal `encode`.
- Dependencies: `encoding/json`, `protojson`/`proto`, `net`, `reflect`, `logrus`.
- Integration role: Used by logging/tracing paths to serialize structured attributes; protobufs prefer canonical proto JSON with fallback to standard JSON.
- Risks: On format failure, function returns empty string and only emits debug log (possible silent data loss at normal log levels); `FormatIO` fallback behavior depends on runtime type and may serialize unexpectedly large objects.
- Study notes: `encode` disables HTML escaping and trims newline from `json.Encoder.Encode`, preserving single-line log payloads.

## [hook.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/log/hook.go)
- Purpose: `logrus.Hook` that normalizes field values and injects tracing IDs before emission.
- Important symbols/config: `Hook` options `EncodeAsJSON`, `TimeFormat`, `DurationFormat`, `AddSpanContext`; `NewHook` defaults; `Fire`, `encode`, `addSpanContext`.
- Dependencies: `logrus`, OpenCensus `trace`, `internal/logfields`, reflection/time/bytes.
- Integration role: Runs on every log level (`Levels() == AllLevels`), mutating `Entry.Data` in place so downstream formatter/exporters (stdout/ETW paths) see encoded strings and trace/span IDs.
- Risks: In-place mutation may surprise callers reusing maps; JSON encoding errors are injected as extra `*-error` fields rather than failing hook, which can mask serialization issues; pointer/interface reflection paths can produce `"null"` sentinel string.
- Study notes: Primitive/error types intentionally bypass JSON encoding; `bytes.Buffer` is converted to raw bytes then JSON-encoded to avoid lossy string conversion.

## [nopformatter.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/log/nopformatter.go)
- Purpose: No-op `logrus.Formatter` implementation.
- Important symbols/config: `NopFormatter` with `Format(*Entry) ([]byte, error)` returning `(nil, nil)`.
- Dependencies: `logrus`.
- Integration role: Lets hooks/exporters handle output side effects while suppressing formatter-produced bytes.
- Risks: If used without an alternate sink/hook, logs effectively disappear.
- Study notes: Minimal type used as an explicit “formatter disabled” switch.

## [scrub.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/log/scrub.go)
- Purpose: Best-effort redaction of sensitive env/config data from JSON payloads before logging.
- Important symbols/config: global atomic `_scrub` toggle via `SetScrubbing`/`IsScrubbingEnabled`; keyword gate `_scrubKeywords` (`env`, `Environment`); redaction marker `"<scrubbed>"`; entry points `ScrubProcessParameters`, `ScrubBridgeCreate`, `ScrubBridgeExecProcess`.
- Dependencies: `encoding/json`, `bytes`, `sync/atomic`, `internal/hcs/schema2`, shared `encode`.
- Integration role: Pre-log sanitizer for HCS/GCS bridge request shapes; parses into generic maps and rewrites known nested fields (`annotations`, `process.env`, `ProcessParameters.Environment`).
- Risks: Schema-fragile map-walking (`ErrUnknownType` on unexpected shape); case-sensitive keyword prefilter can miss variants; only known fields are scrubbed (partial coverage); malformed/unknown payloads bypass or error.
- Study notes: Fast-path exits (`scrub disabled`, `no keyword`, `invalid JSON`) reduce overhead; `isRequestBase` guards assume `ActivityId` and `ContainerId` are always present.

