# Research: sources/desktop/glib/glib/gvariant-serialiser.h

Source group: `group-009852-89c1f27bf8b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/gvariant-parser.c`
- **Purpose:** Text-format `GVariant` parser using a two-pass design: parse into an AST, infer/coalesce type patterns, then materialize a typed `GVariant`.
- **Important symbols/config:** `TokenStream`, `SourceRef`, `AST` + `ASTClass`, node parsers (`array_parse`, `tuple_parse`, `dictionary_parse`, etc.), pattern system (`M`, `N`, `S`, `*`), `G_VARIANT_MAX_RECURSION_DEPTH`, parse error domain `G_VARIANT_PARSE_ERROR`.
- **Dependencies:** Core GLib/GVariant internals (`gvariant-core.h`, `gvariant-internal.h`, `gvarianttype.h`), builders, type queries, and varargs creation (`g_variant_new_va`).
- **Integration role:** Implements public parse APIs (`g_variant_parse()`, `g_variant_new_parsed_va()`, `g_variant_new_parsed()`, `g_variant_builder_add_parsed()`), plus developer-facing context formatter `g_variant_parse_error_print_context()`.
- **Key implementation notes:** Rich tokenization (numbers, quoted strings, bytestrings, typedecls, `%` placeholders); detailed byte-offset error reporting; `maybe_wrapper()` optimization avoids deep nested-maybe allocation blowups by constructing serialized bytes directly.
- **Risks/edge cases:** Complex grammar/typing interactions (especially tuple commas and dict-entry vs dict ambiguity); strict offset-based error message format is coupled to context-printer parser; fatal `g_error()` path in `g_variant_new_parsed_va()` makes untrusted input unsafe there by design.
- **Study notes:** Track flow as `parse()` → AST `get_pattern()`/`pattern_coalesce()` → `ast_resolve()` or `ast_get_value(type)`; map each AST node’s pattern and type checks to corresponding parse errors.

## `sources/desktop/glib/glib/gvariant-serialiser.c`
- **Purpose:** Internal serializer/deserializer logic for container `GVariant` types (maybe, array, tuple, variant): child framing, sizing, serialization, byteswapping, and normal-form validation.
- **Important symbols/config:** `GVariantSerialised` invariants (`type_info`, `data`, `size`, `depth`, checked/ordered offsets), per-container handlers (`*_n_children`, `*_get_child`, `*_needed_size`, `*_serialise`, `*_is_normal`), dispatch macros `DISPATCH_FIXED`/`DISPATCH_CASES`.
- **Dependencies:** `gvariant-serialiser.h`, `gvariant-internal.h`, `gvarianttypeinfo` APIs for member metadata/alignment/fixed sizes/type depth.
- **Integration role:** Backend utility layer used by GVariant core for low-level binary layout handling, safety checks, and endian conversions.
- **Key implementation notes:** Variable-sized arrays/tuples use compact little-endian offset tables with minimal-width offsets; incremental offset-order checking via `ordered_offsets_up_to`/`checked_offsets_up_to`; tuple member bounds computed from `GVariantMemberInfo`; variant payload stores `child-bytes + '\0' + type-string`.
- **Risks/edge cases:** Framing math is subtle (alignment padding, offset-table minimality, overflow boundaries); malformed framing returns empty/error-like children instead of immediate hard failure; variant child extraction is linear scan from end; recursion-depth constraints are critical for untrusted data.
- **Study notes:** Read by container type first (fixed vs variable sections), then API dispatch; focus on how “normal form” is enforced (padding zeroes, ordered offsets, valid strings/signatures/object paths).

## `sources/desktop/glib/glib/gvariant-serialiser.h`
- **Purpose:** Internal/public header declaring serialized-form struct and serializer APIs.
- **Important symbols/config:** `GVariantSerialised` fields and semantics (notably offset-check tracking fields), `GVariantSerialisedFiller` callback contract, APIs for child enumeration/extraction, size calculation, serialization, normal-form checks, byteswap, and string/path/signature validators.
- **Dependencies:** `gvarianttypeinfo.h`; GLib availability macros (`GLIB_AVAILABLE_IN_*`) encode API versioning.
- **Integration role:** Interface boundary between GVariant core/container logic and concrete serialization engine.
- **Risks/edge cases:** Callers must uphold struct invariants (alignment, fixed-size consistency, depth bookkeeping); misuse of filler callback or offset-tracking fields can corrupt framing logic.
- **Study notes:** Treat this header as the contract; cross-check every field invariant with `g_variant_serialised_check()` implementation in `gvariant-serialiser.c` when reasoning about correctness.

