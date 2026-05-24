# Research: sources/desktop/gtk/gtk/gtksortkeysprivate.h

Source group: `group-010553-79165b344b43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtksnapshot.c`
- **Purpose:** Core implementation of `GtkSnapshot`, GTK’s render-recording builder that converts widget draw operations into a `GskRenderNode` tree.
- **Important symbols/config:** `GtkSnapshotState` (stack frame), per-effect `collect_func`/`clear_func`, dynamic arrays (`gtk_snapshot_states`, `gtk_snapshot_nodes`), transform category guards (`gtk_snapshot_ensure_affine/_translate/_identity`), autopush transform frames.
- **Dependencies:** Heavy coupling to GSK node internals (`gsk_*_node_new*`), Graphene geometry/matrices, GDK color/color-state internals, Pango text node creation, Cairo node drawing context.
- **Integration role:** Used by widget `snapshot` vfuncs; all `push_* / append_* / pop` APIs ultimately collect and optimize render nodes, then finalize via `gtk_snapshot_to_node()`/`to_paintable()`.
- **Risks:** Push/pop discipline is strict (especially 2-pop operations like blend/mask/composite/cross-fade and GL-shader texture pops); transform-category-dependent behavior can silently introduce autopushed transform wrappers; identity-required paths (`copy/paste`, some path ops) are easy to misuse; many ownership handoffs require correct `clear_func`.
- **Study notes:** Good file to learn GTK render pipeline ergonomics: no-op elision (clip/rounded-clip/color-gradient simplifications), node merging (color matrices), stable stack-based composition model, and incremental transform normalization before node creation.

### `sources/desktop/gtk/gtk/gtksnapshot.h`
- **Purpose:** Public `GtkSnapshot` API surface.
- **Important symbols/config:** Type macros, lifecycle (`new`, `free_to_node`, `to_node`, `to_paintable`), effect stack APIs (`push_*`, `pop`, `save/restore`), transform APIs, append primitives (`color`, `texture`, gradients, borders, shadows, layout/path helpers).
- **Dependencies:** Public GTK/GSK/GDK/Graphene/Cairo-facing types; versioning macros (`GDK_AVAILABLE_IN_*`), deprecation for GL shader APIs.
- **Integration role:** Contract consumed by widget authors and higher-level rendering helpers.
- **Risks:** API includes operations requiring paired pops and deprecated GL shader entrypoints; callers must respect version availability and state-machine semantics.
- **Study notes:** Header maps almost 1:1 to major pathways in `gtksnapshot.c`; read together for intended vs actual behavior.

### `sources/desktop/gtk/gtk/gtksnapshotprivate.h`
- **Purpose:** Internal snapshot extensions not exposed in public API.
- **Important symbols/config:** Internal add/push variants (`add_*` with `GdkColor`, `push_repeat2`, displacement/arithmetic/subsurface, collect helpers).
- **Dependencies:** Private headers for subsurfaces, render nodes, gradients, shadow entries.
- **Integration role:** Bridges other GTK internals to lower-level snapshot operations without public ABI expansion.
- **Risks:** Private ABI only; direct use outside GTK internals would be brittle.
- **Study notes:** Shows where GTK prefers internal color/state representations (`GdkColor`) over public convenience wrappers (`GdkRGBA`).

### `sources/desktop/gtk/gtk/gtksorter.c`
- **Purpose:** Base `GtkSorter` implementation and change-notification/key infrastructure.
- **Important symbols/config:** Virtuals `compare`/`get_order`, `GtkSorter::changed` signal, private cached `GtkSortKeys *keys`, fallback key implementation `GtkDefaultSortKeys`.
- **Dependencies:** GObject signaling, `GtkSortKeys` private API, `GtkOrdering`/`GtkSorterOrder` enums.
- **Integration role:** Foundation for concrete sorters and for `GtkSortListModel` optimizations via reusable sort keys.
- **Risks:** Invalid compare return values trigger debug criticals; default compare is a critical fallback (subclass must override); key compatibility semantics are central for avoiding full key rebuilds.
- **Study notes:** Key idea is “sorter can provide precomputed comparable keys”; if not, fallback stores object refs and delegates compare back to sorter.

### `sources/desktop/gtk/gtk/gtksorter.h`
- **Purpose:** Public sorter type and semantics.
- **Important symbols/config:** `GtkSorterOrder`, `GtkSorterChange`, derivable `GtkSorterClass` with `compare` and optional `get_order`, API `gtk_sorter_compare/get_order/changed`.
- **Dependencies:** GObject + GTK enum types.
- **Integration role:** Public contract for all sorting components (`GtkSortListModel`, column sorting flows, custom sorter subclasses).
- **Risks:** Subclass authors must satisfy ordering laws and emit accurate change types for incremental optimization correctness.
- **Study notes:** `get_order` is primarily an optimization hint (`NONE`, `PARTIAL`, `TOTAL`), not just metadata.

### `sources/desktop/gtk/gtk/gtksorterprivate.h`
- **Purpose:** Internal sorter-key hooks.
- **Important symbols/config:** `gtk_sorter_get_keys()`, `gtk_sorter_changed_with_keys()`.
- **Dependencies:** `gtksortkeysprivate.h`.
- **Integration role:** Lets models consume/update optimized key representations tied to sorter state.
- **Risks:** Misreporting key compatibility or key updates can cause stale ordering or unnecessary rebuilds.
- **Study notes:** This is the handshake layer between generic sorter API and high-performance model sorting internals.

### `sources/desktop/gtk/gtk/gtksortkeys.c`
- **Purpose:** Implementation of `GtkSortKeys`, a refcounted strategy object for key storage/comparison/cleanup.
- **Important symbols/config:** Allocation (`gtk_sort_keys_alloc`), ref/unref, key-size/alignment accessors, compatibility checks, optional key-clear support, built-in “all equal” keys (`gtk_sort_keys_new_equal`).
- **Dependencies:** Private `GtkSortKeysClass` callbacks; GLib memory/ref patterns.
- **Integration role:** Used by sorters/models to decouple expensive per-item extraction from repeated compares.
- **Risks:** Manual refcounting and callback discipline; wrong `key_align`/`key_size` can corrupt packed key memory usage downstream.
- **Study notes:** Minimal but critical infrastructure; most behavior is delegated to class callbacks supplied by sorter implementations.

### `sources/desktop/gtk/gtk/gtksortkeysprivate.h`
- **Purpose:** Private key type declarations and inline dispatch helpers.
- **Important symbols/config:** `GtkSortKeys`/`GtkSortKeysClass` layout, `GTK_SORT_KEYS_ALIGN` macro, inline wrappers (`gtk_sort_keys_compare/init_key/clear_key`).
- **Dependencies:** GDK/GTK types and compare function signature.
- **Integration role:** Defines the low-level ABI contract used by sorter internals and `GtkSortListModel`.
- **Risks:** Alignment macro and pointer arithmetic assumptions must match allocation/caller behavior exactly.
- **Study notes:** Read before `gtksortlistmodel.c` to understand packed-key memory layout and compare dispatch.

### `sources/desktop/gtk/gtk/gtksortlistmodel.c`
- **Purpose:** `GtkSortListModel` implementation: a `GListModel` adapter that keeps another model sorted (optionally incrementally), with optional section grouping.
- **Important symbols/config:** `positions` indirection array, packed key buffer (`keys`, `key_size`, `missing_keys`), TimSort integration, incremental tunables (`GTK_SORT_MAX_MERGE_SIZE`, `GTK_SORT_STEP_TIME_US`), composed `real_sorter` (section sorter + item sorter via `GtkMultiSorter`).
- **Dependencies:** `GtkSorter`/`GtkSortKeys` private APIs, `GtkBitset`, `GtkSectionModel`, `GtkTimSort`.
- **Integration role:** Main runtime sorting engine used by GTK list widgets; listens to source-model and sorter changes, emits `items-changed`, supports section boundary queries.
- **Risks:** Complex update path on source `items-changed` (key buffer reallocation + position remap) is sensitive to pointer arithmetic; incremental mode intentionally trades total throughput for responsiveness; section lookup has O(N) fallback while unsorted/in-progress.
- **Study notes:** Stable sort is enforced by pointer-order tie-break in `sort_func`; lazy key materialization (`missing_keys`) amortizes expensive key creation; key compatibility check enables sorter hot-swaps without full remap when possible.

### `sources/desktop/gtk/gtk/gtksortlistmodel.h`
- **Purpose:** Public API for `GtkSortListModel`.
- **Important symbols/config:** Constructor, model/sorter/section-sorter setters/getters, incremental toggle, pending-progress query.
- **Dependencies:** `GListModel`, `GtkSorter`, GObject type system.
- **Integration role:** Public entrypoint for consumers needing sorted list views with optional async-ish incremental sorting.
- **Risks:** Behavior depends heavily on sorter correctness and change signaling; incremental mode can expose temporarily unsorted states to observers.
- **Study notes:** API is small; most complexity is internal and centered on performance/consistency tradeoffs in the `.c` implementation.

