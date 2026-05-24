# Research: sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/internal/tz.go

Source group: `group-027618-14ee863a4ca7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/internal/tz.go`

**Purpose**
- Defines default timezone handling for TOML “local” temporal types (`local datetime`, `local date`, `local time`) in BurntSushi TOML internals.
- Encodes implementation choice where TOML spec is intentionally ambiguous for timezone-less values.

**Important symbols / configuration**
- `localOffset`: computed once at package init from `time.Now().Zone()` offset seconds.
- `LocalDatetime`: `time.FixedZone("datetime-local", localOffset)`.
- `LocalDate`: `time.FixedZone("date-local", localOffset)`.
- `LocalTime`: `time.FixedZone("time-local", localOffset)`.
- Distinct zone names appear intentional to preserve round-trip formatting/type fidelity.

**Dependencies**
- Standard library only: `time`.
- Cross-file dependency implied by comments: referenced by other internal packages (e.g., `internal/tag`).

**Integration role**
- Acts as shared internal defaults for decoder/encoder behavior when parsing/serializing timezone-less TOML time-like types.
- Vendor location under Buildah means behavior is pinned to this vendored TOML version unless vendor is updated/patches applied.

**Risks / edge cases**
- Offset is captured at process start, not dynamically updated; DST or timezone changes during runtime won’t be reflected.
- Uses offset-only fixed zones, not IANA location zones; historical/future DST rules are not represented.
- Mutable package vars (exported within package scope) can be changed globally before decode; this is flexible but non-thread-scoped and can create hidden coupling/race risk if modified concurrently.
- Internal API status: comments indicate future redesign (e.g., per `Decoder`/`Encoder` timezone config), so upstream behavior may shift.

**Study notes**
- This file documents a practical tradeoff: preserving TOML local-type round-tripping drove the split into three dedicated timezone vars.
- If auditing temporal bugs, check where these vars are read/written and whether app code overrides them.
- For deterministic behavior in long-running services, consider whether startup-offset semantics are acceptable.

