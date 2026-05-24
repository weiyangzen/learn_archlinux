# Research: sources/virtualization-containers/moby/api/types/events/events.go

Source group: `group-032330-c999d6eba36e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/api/types/events/events.go`

**Purpose**
Defines core event data types for Moby/Docker API payloads: event categories (`Type`), event verbs (`Action`), event source metadata (`Actor`), and full event envelope (`Message`).

**Important symbols / configuration**
- `type Type string`: string enum-like event domains.
- `const ...EventType`: known domains (`container`, `image`, `network`, `service`, etc.).
- `type Action string`: string enum-like event actions.
- Large action constant set: lifecycle (`create/start/stop/die/destroy`), image ops (`pull/push/tag`), network (`connect/disconnect`), mounts, etc.
- Backward-compatibility prefixes:
  - `ActionExecCreate`, `ActionExecStart` intended as prefixes for action strings that may append command text.
  - `ActionHealthStatus` prefix plus specific values (`health_status: running|healthy|unhealthy`).
- `Actor`:
  - `ID string`
  - `Attributes map[string]string` (labels/properties emitted with event source).
- `Message`:
  - `Type`, `Action`, `Actor`
  - `Scope` (`json:"scope,omitempty"`) for local vs swarm scope
  - `Time`, `TimeNano` (`omitempty`)

**Dependencies**
- No imports; only built-in types and JSON struct tags.
- Consumer code must agree on exact string constants for filtering/parsing.

**Integration role**
- Canonical schema layer for event production and consumption across daemon/client/API boundaries.
- Supports event stream filtering by `Type` and `Action`.
- Encodes legacy-compatible action formats so older clients/filters still work.

**Risks / edge cases**
- Stringly-typed protocol: no compile-time validation for unknown/misspelled runtime values.
- Prefix-based/free-form actions (`exec_*`, `health_status`) are intentionally non-ideal and can complicate strict parsers.
- Potential ambiguity if consumers assume `Action` is always a fixed token.
- Comment inconsistency: `ActionExecStart` comment says “prefix used for exec_create events” (likely typo), which can mislead readers.

**Study notes**
- Treat `ActionExecCreate`/`ActionExecStart` and `ActionHealthStatus` as prefix families, not strict single-value enums.
- For robust consumers, parse with exact-match first, then prefix handling.
- `Scope`, `Time`, and `TimeNano` are optional in JSON; consumers should handle missing values.

