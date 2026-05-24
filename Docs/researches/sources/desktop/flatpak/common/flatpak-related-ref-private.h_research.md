# Research: sources/desktop/flatpak/common/flatpak-related-ref-private.h

Source group: `group-009659-610182a0f392`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/common/flatpak-progress.c`
- **Purpose:** Implements `FlatpakProgress` (GObject) and helper main-context wiring to translate OSTree async progress + extra-data download state into user-facing status/progress callbacks.
- **Important symbols/config:**
  - `FlatpakProgress` fields track OSTree counters, extra-data counters, flags, and `update_interval` (`FLATPAK_DEFAULT_UPDATE_INTERVAL_MS`).
  - `update_status_progress_and_estimating()` is the core heuristic: metadata phase (~0–5%), download (~to 97%), writes (+3%), speed suffix, clamp to 100.
  - `flatpak_progress_issue_ostree_progress()` / `...revoke_...()` bridge state to/from `OstreeAsyncProgress`.
  - `FlatpakMainContext` helpers (`init/wait/finish`) create/push thread-default context and drain pending callbacks on finish.
- **Dependencies:** GLib/GObject, i18n strings, OSTree async progress property API.
- **Integration role:** Central progress reporter used by pull/install/update paths; emits callback updates for UI/CLI progress.
- **Risks:**
  - Progress is heuristic and can stall/jump with partial metadata knowledge.
  - Main-context ownership/lifetime is delicate; missing `finish` would leak progress objects/context.
  - Callback is called from progress updates; reentrancy/thread assumptions must match caller behavior.
- **Study notes:** Good file to understand Flatpak’s UX-oriented progress synthesis vs raw OSTree counters.

### `sources/desktop/flatpak/common/flatpak-prune-private.h`
- **Purpose:** Private declaration for `flatpak_repo_prune()`.
- **Important symbols/config:** `flatpak_repo_prune(repo, depth, dry_run, ...)` returns object counts and reclaimed size.
- **Dependencies:** `OstreeRepo`, `GCancellable`, `GError`.
- **Integration role:** Internal entry point for Flatpak’s custom pruning implementation.
- **Risks:** Header-only; ABI/signature changes ripple into prune callers.
- **Study notes:** Pair with `flatpak-prune.c` for behavior.

### `sources/desktop/flatpak/common/flatpak-prune.c`
- **Purpose:** High-performance custom prune for archive-mode OSTree repos, with two-phase lock strategy and reachable-object caching.
- **Important symbols/config:**
  - Locking: `get_repo_lock()` + `do_repo_lock()` (OFD lock preferred, `flock()` fallback).
  - Reachability cache: `xa.reachable` saved in `objects/xx/...commitmeta2`.
  - Compact object set: `FlatpakOstreeObjectName` (32-byte checksum + 1-byte type) and chunked `FlatpakOstreeObjectNameBag`.
  - Traversal: `traverse_reachable_refs_unlocked()` and `ostree_repo_traverse_commit_union()`.
  - Pruning: `prune_unreachable_loose_objects*()` scans `objects/00..ff` loose objects.
- **Dependencies:** OSTree repo APIs, libglnx dir iteration/open helpers, variant helpers.
- **Integration role:** Replaces/augments upstream `ostree_repo_prune()` for large Flatpak repos (archive mode), then calls OSTree static-delta prune.
- **Risks:**
  - **Likely bug:** `_ostree_object_name_equal()` builds both refs from `a` (not `b`), making equality incorrect for that helper hashtable.
  - Cache correctness depends on commit completeness checks; partial commits intentionally skip cache writes.
  - Lock-gap between shared and exclusive phases can overestimate reachable objects (safe but less effective pruning).
- **Study notes:** Strong example of scaling for millions of objects and minimizing exclusive-lock hold time.

### `sources/desktop/flatpak/common/flatpak-ref-utils-private.h`
- **Purpose:** Private API surface for ref/id parsing, validation, decomposition, matching, and ref construction.
- **Important symbols/config:**
  - Validators: `flatpak_is_valid_name/branch/arch`.
  - `FlatpakDecomposed` constructors/accessors/comparators/hash.
  - Partial-ref parsing: `flatpak_split_partial_ref_arg*`.
  - Builders: `flatpak_build_{app,runtime,untyped}_ref`.
- **Dependencies:** Flatpak common types, public `flatpak-ref.h`.
- **Integration role:** Core utility contract used by ref-related model objects and repo/query code.
- **Risks:** Very broad internal contract; subtle semantic changes can break parsing/matching behavior widely.
- **Study notes:** This header maps most canonical ref string operations in one place.

### `sources/desktop/flatpak/common/flatpak-ref-utils.c`
- **Purpose:** Implements ref/name/arch/branch validation and the `FlatpakDecomposed` lightweight parsed-ref representation.
- **Important symbols/config:**
  - Validation rules:
    - App ID: min 3 segments (`>=2` dots), restricted chars; `-` only in last segment.
    - Arch: alnum + `_`.
    - Branch: alnum + `_-.`, not starting with `.`.
  - `FlatpakDecomposed` stores one backing string + offsets (`uint16`) for fast component access without repeated splits.
  - Fuzzy matching via case-insensitive substring and Levenshtein distance (`<=2`).
  - Subref logic (`.Locale`, `.Debug`, `.Sources`) and parent/subref matching with dash→underscore normalization.
- **Dependencies:** GLib, OSTree (`ostree_validate_collection_id`), flatpak error and utility helpers.
- **Integration role:** Canonical parser/validator used by `FlatpakRef`, `FlatpakRemoteRef`, CLI/API ref handling, remote summary matching.
- **Risks:**
  - Offset storage capped at `0xffff`; very long refs rejected.
  - Validation strictness is policy-sensitive; changes can alter accepted ecosystem refs.
- **Study notes:** Key file for understanding Flatpak ref grammar and normalization behavior.

### `sources/desktop/flatpak/common/flatpak-ref.c`
- **Purpose:** Implements public immutable `FlatpakRef` GObject model (name/arch/branch/commit/kind/collection-id).
- **Important symbols/config:**
  - Construct-only properties for ref parts.
  - `value_dup_ref_part()` tolerates property values containing slash suffixes by truncating at first `/`.
  - `flatpak_ref_format_ref()` and `flatpak_ref_format_ref_cached()` for serialization (cached version uses atomic CAS).
  - `flatpak_ref_parse()` delegates to `FlatpakDecomposed`.
- **Dependencies:** GObject, ref utils, enum types.
- **Integration role:** Base ref data model inherited by related/remote ref types and exposed in public API.
- **Risks:** Cached string lifecycle is manual atomic pointer management; safe here but sensitive to finalize order/threading assumptions.
- **Study notes:** Good reference for Flatpak’s object model style (immutable construct-only + cached derived value).

### `sources/desktop/flatpak/common/flatpak-ref.h`
- **Purpose:** Public API/type declaration for `FlatpakRef`.
- **Important symbols/config:** `FlatpakRefKind` enum, getters, `flatpak_ref_parse()`, `flatpak_ref_format_ref[_cached]()`.
- **Dependencies:** GLib/GObject public headers.
- **Integration role:** Stable API boundary for clients consuming ref metadata.
- **Risks:** Public header changes are API/ABI-impacting.
- **Study notes:** Pair with `flatpak-ref.c` for semantics.

### `sources/desktop/flatpak/common/flatpak-related-ref-private.h`
- **Purpose:** Private constructor declaration for `FlatpakRelatedRef`.
- **Important symbols/config:** `flatpak_related_ref_new(full_ref, commit, subpaths, download, delete)`.
- **Dependencies:** Public related-ref header + internal dir types.
- **Integration role:** Internal factory used when generating related refs from metadata/installation logic.
- **Risks:** Constructor expects canonical full ref shape.
- **Study notes:** Minimal shim; behavior is in `.c`.

### `sources/desktop/flatpak/common/flatpak-related-ref.c`
- **Purpose:** Implements `FlatpakRelatedRef` subclass of `FlatpakRef` with extra policy flags and optional subpaths.
- **Important symbols/config:**
  - Properties: `should-download`, `should-delete`, `should-autoprune`, `subpaths`.
  - `flatpak_related_ref_new()` splits `full_ref` into `kind/name/arch/branch`; normalizes empty subpath array to `NULL`.
- **Dependencies:** Flatpak ref base class, GLib string utilities.
- **Integration role:** Represents extension/auxiliary refs associated with a main app/runtime for install/remove/prune decisions.
- **Risks:** Constructor does no explicit component-count validation before indexing `parts[1..3]`; malformed `full_ref` can cause undefined behavior.
- **Study notes:** Small but important for extension lifecycle semantics.

### `sources/desktop/flatpak/common/flatpak-related-ref.h`
- **Purpose:** Public API/type declaration for `FlatpakRelatedRef`.
- **Important symbols/config:** Getters for subpaths and policy booleans.
- **Dependencies:** `flatpak-ref.h`, GIO.
- **Integration role:** Exposes related-ref metadata to consumers/UI.
- **Risks:** Public API stability constraints.
- **Study notes:** Public surface is intentionally narrow; creation is internal/private.

### `sources/desktop/flatpak/common/flatpak-remote-private.h`
- **Purpose:** Private API for creating/committing `FlatpakRemote` against a `FlatpakDir`.
- **Important symbols/config:** `flatpak_remote_new_with_dir()`, `flatpak_remote_commit()`, `flatpak_remote_commit_filter()`.
- **Dependencies:** Public remote API, dir internals, OSTree.
- **Integration role:** Bridge between editable object state and persisted repo config.
- **Risks:** Commit paths must enforce config invariants (see `.c`).
- **Study notes:** Read with `flatpak-remote.c`.

### `sources/desktop/flatpak/common/flatpak-remote-ref-private.h`
- **Purpose:** Private constructor declaration for `FlatpakRemoteRef`.
- **Important symbols/config:** `flatpak_remote_ref_new(decomposed, commit, remote_name, collection_id, remote_state)`.
- **Dependencies:** public remote-ref and dir internals.
- **Integration role:** Internal creation of remote ref models from summary/state data.
- **Risks:** Depends on `FlatpakRemoteState` data availability/consistency.
- **Study notes:** Behavior implemented in `.c`.

### `sources/desktop/flatpak/common/flatpak-remote-ref.c`
- **Purpose:** Implements `FlatpakRemoteRef` (subclass of `FlatpakRef`) containing remote-origin metadata (sizes, metadata bytes, EOL fields).
- **Important symbols/config:**
  - Properties: `remote-name`, `installed-size`, `download-size`, `metadata`, `end-of-life`, `end-of-life-rebase`.
  - Constructor loads size/metadata from `FlatpakRemoteState` and sparse cache keys (`eol`, `eolr`).
- **Dependencies:** Base ref model, repo-utils sparse cache key constants, variant helpers.
- **Integration role:** Object returned/listed for refs available from remotes (used by query/UI/install decisions).
- **Risks:**
  - **Likely bug:** In `get_property`, `PROP_DOWNLOAD_SIZE` returns `installed_size` instead of `download_size`.
  - Metadata ownership uses `GBytes`; callers must treat as immutable shared buffer.
- **Study notes:** Constructor is a key path where summary/sparse-cache data becomes API-visible fields.

### `sources/desktop/flatpak/common/flatpak-remote-ref.h`
- **Purpose:** Public API/type declaration for `FlatpakRemoteRef`.
- **Important symbols/config:** Getters for remote name, sizes, metadata, EOL and rebase target.
- **Dependencies:** GIO, `flatpak-ref.h`.
- **Integration role:** Public read-only view of remote ref metadata.
- **Risks:** Public ABI/API constraints.
- **Study notes:** Keep in mind getters reflect values loaded at object creation time.

### `sources/desktop/flatpak/common/flatpak-remote.c`
- **Purpose:** Implements editable `FlatpakRemote` object and persistence to OSTree remote config.
- **Important symbols/config:**
  - Local override fields + `_set` bitflags track pending changes before commit.
  - Config keys include URL, collection ID, title/filter/comment/description/homepage/icon, default branch, main ref, booleans (`xa.*`), priority.
  - `flatpak_remote_new_from_file()` parses `.flatpakrepo` bytes via `flatpak_parse_repofile()`.
  - `flatpak_remote_commit()` validates remote name/URL/type and writes config (`flatpak_dir_modify_remote()`), enforcing collection-ID + GPG verification rule.
  - `flatpak_remote_commit_filter()` updates only `xa.filter` when changed.
- **Dependencies:** FlatpakDir internals, OSTree repo config APIs, keyfile parsing, repo utils.
- **Integration role:** Main mutation layer for remote configuration used by installation APIs and tools.
- **Risks:**
  - Many setter/getter paths; missing `_set` handling would silently ignore updates.
  - Dynamic remotes (`USB/LAN`) are intentionally non-committable.
  - Behavior depends on repo availability (`priv->dir` may be `NULL`).
- **Study notes:** Good file for understanding staged local object edits vs persisted repo config.

### `sources/desktop/flatpak/common/flatpak-remote.h`
- **Purpose:** Public API/type declaration for `FlatpakRemote`.
- **Important symbols/config:** `FlatpakRemoteType` enum; constructors; many getters/setters; remote type accessor.
- **Dependencies:** GIO and `flatpak-remote-ref.h`.
- **Integration role:** Primary public interface for remote discovery/configuration.
- **Risks:** Large API surface; backward compatibility pressure.
- **Study notes:** API models “edit then commit” workflow.

### `sources/desktop/flatpak/common/flatpak-repo-utils-private.h`
- **Purpose:** Central private declarations/constants for repository-level operations (summary, metadata keys, update/pull/bundle helpers, transaction helpers).
- **Important symbols/config:**
  - Key constants for `.flatpakref` / `.flatpakrepo` fields and sparse cache keys (`eol`, `eolr`, token type, extra-data size).
  - Summary index variant format macro: `FLATPAK_SUMMARY_INDEX_GVARIANT_STRING`.
  - Repo config mutators (`flatpak_repo_set_*`), summary load/diff, update flow, ref lookup helpers, bundle parsing/pull, mutable-tree helpers.
  - Transaction RAII wrappers (`FlatpakRepoTransaction` cleanup aborts if not committed).
  - `flatpak_ostree_progress_finish()` cleanup helper for `OstreeAsyncProgress`.
- **Dependencies:** OSTree, libglnx, ref/variant private utilities.
- **Integration role:** Shared internal toolbox used across remote/update/install/export/prune code paths.
- **Risks:** Private “god header” with wide coupling; changes can cascade broadly.
- **Study notes:** Useful map of internal repo capabilities and canonical key names used across the codebase.

