# Research: sources/desktop/glib/gobject/gobject-autocleanups.h

Source group: `group-009899-1fb073977a71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/gobject/glib-mkenums.in`
- **Purpose:** Python implementation of `glib-mkenums`, generating enum/flags-related C code from headers plus templates.
- **Important symbols/configuration:** `parse_entries()`, `process_file()`, template stanzas (`fhead/fprod/ftail/eprod/vhead/vprod/vtail`), substitution tokens like `@EnumName@`, `@VALUENAME@`, `@valuenum@`, CLI options (`--template`, `--fhead`, `--output`, `--identifier-prefix`, `--symbol-prefix`), response-file support (`@rspfile`).
- **Dependencies:** Python stdlib (`argparse`, `re`, `io`, `tempfile`, `codecs`, etc.), filesystem I/O, C-header text conventions and inline `/*<...>*/` directives.
- **Integration role:** Build-time codegen tool used by GLib/GObject and downstream projects to produce `*_get_type()`-adjacent enum metadata code in a template-driven way.
- **Risks:** Uses `eval(num, {}, c_namespace)` for `@valuenum@` evaluation (input must be trusted); heavy regex parsing is fragile for unusual C syntax; many globals make behavior stateful; possible regex typo `re.match(r's*\#', line)` may mis-handle preprocessor lines.
- **Study notes:** Trace lifecycle as `read template -> parse enums -> infer prefix/flags -> substitute tokens -> atomic output rename`; focus on `/*< private/public/skip/prefix/flags/since >*/` semantics and compatibility ordering hacks for CLI/template concatenation.

### FILE: `sources/desktop/glib/gobject/glib-types.h`
- **Purpose:** Public GObject header declaring boxed/fundamental GLib-related `GType` access macros and function prototypes.
- **Important symbols/configuration:** Macros `G_TYPE_*` (e.g., `G_TYPE_STRV`, `G_TYPE_VARIANT_TYPE`, `G_TYPE_HMAC`), declarations `g_*_get_type()`, availability/deprecation annotations (`GOBJECT_AVAILABLE_IN_*`, `GOBJECT_DEPRECATED_FOR`), include guard restricting direct include.
- **Dependencies:** `glib.h`, `gobject/gobject-visibility.h`, `GType` API, symbol visibility/version macros.
- **Integration role:** Central type-registration surface connecting non-GObject GLib structs (boxed/reference-like) into runtime type system, properties, and introspection.
- **Risks:** ABI/API stability sensitive; mismatched version annotations can break consumers; macro/prototype drift would cause compile/link failures.
- **Study notes:** Use this file as authoritative map of which GLib data structures are exposed as GTypes and since which version.

### FILE: `sources/desktop/glib/gobject/gmarshal.c`
- **Purpose:** Implements standard `GClosure` marshallers for common signal signatures (both `GValue[]` and `va_list` variants).
- **Important symbols/configuration:** `g_cclosure_marshal_*` and `*v` pairs; `G_CCLOSURE_SWAP_DATA` handling; `g_marshal_value_peek_*` macros (debug-safe API vs fast direct `GValue` field access in non-debug); static-scope handling via `G_SIGNAL_TYPE_STATIC_SCOPE`; reference/copy ownership for OBJECT/BOXED/PARAM/VARIANT/STRING.
- **Dependencies:** Core GObject internals (`gobject.h`, `gvaluetypes.h`, `gboxed.h`, `genums.h`), GLib memory/refcount APIs (`g_object_ref/unref`, `g_boxed_copy/free`, `g_variant_ref_sink/unref`, `g_strdup/g_free`).
- **Integration role:** Runtime bridge from generic signal emission machinery to typed C callbacks, ensuring argument extraction, ownership rules, and return-value setting.
- **Risks:** Non-debug direct `GValue` data access depends on internal layout contract; manual signature proliferation is error-prone; subtle lifetime bugs if static-scope checks or ref/unref symmetry diverge.
- **Study notes:** Compare each `FOO` marshaller with `FOOv` twin to learn ABI promotion rules (`char->int`, `float->double`) and transfer semantics.

### FILE: `sources/desktop/glib/gobject/gmarshal.h`
- **Purpose:** Public declarations for standard C closure marshaller entry points implemented in `gmarshal.c`.
- **Important symbols/configuration:** Function prototypes for all `g_cclosure_marshal_*` and `*v`; backward-compat aliases (`g_cclosure_marshal_BOOL__FLAGS`, `g_cclosure_marshal_BOOL__BOXED_BOXED`).
- **Dependencies:** GObject core types (`GClosure`, `GValue`, `GType`, `va_list`), visibility/version macros.
- **Integration role:** Compile-time contract for signal code paths and for users registering predefined marshallers instead of custom generated ones.
- **Risks:** Header/implementation mismatch would be catastrophic; alias preservation is important for old callers.
- **Study notes:** Read alongside `gmarshal.c` to map naming convention `RET__ARG1_ARG2` to callback prototypes and ownership behavior.

### FILE: `sources/desktop/glib/gobject/gobject-autocleanups.h`
- **Purpose:** Defines `g_autoptr`/auto-cleanup helpers for key GObject types.
- **Important symbols/configuration:** `G_DEFINE_AUTOPTR_CLEANUP_FUNC` for `GClosure`, `GObject`, `GParamSpec`, etc.; `G_DEFINE_AUTO_CLEANUP_CLEAR_FUNC(GValue, g_value_unset)`; disabled under `__GI_SCANNER__`.
- **Dependencies:** GLib cleanup-macro infrastructure plus referenced unref/unset functions.
- **Integration role:** Improves ergonomics and leak-safety in modern C code using GCC/clang cleanup attributes.
- **Risks:** Wrong cleanup function choice would create double-free or leaks; GI scanner exclusion means introspection tooling sees different preprocessor view.
- **Study notes:** Use as canonical list of supported autoptr GObject types when writing new RAII-style C in this codebase.

### FILE: `sources/desktop/glib/gobject/gobject-query.c`
- **Purpose:** CLI utility to inspect GType system topology (`tree` and `froots` outputs).
- **Important symbols/configuration:** Globals `root`, `recursion`, `indent_inc`, `spacing` (declared but effectively unused in output), Unicode tree glyph macros (`├`, `│`, `└`), `show_nodes()` recursion over `g_type_children()`, options `-r/-n/-i/-b/-s`.
- **Dependencies:** `<glib-object.h>`, GLib printing and type APIs (`g_type_name`, `g_type_children`, `g_type_from_name`, `g_log_set_always_fatal`), libc arg parsing.
- **Integration role:** Developer/debugging introspection tool for runtime type hierarchy rather than core library logic.
- **Risks:** `-i` handling appears flawed (repeated `strcpy` overwrites; does not build repeated indent); `spacing` is parsed but not applied; output glyphs may render poorly on non-UTF-8 terminals.
- **Study notes:** Good entry point for understanding fundamental vs derived GTypes and how GLib traverses type hierarchy at runtime.

