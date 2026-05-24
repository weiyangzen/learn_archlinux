# Research: sources/virtualization-containers/podman/pkg/namespaces/namespaces.go

Source group: `group-034762-b16d2bf249d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/namespaces/namespaces.go`

### Purpose
Defines lightweight string-based namespace mode types for Podman (`UsernsMode`, `NetworkMode`) plus parsing/validation helpers. It centralizes how mode strings like `host`, `container:<id>`, `ns:<path>`, `keep-id:uid=...` are interpreted.

### Important Symbols / Configuration
- Constants for canonical mode tokens: `bridge`, `container`, `default`, `host`, `none`, `ns`, `pod`, `private`, `shareable`, `pasta`.
- `KeepIDUserNsOptions`:
  - Optional pointers: `UID`, `GID`, `MaxSize` (`*uint32`) so unset vs zero can be distinguished.
- `UsernsMode` methods:
  - Classification: `IsHost`, `IsKeepID`, `IsNoMap`, `IsAuto`, `IsDefaultValue`, `IsPrivate`, `IsNS`, `IsContainer`.
  - Accessors: `NS()`, `Container()`.
  - Validation: `Valid()` allows `""`, `private`, `host`, `keep-id`, `ns`, `auto`, `nomap`, and `container:<non-empty>`.
  - Parsing: `GetKeepIDOptions()` parses `keep-id[:uid=..,gid=..,size=..]`, rejects unknown/invalid options.
- `NetworkMode` methods:
  - Classification: `IsNone`, `IsHost`, `IsDefault`, `IsPrivate`, `IsContainer`, `IsBridge`, `IsPasta`, `IsNS`, `IsPod`, `IsUserDefined`.
  - Accessors: `Container()`, `NS()`, `UserDefined()`.

### Dependencies
- Standard library only:
  - `strings` for tokenization/prefix checks (`Cut`, `Split`, `HasPrefix`, `SplitSeq`).
  - `strconv` for numeric parse in keep-id options.
  - `fmt` for parse/validation errors.

### Integration Role
- Acts as a shared semantic layer between CLI/config input and lower-level runtime setup.
- Upstream callers can:
  - Validate user input early (`Valid()`),
  - Branch runtime behavior by mode predicates,
  - Extract concrete identifiers/paths/options for namespace wiring.
- Keeps mode grammar encoded in one place, reducing duplicated string logic across Podman components.

### Risks / Edge Cases
- `NetworkMode.IsNS()` checks `HasPrefix(string(n), nsType)` (`"ns"`) rather than `"ns:"`; values beginning with `ns` (without colon) may be misclassified.
- `UsernsMode.Valid()` checks only base token for `keep-id`/`auto`; malformed option payloads may pass `Valid()` and fail later in deeper parsing.
- `GetKeepIDOptions()` does not prevent duplicate keys; last one wins silently.
- `IsPrivate()` is broad (`!host && !container`) for both types, so special modes (`none`, `ns:*`, `pasta`, etc.) are treated as “private” in that predicate.
- `shareableType` constant is declared but unused in this file, suggesting either external use or dead constant drift.

### Study Notes
- Treat these types as string DSL wrappers, not enums; callers must understand when to use `Valid()` vs detailed parsers (`GetKeepIDOptions()`).
- Pointer fields in `KeepIDUserNsOptions` are meaningful for “option explicitly provided” semantics.
- Compare this file with call sites that consume `IsPrivate()` and `IsNS()` to verify assumptions and potential misclassification impact.

