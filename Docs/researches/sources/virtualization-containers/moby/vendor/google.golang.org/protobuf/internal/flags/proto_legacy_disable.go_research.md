# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go

Source group: `group-034496-fafa4e210300`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/flags/flags.go`

**Purpose**
- Defines public internal feature flags for protobuf runtime behavior, with values determined at build time.
- Centralizes compatibility toggles so other protobuf internal packages can branch on one stable API.

**Important symbols / configuration**
- `const ProtoLegacy = protoLegacy`
  - Exposes whether legacy protobuf behaviors are enabled.
  - Backed by build-tag-selected constant from sibling files.
- `const LazyUnmarshalExtensions = ProtoLegacy`
  - Currently tied directly to `ProtoLegacy`; no independent toggle.

**Dependencies**
- Depends on package-local symbol `protoLegacy` (provided by one of the build-tag files).
- No external imports.

**Integration role**
- Acts as the switchboard for legacy-mode behavior across vendored `google.golang.org/protobuf/internal/...` code.
- Build-time tag `protolegacy` controls runtime compatibility behavior without code changes.

**Risks**
- `LazyUnmarshalExtensions` being hard-coupled to `ProtoLegacy` means you cannot enable lazy extension unmarshaling independently.
- Legacy mode explicitly has weak compatibility guarantees (per comment), so enabling it can introduce surprising behavior drift across upgrades.

**Study notes**
- To trace impact, grep for `flags.ProtoLegacy` and `flags.LazyUnmarshalExtensions` usage in vendored protobuf internals.
- Confirm build pipeline/tag usage (`-tags protolegacy`) if legacy behavior appears unexpectedly enabled/disabled.

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go`

**Purpose**
- Defines default value of `protoLegacy` when `protolegacy` build tag is **not** set.

**Important symbols / configuration**
- Build constraints:
  - `//go:build !protolegacy`
  - `// +build !protolegacy`
- `const protoLegacy = false`

**Dependencies**
- No imports; selected by Go build tag resolution.

**Integration role**
- Provides the normal/default branch of flag selection, making legacy features off unless explicitly requested.

**Risks**
- If tooling mishandles build tags, wrong file may be selected, silently changing compatibility behavior.
- Dual build-tag syntax exists for old/new Go compatibility; accidental edits can break cross-version builds.

**Study notes**
- This is the expected path for most production builds; verify this is compiled in when auditing default behavior.

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_enable.go`

**Purpose**
- Defines `protoLegacy` as enabled when explicitly building with `protolegacy` tag.

**Important symbols / configuration**
- Build constraints:
  - `//go:build protolegacy`
  - `// +build protolegacy`
- `const protoLegacy = true`

**Dependencies**
- No imports; activated purely by build tags.

**Integration role**
- Opt-in compatibility mode for old proto behaviors; flips `ProtoLegacy` and therefore `LazyUnmarshalExtensions` in `flags.go`.

**Risks**
- Enabling this globally can affect parsing/compat behavior in subtle ways across all protobuf consumers in this build.
- Because this is vendored code, local build-tag decisions may diverge from upstream expectations and complicate debugging.

**Study notes**
- Check CI/release scripts for `-tags protolegacy`; this file should only be in effect for intentional legacy compatibility builds.

