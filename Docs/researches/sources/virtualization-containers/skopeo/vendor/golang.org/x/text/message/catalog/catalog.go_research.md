# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/message/catalog/catalog.go

Source group: `group-037671-6c79551a7fab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/message/catalog/catalog.go`

**Purpose**
Defines the public catalog model and high-level APIs for localized message storage and execution: immutable-style `Catalog` access, mutable `Builder`, options (`Fallback`), and runtime `Context` execution pipeline.

**Important symbols / configuration**
- `type Catalog interface`: core read/execute surface (`Languages`, `Matcher`, `Context`, private `lookup`).
- `NewFromMap(...)`: constructs catalog from per-language `Dictionary` map, parses/normalizes tags, enforces no normalized duplicates, sorts tags, builds matcher.
- `type Dictionary interface { Lookup(key) }`: pluggable key->compiled-message source.
- `type Builder`: mutable catalog authoring (`Set`, `SetString`, `SetMacro`) + lazy matcher rebuild.
- `type Option` + `Fallback(tag)`: controls fallback precedence; fallback tag is placed first in language list when present.
- `String(...)`, `Var(...)`: message composition helpers around `catmsg`.
- `type Context` + `Execute(key)`: lookup + decoder execute; returns `ErrNotFound` if missing.

**Dependencies**
- `golang.org/x/text/internal/catmsg`: compile/decode/render message programs.
- `golang.org/x/text/language`: BCP-47 tags, parent traversal, matcher.
- `golang.org/x/text/internal`: tag sorting helper.
- stdlib `errors`, `fmt`.

**Integration role**
- Acts as façade between message-formatting packages (e.g., printer layer) and low-level compiled message programs.
- Supports both static source (`NewFromMap` dictionaries) and programmatic construction (`Builder`) for translation pipelines.
- Macro store is injected into decoder via `dict{&macros, tag}` so macro expansion resolves at execution time by language.

**Risks / caveats**
- `Builder.set` stores compiled data even if `catmsg.Compile` returns an error (error is returned, but state may still mutate).
- `Languages()` on `catalog` returns internal slice directly; caller mutation could affect internal state.
- Fallback behavior depends on presence of fallback dictionary/tag; TODO notes suggest API not fully finalized.
- Package marked “UNDER CONSTRUCTION”; compatibility risk.

**Study notes**
- Parent-language fallback is central: both catalog and store lookup walk `tag.Parent()` until `language.Und`.
- Understand separation: catalog selects compiled message; renderer substitutes runtime args.
- Macro and variable interpolation are first-class and intended to reduce duplication in plural/gender-heavy strings.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/message/catalog/dict.go`

**Purpose**
Implements thread-safe backing storage and lookup/set mechanics for `Builder`, including language fallback lookup and lazy matcher/language list derivation.

**Important symbols / configuration**
- `type Message = catmsg.Message`: re-export alias for caller convenience.
- `type dict { s *store; tag language.Tag }`: dictionary adapter over `store`.
- `func (c *Builder) set(...)`: compiles message with macro dictionary context, writes into `store`.
- `type store { mutex sync.RWMutex; index map[language.Tag]msgMap }`: concurrent language->key->compiled-data map.
- `func (s *store) lookup(...)`: key lookup with parent tag fallback.
- `Builder.Matcher()`: double-checked lazy matcher cache; invalidated when new language inserted (`c.matcher = nil`).
- `Builder.Languages()/unlockedLanguages()`: snapshot tags, fallback-first ordering, sorted remainder.

**Dependencies**
- `sync` for RW locking.
- `catmsg` for compile and message abstraction.
- `language` for tags, parent traversal, matcher.
- `internal.SortTags` for stable ordering.

**Integration role**
- Provides the mutable in-memory dictionary implementation backing `Builder` and macro resolution.
- Supplies concurrency guarantees for reads/writes during catalog construction and lookup.
- Bridges compilation-time dependencies (`catmsg.Compile` needing macro dictionary) with runtime resolution semantics.

**Risks / caveats**
- Same mutation-on-compile-error issue: entry is written even if compile returns error.
- `Matcher()` invalidation only when adding a new tag map, not when overwriting keys in existing tag (fine for matcher correctness, but worth noting behavior).
- Potential lock contention noted by TODO in sibling file; current design is lock-per-lookup.

**Study notes**
- Fallback-first ordering in `unlockedLanguages` is subtle and affects matcher preference.
- Lookup path and macro lookup use same store mechanics, so macro language fallback mirrors message fallback behavior.
- Good candidate area for performance analysis if localization lookups are hot (RWMutex + parent-chain traversal).

