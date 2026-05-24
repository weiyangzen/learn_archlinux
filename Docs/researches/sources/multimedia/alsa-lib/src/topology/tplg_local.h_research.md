# Research: sources/multimedia/alsa-lib/src/topology/tplg_local.h

Source group: `group-022908-afa7190179f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-lib/src/topology/Makefile.am`
- **Purpose:** Build `libatopology.la` (ALSA topology parser/builder/decoder sublibrary).
- **Important symbols/config:** `VERSIONED_SYMBOLS` toggles linker version script (`Versions`), `SYMBOLIC_FUNCTIONS` toggles `-Bsymbolic-functions`, `COMPATNUM` drives libtool ABI, `LDFLAGS_NOUNDEFINED` hardens linkage.
- **Dependencies:** Links against `../libasound.la`; includes headers from `$(top_srcdir)/include`.
- **Integration role:** Declares the topology module source set (`parser.c`, `builder.c`, `ctl.c`, etc.) and export discipline used at final link.
- **Risks:** Build-time behavior differs by configure flags; missing/incorrect symbol version script would affect ABI visibility.
- **Study notes:** `EXTRA_DIST = Versions` means symbol policy is part of release artifacts.

## FILE: `sources/multimedia/alsa-lib/src/topology/Versions`
- **Purpose:** Linker version script controlling exported symbols from `libatopology`.
- **Important symbols/config:** Version node `ALSA_0.9`; `global: snd_*; local: *;`.
- **Dependencies:** Used only when `VERSIONED_SYMBOLS` is enabled in `Makefile.am`.
- **Integration role:** Ensures only `snd_*` APIs are exported, hiding internals.
- **Risks:** Overly broad `snd_*` export may still expose more than intended if internal helpers share prefix.
- **Study notes:** Visibility policy is simple and stable; no per-function fine-grain versioning here.

## FILE: `sources/multimedia/alsa-lib/src/topology/builder.c`
- **Purpose:** Serialize in-memory topology elements into binary topology blocks.
- **Important symbols/config:** `twrite()`, `write_block_header()`, `write_elem_block()`, `calc_*_size()`, `tplg_write_data()`, `tplg->next_hdr_pos`.
- **Dependencies:** `tplg_table[]` metadata (`elem.c`), list iteration, ASoC UAPI headers (`snd_soc_tplg_hdr`).
- **Integration role:** Final build stage after parse/integrity-build (`parser.c`), producing `tplg->bin` consumed by `snd_tplg_build*`.
- **Risks:** Error-path bug in `write_elem_block()` (`if (wsize < 0) return size;`) returns positive size instead of negative errno.
- **Study notes:** Blocks are grouped by `elem->index`; header/file-offset alignment check is a key consistency guard.

## FILE: `sources/multimedia/alsa-lib/src/topology/channel.c`
- **Purpose:** Parse/save channel maps for controls (mixer/enum).
- **Important symbols/config:** `channel_map[]`, `lookup_channel()`, `tplg_parse_channel()`, `tplg_save_channels()`.
- **Dependencies:** ALSA channel map constants (`SNDRV_CHMAP_*`), config parser helpers.
- **Integration role:** Invoked by control parsers in `ctl.c`; channel metadata ends up embedded in control objects.
- **Risks:** Unknown channel names hard-fail (`-EINVAL`); only predefined map strings supported.
- **Study notes:** Save path prints symbolic names when possible, numeric fallback otherwise.

## FILE: `sources/multimedia/alsa-lib/src/topology/ctl.c`
- **Purpose:** Parse/build/save/decode control objects (mixer/enum/bytes) and TLV/access metadata.
- **Important symbols/config:** `ctl_access[]`, `parse_access*()`, `tplg_build_*_control()`, `tplg_parse_control_*()`, `tplg_add_*()`, `tplg_decode_control_*()`.
- **Dependencies:** `data.c` (`tplg_copy_data`), `text.c`, `channel.c`, `ops.c`, reference lookup (`elem.c`), ASoC control structs.
- **Integration role:** Central control lifecycle: text config -> in-memory refs -> built binary object -> decode back to template API.
- **Risks:** `tplg_save_control_mixer()` emits `invert 1` twice (duplicate output bug); ext-ops debug uses `value` even on integer path (diagnostic inconsistency).
- **Study notes:** TLV is either referenced (`tlv`) or templated via C API; default access flags are auto-filled when absent.

## FILE: `sources/multimedia/alsa-lib/src/topology/dapm.c`
- **Purpose:** Handle DAPM widgets/routes parsing, building, saving, and decoding.
- **Important symbols/config:** `widget_map[]`, `tplg_build_widget()`, `tplg_build_routes()`, `tplg_parse_dapm_widget()`, `tplg_parse_dapm_graph()`, `tplg_decode_dapm_*()`.
- **Dependencies:** Control lists (`mixer/enum/bytes`), data merge (`tplg_copy_data`), reference lookup.
- **Integration role:** Connects controls and private data into widgets; validates graph references and contributes manifest widget/graph counts.
- **Risks:** Route validation logs undefined endpoints/controls but may continue in some paths (integrity reporting vs strict fail varies).
- **Study notes:** Widget build first merges private data, then inlines referenced controls, marking source controls as compound.

## FILE: `sources/multimedia/alsa-lib/src/topology/data.c`
- **Purpose:** Parse, build, save, and decode private/vendor data (raw bytes, tokens, tuples, manifest data).
- **Important symbols/config:** `TPLG_MAX_PRIV_SIZE`, `tplg_parse_data_*()`, `tplg_copy_data()`, `build_tuples()`, `tplg_add_data()`, tuple/token decode helpers.
- **Dependencies:** filesystem (`DataFile`), env var `ALSA_CONFIG_TPLG`, token/tuple element lists, UAPI vendor array structs.
- **Integration role:** Shared data plumbing used by controls, widgets, PCM/DAI/link, and manifest.
- **Risks:** `tplg_parse_data_hex()` reallocation path appears to omit `sizeof(*priv)` in new size calculation (potential memory corruption); `tplg_save_tuples()` always returns `0` even if `err` set.
- **Study notes:** Decoding heuristically distinguishes tuple arrays from opaque bytes via `tplg_verify_tuples()`.

## FILE: `sources/multimedia/alsa-lib/src/topology/decoder.c`
- **Purpose:** Top-level binary decoder dispatch.
- **Important symbols/config:** `tplg_decode_template()`, `snd_tplg_decode()`.
- **Dependencies:** `tplg_table[]` dispatch table (`elem.c`), block header ABI (`snd_soc_tplg_hdr`).
- **Integration role:** Validates block framing (magic/ABI/size), enforces manifest-first rule, routes each block to type-specific `decod` callback.
- **Risks:** Strict ABI check rejects unknown/new ABI versions (expected, but compatibility-sensitive).
- **Study notes:** `dflags` currently must be `0`; nonzero is immediate `-EINVAL`.

## FILE: `sources/multimedia/alsa-lib/src/topology/elem.c`
- **Purpose:** Core type registry (`tplg_table`) and generic element/reference lifecycle utilities.
- **Important symbols/config:** `tplg_table[]`, `tplg_get_type()`, `tplg_elem_new_common()`, `tplg_elem_lookup()`, `tplg_ref_add*()`, heap helpers `tplg_calloc()/tplg_free()`.
- **Dependencies:** All parse/save/decode/build callbacks across topology module.
- **Integration role:** Defines the module’s schema and callback wiring; every parser/builder/decoder relies on this table.
- **Risks:** Lookup semantics depend on list ordering by `index`; `SND_TPLG_INDEX_ALL` behavior is subtle and worth careful caller review.
- **Study notes:** `tplg_elem_new_common()` parses `index` early to keep lists sorted on insertion.

## FILE: `sources/multimedia/alsa-lib/src/topology/log.c`
- **Purpose:** Verbose positional logger for build/decode traces.
- **Important symbols/config:** `tplg_log_()`, log prefix format `<type><hex/dec offset>`.
- **Dependencies:** `tplg->verbose` flag and stdio.
- **Integration role:** Low-level diagnostic surface used through `tplg_log` macro in many files.
- **Risks:** Writes to `stdout` directly; can mix with caller output streams.
- **Study notes:** Disabled unless verbose mode is set on `snd_tplg_t`.

## FILE: `sources/multimedia/alsa-lib/src/topology/ops.c`
- **Purpose:** Parse/save control ops and bytes ext-ops (info/get/put op IDs).
- **Important symbols/config:** `control_map[]`, `lookup_ops()`, `tplg_parse_ops()`, `tplg_parse_ext_ops()`, `tplg_save_*_ops()`.
- **Dependencies:** config parsing helpers, control headers.
- **Integration role:** Shared by control parsers (`ctl.c`) for standard and vendor op wiring.
- **Risks:** In `tplg_parse_ext_ops()`, debug line prints `%s` from `value` even when numeric path used (debug correctness issue).
- **Study notes:** Supports symbolic names and numeric IDs (for driver-specific ops >= 256).

## FILE: `sources/multimedia/alsa-lib/src/topology/parser.c`
- **Purpose:** End-to-end text config load, section parsing, integrity-build, and binary build/file output orchestration.
- **Important symbols/config:** `tplg_parse_config()`, `tplg_load_config()`, `tplg_build_integ()`, `snd_tplg_build*()`, `snd_tplg_create()/free()`.
- **Dependencies:** ALSA config API, all build/parse/save/decode callbacks, `builder.c`.
- **Integration role:** Main public API path from `.conf` topology input to binary output and object graph management.
- **Risks:** `tplg_parse_compound()` inner type check tests `cfg` instead of child `n` (likely typo; reduces intended child validation).
- **Study notes:** Big-endian hosts are rejected at creation time; library assumes little-endian data model.

## FILE: `sources/multimedia/alsa-lib/src/topology/pcm.c`
- **Purpose:** Parse/build/save/decode PCM, DAI, link, stream caps/config, and HW link config.
- **Important symbols/config:** stream rate/format mapping, `tplg_parse_pcm/dai/link/hw_config`, `tplg_build_pcms/dais/links`, `tplg_decode_pcm/link`.
- **Dependencies:** `data.c` for private data refs, element lookup for caps/hw-config objects, ALSA PCM format/rate helpers.
- **Integration role:** Handles FE/BE stream/link topology objects and manifest counters.
- **Risks:** `tplg_decode_dai()` and `tplg_decode_cc()` are unimplemented (`-ENXIO`); `set_link_hw_config()` validates channel counts before assigning template values (range-check ordering bug).
- **Study notes:** Parser contains deprecated compatibility aliases (`*_master`, `codec_slave`) with warning logs.

## FILE: `sources/multimedia/alsa-lib/src/topology/save.c`
- **Purpose:** Serialize in-memory topology back to textual config form.
- **Important symbols/config:** `tplg_buf`, `tplg_save_printf()`, `tplg_save()`, `snd_tplg_save()`, optional sort/check/group flags.
- **Dependencies:** ALSA config load/AST APIs for validation and reformatting; all type-specific save callbacks.
- **Integration role:** Reverse of parser/build pipeline; supports grouped output by `index` and canonical sorted config.
- **Risks:** Heavy use of dynamic formatting/realloc requires careful bounds; relies on successful round-trip config parse unless `SND_TPLG_SAVE_NOCHECK`.
- **Study notes:** Pretty-printer normalizes integers and quoting, and can sort compound keys deterministically.

## FILE: `sources/multimedia/alsa-lib/src/topology/text.c`
- **Purpose:** Parse/save enum text tables (`SectionText`).
- **Important symbols/config:** `TEXT_SIZE_MAX`, `parse_text_values()`, `tplg_parse_text()`, `tplg_save_text()`.
- **Dependencies:** `tplg_texts` internal struct and ALSA config traversal.
- **Integration role:** Supplies named text sets referenced by enum controls in `ctl.c`.
- **Risks:** Exceeding `SND_SOC_TPLG_NUM_TEXTS` returns `-ENOMEM` (semantic choice; effectively “too many entries”).
- **Study notes:** Stores only `values` arrays; other keys in section are ignored.

## FILE: `sources/multimedia/alsa-lib/src/topology/tplg_local.h`
- **Purpose:** Internal module contract: data structures, constants, prototypes, and utility macros.
- **Important symbols/config:** `snd_tplg_t` state, `tplg_elem/tplg_ref/tplg_table`, `TPLG_MAX_PRIV_SIZE`, `ALSA_CONFIG_TPLG_VAR`, `tplg_log` macro.
- **Dependencies:** ALSA core/internal headers, ASoC UAPI structs, local list/bswap helpers.
- **Integration role:** Unifies all topology source files around shared memory model and callback signatures.
- **Risks:** Internal ABI is tightly coupled across many files; small struct/layout changes have broad impact.
- **Study notes:** Distinguishes internal-only element payloads (`texts`, `tokens`, `tuples`) from UAPI-mapped payloads in the same union.

