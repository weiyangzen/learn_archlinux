# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/instructions/commands_runsecurity.go

Source group: `group-033581-f39008d19f70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/instructions/bflag.go`
- **Purpose:** Minimal flag system for Dockerfile instruction parsing (`--flag`, `--flag=value`) with typed values and deferred validation.
- **Important symbols/config:** `BFlags`, `Flag`, `FlagType` (`boolType`, `stringType`, `stringsType`); `AddBool/AddString/AddStrings`; `Parse`; `Used`; `Flag.IsTrue`.
- **Dependencies:** `strings` for tokenization/case; `suggest.WrapError` for unknown-flag suggestions; `pkg/errors` for wrapped errors.
- **Integration role:** Used by parse functions (`parse.go`) to declare allowed flags per instruction, then parse AST-provided `node.Flags`.
- **Risks:** `Used()` and suggestion candidate order are map-iteration dependent (non-deterministic ordering); `IsTrue()` panics on non-bool usage; duplicate non-repeatable flags hard-fail.
- **Study notes:** Supports POSIX-style `--` delimiter; bool flags accept `--x`, `--x=true`, `--x=false`; repeat is allowed only for `stringsType`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/instructions/commands.go`
- **Purpose:** Core typed model for Dockerfile commands/stages plus common interfaces and expansion helpers.
- **Important symbols/config:** `Command` interface; `withNameAndCode`; command structs (`AddCommand`, `CopyCommand`, `RunCommand`, etc.); `Stage`; `withExternalData`.
- **Dependencies:** `parser.Range` locations; `dockerspec.HealthcheckConfig`; `pkg/errors`; helper expanders used by many commands.
- **Integration role:** Output target of parsing (`parse.go`), then consumed by later frontend/build graph logic; `RunCommand` carries extensible state (`withExternalData`) for feature hooks (mount/network/security/device).
- **Risks:** `withExternalData` is untyped (`map[any]any`) and relies on correct keys/type assertions; runtime misuse can panic; expansion mutates structs in place.
- **Study notes:** Expansion support is explicit via interfaces (`SupportsSingleWordExpansion`, `SupportsSingleWordExpansionRaw`), so downstream code can selectively expand only compatible commands.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/instructions/commands_rundevice.go`
- **Purpose:** Adds `RUN --device=...` parsing via run pre/post hooks.
- **Important symbols/config:** `devicesKey`; `runDevicePreHook/runDevicePostHook`; `deviceState`; `Device{Name, Required}`; `ParseDevice`; `GetDevices`.
- **Dependencies:** Hook lists in `parse.go`; `go-csvvalue` for CSV-like flag splitting; `suggest` for unknown key hints.
- **Integration role:** Registers itself in `init()`, adds repeatable `device` flag to `RUN`, parses into typed `[]*Device` stored in `RunCommand` external data.
- **Risks:** `GetDevices` assumes state exists; nil state would panic if called on a command not initialized through normal hooks; option parsing is order-sensitive only insofar as first bare token becomes `Name`.
- **Study notes:** Accepts forms like bare name, `name=...`, `required`, `required=true/false`; unknown keys get suggestion-backed errors.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/instructions/commands_runmount.go`
- **Purpose:** Implements `RUN --mount=...` typed parsing and validation.
- **Important symbols/config:** `MountType` (bind/cache/tmpfs/secret/ssh), `ShareMode` (shared/private/locked), `Mount` fields (`From`, `Source`, `Target`, `ReadOnly`, `CacheID`, `Env`, `Mode/UID/GID`, etc.), hook functions, `parseMount`.
- **Dependencies:** `go-csvvalue`, `docker/go-units` for tmpfs size parsing, `suggest` for enum/key hints, `BFlags` repeatable `mount`.
- **Integration role:** Two-phase behavior: post-hook parses static structure (`setMountState(..., nil)`), later `RunCommand.Expand` re-runs mount parsing with variable expansion.
- **Risks:** Validation is strict and key-order can matter for type-dependent keys (e.g., `required` before `type=secret` can fail because default type starts as `bind`); many type-gated constraints can surprise users.
- **Study notes:** Default read-only is auto-derived (`cache/tmpfs` default writable, others read-only); `from` forbids variable expansion without alias-stage workaround; secret/cache-specific invariants are enforced.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/instructions/commands_runnetwork.go`
- **Purpose:** Adds `RUN --network=...` support.
- **Important symbols/config:** `NetworkMode` constants (`default`, `none`, `host`), `allowedNetwork`, hooks, `GetNetwork`.
- **Dependencies:** Hook system in `parse.go`; `pkg/errors`.
- **Integration role:** Pre-hook registers string flag with default `default`; post-hook validates membership and stores typed state.
- **Risks:** Type assertion on external data assumes normal parse path; invalid value returns clear parse-time error.
- **Study notes:** Small, closed enum; no suggestion wrapper here, only direct validation failure.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/instructions/commands_runsecurity.go`
- **Purpose:** Adds `RUN --security=...` parsing.
- **Important symbols/config:** `SecurityInsecure`, `SecuritySandbox`; `allowedSecurity`; hooks; `GetSecurity`.
- **Dependencies:** Hook system and `pkg/errors`.
- **Integration role:** Mirrors network pattern: declare flag default `sandbox`, validate in post-hook, attach resolved value to `RunCommand`.
- **Risks:** Same external-data type assertion assumptions; closed enum means forward-compat additions require code change.
- **Study notes:** Keeps parser behavior explicit and deterministic for security modes.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/instructions/errors_unix.go`
- **Purpose:** Non-Windows implementation of JSON-form error message helper.
- **Important symbols/config:** `errNotJSON(command, _)`.
- **Dependencies:** `pkg/errors`; build tag `!windows`.
- **Integration role:** Used by `parseShell` (and potentially other JSON-form checks) to produce platform-appropriate diagnostics.
- **Risks:** None significant; intentionally minimal.
- **Study notes:** Keeps platform-specific UX split cleanly at compile time.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/instructions/errors_windows.go`
- **Purpose:** Windows-specific `errNotJSON` with extra hint for unescaped backslashes in JSON array command forms.
- **Important symbols/config:** Regex/path heuristics detecting likely `["c:\..."]` misuse; augments error message with escaped example.
- **Dependencies:** `filepath`, `regexp`, `strings`, `fmt`, `pkg/errors`.
- **Integration role:** Improves common Windows parsing error diagnostics without changing parser semantics.
- **Risks:** Heuristic is intentionally imperfect; may miss or over-trigger edge cases.
- **Study notes:** Good example of platform-targeted developer ergonomics via same function signature as Unix variant.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/instructions/parse.go`
- **Purpose:** Main AST-to-typed-instruction parser and stage assembler for Dockerfiles.
- **Important symbols/config:** `parseRequest`; `ParseInstructionWithLinter`; `Parse`; command-specific parsers (`parseAdd`, `parseRun`, etc.); run hook registries (`parseRunPreHooks`, `parseRunPostHooks`).
- **Dependencies:** Dockerfile `parser` AST types/heredocs, `command` constants, `linter`, `suggest`, `dockerspec`, `bflag` system, helper errors.
- **Integration role:** Central orchestration layer: validates syntax/flags, emits typed command structs/stages, attaches source location/comments for linting and diagnostics.
- **Risks:** Behavior depends on hook registration order from `init()` in other files; extensive mutable in-place parsing/expansion semantics increase coupling; some errors are generic when context is malformed.
- **Study notes:** Notable features include meta-ARG handling before first `FROM`, stage name/casing lint checks, heredoc source materialization for `ADD/COPY/RUN`, and JSON-vs-shell argument handling via attributes.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/instructions/support.go`
- **Purpose:** Shared helper for command argument form normalization (exec/JSON vs shell form).
- **Important symbols/config:** `handleJSONArgs(args, attributes)`.
- **Dependencies:** `strings.Join`.
- **Integration role:** Used by `parseRun`, `parseCmd`, `parseEntrypoint`, `parseShell`, `parseHealthcheck` to preserve JSON array semantics or collapse shell form into one string.
- **Risks:** Shell-form join is whitespace-based and intentionally loses original tokenization nuances beyond what parser already provided.
- **Study notes:** Tiny but central to command-form behavior; `attributes["json"]` is the key switch.

