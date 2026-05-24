# Research: sources/base-system/util-linux/libfdisk/src/libfdisk.h.in

Source group: `group-009253-d83d7812573d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/libfdisk/src/gpt.c`
- **Purpose:** Full GPT backend for libfdisk: probe/read, validate, create, modify partitions, recompute CRCs, and write primary/backup headers + entry arrays + PMBR.
- **Important symbols/config:** `struct gpt_header`, `struct gpt_entry`, `struct fdisk_gpt_label`; GPT constants (`GPT_HEADER_SIGNATURE`, revisions, `GPT_NPARTITIONS`); attribute bits (`GPT_ATTRBIT_*`); exported controls `fdisk_gpt_set_npartitions()`, `fdisk_gpt_*attrs()`, `fdisk_gpt_disable_relocation()`, `fdisk_gpt_enable_minimize()`.
- **Dependencies:** libuuid (`uuid_parse`, `uuid_generate_random`), libfdisk core (`fdisk_context`, Ask API, label ops), CRC helper (`ul_crc32_exclude_offset`), endian/bit helpers, IO wrappers, UTF conversion.
- **Integration role:** Registers `gpt_operations` (probe/write/verify/create/get/set/add/del/reorder/etc.) and GPT fields/types; serves as label-driver implementation used by generic APIs in `label.c`/`partition.c`.
- **Risks:** Very stateful dual-header logic (primary vs backup) and sector math are error-prone; many `uint64_t` arithmetic paths depend on strict bounds checks; attribute-string parser accepts multiple formats and can reject subtle malformed input; recovery paths auto-mark label changed (may surprise callers if probing only).
- **Study notes:** Track lifecycle in this order: `gpt_probe_label()` → mutation (`gpt_set_partition`/`gpt_add_partition`/attrs) → `gpt_recompute_crc()` → `gpt_write_disklabel()` write order mandated by UEFI. Good entry points: `gpt_read_header`, `gpt_verify_disklabel`, `gpt_add_partition`.

### FILE: `sources/base-system/util-linux/libfdisk/src/init.c`
- **Purpose:** One-time debug subsystem initialization for libfdisk.
- **Important symbols/config:** `UL_DEBUG_DEFINE_MASK(libfdisk)`, mask-name table (`ask`, `label`, `gpt`, etc.), `fdisk_init_debug(int mask)`.
- **Dependencies:** util-linux debug macros (`__UL_INIT_DEBUG_FROM_ENV`, `DBG`, `ON_DBG`) and version query (`fdisk_get_library_version`).
- **Integration role:** Central switch for runtime diagnostics across all libfdisk modules via `LIBFDISK_DEBUG` env or explicit mask.
- **Risks:** Global one-shot behavior (`if (libfdisk_debug_mask) return`) means late calls cannot reconfigure logging.
- **Study notes:** Useful when tracing GPT/script flows; enable `LIBFDISK_DEBUG=gpt,cxt,label` for focused investigation.

### FILE: `sources/base-system/util-linux/libfdisk/src/item.c`
- **Purpose:** Implements `fdisk_labelitem` object lifecycle and typed accessors for label metadata (disk-level items, not per-partition).
- **Important symbols/config:** `fdisk_new/ref/reset/unref_labelitem`, getters for name/id/u64/string, type checks (`'j'` number, `'s'` string).
- **Dependencies:** `fdiskP.h`, libc allocation/assertions.
- **Integration role:** Used by label drivers (`gpt_get_disklabel_item` etc.) and front-end listing (`fdisk_list_disklabel` in `label.c`).
- **Risks:** Caller must respect ownership of `data.str`; reset/unref frees string fields based on `type`.
- **Study notes:** Pattern is: allocate once, reuse via `fdisk_reset_labelitem()` in loops, then unref.

### FILE: `sources/base-system/util-linux/libfdisk/src/iter.c`
- **Purpose:** Minimal generic iterator object for forward/backward traversal over libfdisk tables/lists.
- **Important symbols/config:** `fdisk_new_iter`, `fdisk_free_iter`, `fdisk_reset_iter`, `fdisk_iter_get_direction`; direction enum values.
- **Dependencies:** libc + `fdiskP.h`.
- **Integration role:** Shared traversal primitive used by table/script/partition routines.
- **Risks:** No refcounting; intended for local short-lived usage only.
- **Study notes:** Reset before reuse to avoid stale traversal state.

### FILE: `sources/base-system/util-linux/libfdisk/src/label.c`
- **Purpose:** Label-agnostic orchestration layer: probing labels, dispatching label ops, listing/locating label metadata, generic setters/getters, changed/disabled flags.
- **Important symbols/config:** `fdisk_probe_labels`, `fdisk_write_disklabel`, `fdisk_verify_disklabel`, `fdisk_create_disklabel`, `fdisk_get_disklabel_item`, `fdisk_reorder_partitions`, label flag helpers.
- **Dependencies:** Active label driver vtable (`lb->op->...`), wipe subsystem, context geometry/device-property helpers.
- **Integration role:** Main facade between external API and concrete drivers (GPT/DOS/SUN/SGI/BSD).
- **Risks:** Behavior depends heavily on active label and `op` availability; caller-visible semantics vary by driver capabilities (`-ENOSYS` paths).
- **Study notes:** To understand any public operation, check here first, then follow into the specific label driver implementation.

### FILE: `sources/base-system/util-linux/libfdisk/src/libfdisk.h.in`
- **Purpose:** Public API contract for libfdisk (types, enums, constants, function prototypes, version macros).
- **Important symbols/config:** `struct fdisk_context` API surface, label/field/item enums, GPT flag macros, parser flags, script/ask/table/partition function declarations.
- **Dependencies:** Template macros (`@LIBFDISK_*@`) substituted at build; consumed by applications and bindings.
- **Integration role:** Defines stable ABI/API expected by clients and synchronized with symbol map (`libfdisk.sym`).
- **Risks:** Header/API drift versus symbol exports or implementation can break consumers; some semantics are encoded only in docs/comments.
- **Study notes:** Use with `libfdisk.sym` to verify when functions became ABI-stable and under which symbol version.

### FILE: `sources/base-system/util-linux/libfdisk/src/libfdisk.sym`
- **Purpose:** ELF symbol version script controlling exported ABI symbols and version inheritance blocks.
- **Important symbols/config:** Version nodes `FDISK_2.26` … `FDISK_2_43`; `global:` exported API; `local: *;` hides internals.
- **Dependencies:** Linker symbol-versioning behavior during shared library build.
- **Integration role:** Backward compatibility mechanism without SONAME bumps; gates runtime compatibility of applications.
- **Risks:** Missing symbol entry for a public function yields ABI break; wrong version block can break older binaries.
- **Study notes:** Cross-check newly added APIs (e.g., GPT/script extensions) against this file during release work.

### FILE: `sources/base-system/util-linux/libfdisk/src/partition.c`
- **Purpose:** Label-independent partition object model plus high-level partition operations (get/set/add/delete/resize/wipe, string formatting, optional FS probing).
- **Important symbols/config:** `fdisk_partition` lifecycle (`new/reset/ref/unref`), setters/getters, resize engine (`recount_resize`, `resize_get_*`), `fdisk_partition_to_string`, `fdisk_partition_get_max_size`.
- **Dependencies:** label op dispatch (`op->get_part/set_part/add_part/...`), table/freespace generation, optional `libblkid` probing, wipe subsystem.
- **Integration role:** Core abstraction bridging user templates/scripts and label-specific mutation logic (GPT/DOS drivers).
- **Risks:** Resize logic is complex and topology-sensitive; `fdisk_partition_cmp_partno` uses subtraction on `size_t` into `int` (possible truncation/ordering edge); content probing depends on blkid and valid start/size.
- **Study notes:** For mutation flows, follow: template partition → `fdisk_set_partition`/`fdisk_add_partition` → label driver callback; resize is precomputed here before driver apply.

### FILE: `sources/base-system/util-linux/libfdisk/src/parttype.c`
- **Purpose:** Partition-type abstraction and parser (code-based vs string-based labels, aliases/shortcuts/names/seqnums).
- **Important symbols/config:** `fdisk_parttype` lifecycle, unknown-type creation, lookup APIs, advanced parser `fdisk_label_advparse_parttype()`, flags `FDISK_PARTTYPE_PARSE_*`.
- **Dependencies:** label-provided static type tables and shortcut tables; string helpers.
- **Integration role:** Shared by GPT/DOS/script paths for interpreting type input and presenting canonical type metadata.
- **Risks:** Parsing behavior strongly depends on flag combinations and label type system; unknown-type allocation requires caller unref discipline.
- **Study notes:** For script parsing, this is the critical conversion layer from textual `type=` values to concrete parttype objects.

### FILE: `sources/base-system/util-linux/libfdisk/src/script.c`
- **Purpose:** Script subsystem for dumping/reading/applying partition-table descriptions (sfdisk-like text and JSON output).
- **Important symbols/config:** `struct fdisk_script`, header map (`label`, `label-id`, `first-lba`, etc.), `fdisk_script_read_*`, `fdisk_script_write_file`, `fdisk_apply_script_headers`, `fdisk_apply_script`, device-name suppression flag.
- **Dependencies:** table/partition APIs, label/type parser, size parsing/recounting utilities, JSON writer, quoting/mangling helpers.
- **Integration role:** Non-interactive automation path: serialize current disklayout, edit script, reapply via generic libfdisk operations.
- **Risks:** Parser accepts multiple syntaxes and token rules; sector-size mismatch handling drops some headers by design; JSON input is explicitly unsupported (output only).
- **Study notes:** Apply pipeline is: parse headers/entries → `fdisk_set_script` → create label from headers → optional GPT table-length adjust → apply table entries. This is the key path for reproducible provisioning.

