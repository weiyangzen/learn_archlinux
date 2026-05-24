# Research: sources/base-system/efivar/src/protocol-guids.txt

Source group: `group-002003-0ecafd9f4777`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/efivar/src/linux.c`
- **Purpose:** Linux-side device discovery and EFI device-path construction helpers for block/network devices.
- **Important symbols/config:** `device_get()`, `set_disk_and_part_name()`, `make_blockdev_path()`, `make_mac_path()`, probe chain `dev_probes[]`, cleanup `device_free()`.
- **Dependencies:** sysfs (`/sys/dev/block`, `/sys/block`), parser objects (`*_parser`), device-path APIs (`efidp_*`), ioctl/ethtool for NIC info.
- **Integration role:** Core bridge from OS device metadata to EFI boot path generation used by libefiboot flows.
- **Risks/study notes:** `reset_part_name()` appears to index `dev->probes[dev->n_probes]` (likely off-by-one); heavy `alloca`/macro stack-pointer usage from sysfs helpers; parsing logic is path-shape fragile (NVMe/NVMe-fabrics variants).

### `sources/base-system/efivar/src/linux.h`
- **Purpose:** Internal Linux device-model types/macros and probe interface declarations.
- **Important symbols/config:** `struct device`, `enum interface_type`, `struct dev_probe`, flags `DEV_PROVIDES_*`, macros `read_sysfs_file`, `sysfs_readlink`, `find_device_file`.
- **Dependencies:** `efivar-types`, libc/sysfs syscalls, `util.h` allocation/log helpers.
- **Integration role:** Shared contract between parser modules and `linux.c`.
- **Risks/study notes:** Many macros return stack-backed (`alloca`) pointers; callers must consume immediately. `find_device_file` is complex macro control flow; hard to debug and error-prone.

### `sources/base-system/efivar/src/list.h`
- **Purpose:** Lightweight intrusive doubly-linked list utilities (Linux-kernel style).
- **Important symbols/config:** `list_head`, `list_add`, `list_del`, traversal macros, `list_sort()`.
- **Dependencies:** stdlib (`calloc/free/qsort_r`) and `offsetof`.
- **Integration role:** Base container primitive used across secdb and other internals.
- **Risks/study notes:** `qsort_r` ABI differs across libc families; portability concern. `list_sort()` rebuilds list via temporary array (O(n) extra memory).

### `sources/base-system/efivar/src/loadopt.c`
- **Purpose:** Build/validate/inspect EFI load-option blobs (`Boot####` payload format).
- **Important symbols/config:** `efi_loadopt_create()`, `efi_loadopt_optional_data_size()`, `efi_loadopt_path()`, attr mutators, argument conversion helpers.
- **Dependencies:** UCS2/UTF-8 helpers, EFI device-path validation (`efidp_is_valid`), file I/O.
- **Integration role:** Serialization/parsing layer for boot manager entry construction.
- **Risks/study notes:** Uses global `last_desc` cache in `efi_loadopt_desc()` (not thread-safe/reentrant); strict validation paths are good but many pointer/size edge cases deserve fuzzing.

### `sources/base-system/efivar/src/makeguids.c`
- **Purpose:** Code generator that converts GUID text tables into C symbol definitions and header exports.
- **Important symbols/config:** `main()`, `write_guidnames()`, alias map `guid_aliases[]`, sorting via `cmpguidp/cmpnamep`.
- **Dependencies:** `read_guids_at()` (from `makeguids.h`), stdio/file perms, endian macros emitted into generated code.
- **Integration role:** Build-time producer of well-known GUID symbol tables consumed by runtime library.
- **Risks/study notes:** Terminator sentinel handling (`zzignore-this-guid`) is intentional but subtle; generated struct arrays include “end” pointer semantics that should be verified by consumers.

### `sources/base-system/efivar/src/makeguids.h`
- **Purpose:** Shared parser for GUID-list text format into indexed/sorted in-memory structures.
- **Important symbols/config:** `struct guidname_index`, `read_guids_at()`, `gnopguidcmp()`.
- **Dependencies:** file reading (`read_file`), GUID parse/compare helpers, page-size alignment utilities.
- **Integration role:** Used by generator tooling and runtime-related code paths requiring GUID table ingestion.
- **Risks/study notes:** Complex manual sizing/allocation reasoning; robust comments help, but this is a good target for property/fuzz tests on malformed lines.

### `sources/base-system/efivar/src/path-helpers.c`
- **Purpose:** Path segmentation helpers with support for negative indices (from end).
- **Important symbols/config:** `count_spans()`, `fill_spans()`, `find_path_segment()`.
- **Dependencies:** libc string scanning; local `span` representation.
- **Integration role:** Supports Linux sysfs-path parsing logic (`pathseg()` macro user code).
- **Risks/study notes:** `split_spans` allocates via `alloca`; lifetime is caller stack frame only. Behavior around repeated separators is intentional but should be regression-tested.

### `sources/base-system/efivar/src/path-helpers.h`
- **Purpose:** Public internal header for path-helper functions plus convenience macro `pathseg`.
- **Important symbols/config:** `pathseg(path, seg)` macro wraps `find_path_segment`.
- **Dependencies:** `memcpy`, `alloca`.
- **Integration role:** High-frequency helper API for sysfs path parsing.
- **Risks/study notes:** `pathseg` returns stack-backed pointer; storing it beyond immediate use is unsafe.

### `sources/base-system/efivar/src/peimage.h`
- **Purpose:** PE/COFF/TE format constants and struct definitions for EFI image parsing.
- **Important symbols/config:** DOS/NT signatures, optional headers (32/64), section headers, relocation/debug/resource structs, certificate structures.
- **Dependencies:** EFI base types and security types headers.
- **Integration role:** Structural schema used by PE validation/authenticode logic (`sbchooser-pe` and related code).
- **Risks/study notes:** Struct layout correctness is critical; any packing/alignment mismatch can break parsing/security decisions.

### `sources/base-system/efivar/src/protocol-guids.txt`
- **Purpose:** Source dataset of protocol GUID -> short name -> description lines.
- **Important symbols/config:** Sentinel start/end rows (`zero`, `zzignore-this-guid`).
- **Dependencies:** Consumed by GUID-generation tooling.
- **Integration role:** Human-editable authoritative GUID catalog feeding generated symbols.
- **Risks/study notes:** Data quality matters; duplicate GUID rows exist (e.g., same GUID mapped to different names), so downstream conflict semantics should be understood.

### `sources/base-system/efivar/src/safemath.h`
- **Purpose:** Overflow-aware arithmetic macro layer with compiler-builtin and fallback implementations.
- **Important symbols/config:** `ADD/SUB/MUL/DIV/MOD`, `DIVMOD`, `ABS`, increment/decrement macros, bit builtins (`CLZ/CTZ/POPCOUNT`).
- **Dependencies:** compiler feature checks (`GNUC_PREREQ`, `CLANG_PREREQ`), errno.
- **Integration role:** Safety net for bounds/offset arithmetic in parser/security-sensitive code.
- **Risks/study notes:** Macro side effects and type coercions require careful call sites; fallback math heuristics are weaker than compiler builtins.

### `sources/base-system/efivar/src/sbchooser-db.c`
- **Purpose:** Load and parse UEFI `db`/`dbx` into digest and certificate collections for scoring.
- **Important symbols/config:** `parse_secdb_info()`, `load_secdb_from_file()`, `load_secdb_from_var()`, `add_cert()`, `add_digest()`, `free_secdb_info()`.
- **Dependencies:** libefisec visitor API, OpenSSL X509 decode, sbchooser context structs.
- **Integration role:** Supplies trust/revocation material for PE scoring phase.
- **Risks/study notes:** `reallocarray(..., sizeof(cert_data_t))`/`sizeof(digest_data_t)` with pointer arrays looks suspicious (likely intended `sizeof(*ptr)`); memory/accounting paths merit audit.

### `sources/base-system/efivar/src/sbchooser-db.h`
- **Purpose:** Declarations for sbchooser security-database ingestion/freeing.
- **Important symbols/config:** `load_secdb_from_file/var`, `parse_secdb_info`, `free_secdb_info`.
- **Dependencies:** `sbchooser.h` types.
- **Integration role:** Interface boundary between CLI orchestration and db parsing logic.
- **Risks/study notes:** Thin header; behavior/risk is in implementation.

### `sources/base-system/efivar/src/sbchooser-pe.c`
- **Purpose:** Parse PE signatures/authenticode hashes and evaluate trust/revocation against db/dbx.
- **Important symbols/config:** `load_pe()`, `parse_sigs()`, `update_pe_security()`, `pe_cmp()`, `get_section_vma()`, helper trust checks.
- **Dependencies:** `peimage.h`, OpenSSL PKCS7/X509, secdb-derived digest/cert sets, checked arithmetic helpers.
- **Integration role:** Core ranking engine for choosing best Secure Boot-capable binary.
- **Risks/study notes:** Heavy pointer arithmetic on mapped files (good defensive checks present but complex); comparison policy mixes hash and cert trust, worth cross-checking against latest UEFI spec interpretation.

### `sources/base-system/efivar/src/sbchooser-pe.h`
- **Purpose:** Data model and API for PE loading, scoring, and comparison.
- **Important symbols/config:** `pe_image_context_t`, `sig_data_t`, `pe_file`, function prototypes (`load_pe`, `update_pe_security`, `pe_cmp`).
- **Dependencies:** OpenSSL types, `peimage.h`, sbchooser context.
- **Integration role:** Shared contract for sbchooser components.
- **Risks/study notes:** Ownership semantics are non-trivial (`rationale` pointers borrowed from cert/sig); lifetime coupling should be kept explicit.

### `sources/base-system/efivar/src/sbchooser-x509.c`
- **Purpose:** X509 metadata extraction, time comparison/formatting, cert relationship checks, security-bit scoring.
- **Important symbols/config:** `elaborate_x509_info()`, `is_same_cert()`, `is_issuing_cert()`, `cert_sec_cmp()`, `fmt_time()`, `time_cmp()`.
- **Dependencies:** OpenSSL X509/ASN1 APIs, sbchooser cert structs.
- **Integration role:** Supplies cert-level trust evidence and crypto-strength metrics for signature scoring.
- **Risks/study notes:** `fmt_time()` filters `'n'` instead of newline (`'\n'`) likely typo; `is_same_cert()` logic appears inverted on serial compare (`if (!rc) return false`) and should be reviewed.

### `sources/base-system/efivar/src/sbchooser-x509.h`
- **Purpose:** Certificate metadata structure and helper API declarations.
- **Important symbols/config:** `struct cert_data` fields for trust/revocation/rationale and secbits.
- **Dependencies:** OpenSSL types, sbchooser core types.
- **Integration role:** Shared cert representation across db and PE modules.
- **Risks/study notes:** Comments correctly note non-cryptographic identity checks; consumers should not over-trust `is_same_cert()` semantics without signature verification.

### `sources/base-system/efivar/src/sbchooser.c`
- **Purpose:** `sbchooser` CLI entrypoint: option parsing, db/dbx loading, PE loading, scoring, sorting, and output.
- **Important symbols/config:** command-line flags (`--db`, `--dbx`, `--first-sig-only`, `--explain`), `main()`, context cleanup.
- **Dependencies:** sbchooser db/pe/x509 modules, OpenSSL cleanup, getopt.
- **Integration role:** Top-level orchestration and user-facing behavior.
- **Risks/study notes:** Some option handling is subtle (`optind` usage, implicit positional behavior); error messages and argument-path handling should be regression-tested.

### `sources/base-system/efivar/src/sbchooser.h`
- **Purpose:** Central include and shared types for sbchooser.
- **Important symbols/config:** error-code enum, `digest_data_t`, `sbchooser_context` layout, module header imports.
- **Dependencies:** OpenSSL, efisec, util/compiler headers.
- **Integration role:** Type glue across sbchooser translation units.
- **Risks/study notes:** Context owns many dynamic arrays; free order and ownership consistency are critical.

### `sources/base-system/efivar/src/sec.c`
- **Purpose:** Minimal libefisec version accessor.
- **Important symbols/config:** `efi_get_libefisec_version()`.
- **Dependencies:** build-time `LIBEFIVAR_VERSION`.
- **Integration role:** ABI/version introspection helper.
- **Risks/study notes:** Low risk; trivial wrapper.

### `sources/base-system/efivar/src/secdb-dump.c`
- **Purpose:** Hex-dump and optional annotation of `efi_secdb_t` contents.
- **Important symbols/config:** `secdb_dump()`, `secdb_dump_esl/esd`, digest/cert formatters, buffering helpers.
- **Dependencies:** libefisec structures/iterators, hexdump utilities, OpenSSL X509 parse for annotation.
- **Integration role:** Diagnostics/forensics tool for security database content.
- **Risks/study notes:** Global mutable dump state (`annotate`, `buf`, offsets) is not thread-safe; annotation logic intentionally mixes binary and human-readable output paths.

### `sources/base-system/efivar/src/secdb.c`
- **Purpose:** Core in-memory model for EFI security databases: add/delete/parse/realize/iterate/sort/free.
- **Important symbols/config:** `efi_secdb_new/parse/realize/free`, `efi_secdb_add_entry_or_secdb`, visitor framework, comparators, `efi_secdb_algs_`.
- **Dependencies:** list primitives, ESL iterator layer, GUID/type helpers, sorting controls via flags.
- **Integration role:** Foundation library backing db/dbx manipulation and sbchooser ingestion.
- **Risks/study notes:** Complex state transitions (sorting + forced new ESL buckets + malformed-size correction) deserve targeted tests; ownership and list mutation are dense but structured.

### `sources/base-system/efivar/src/secdb.h`
- **Purpose:** Internal secdb data structures, algorithm metadata, and helper inlines.
- **Important symbols/config:** `secdb_alg_t`, `secdb_entry_t`, `struct efi_secdb`, `secdb_entry_size_from_type`, traversal macros.
- **Dependencies:** efisec public headers, list macros.
- **Integration role:** Internal contract for secdb implementation and related tooling.
- **Risks/study notes:** Several helpers return `-1` through unsigned-sized return types in error paths; callers must treat errors carefully.

### `sources/base-system/efivar/src/thread-test.c`
- **Purpose:** Multithreaded smoke test for efivar API behavior (`efi_get_variable_size`) under concurrency.
- **Important symbols/config:** `LOOP_COUNT`, thread creation/join helpers, CLI `--thread-count`.
- **Dependencies:** pthreads, efivar API, getopt.
- **Integration role:** Test utility for thread-safety confidence.
- **Risks/study notes:** Narrow test scope (single API + ENOENT expectation); useful for regression but not comprehensive thread-safety proof.

### `sources/base-system/efivar/src/time.c`
- **Purpose:** Conversions between `efi_time_t`, `struct tm`, and `time_t`, with timezone handling.
- **Important symbols/config:** `efi_time_to_tm`, `tm_to_efi_time`, `efi_mktime`, `efi_strftime`, `newtz/oldtz`.
- **Dependencies:** libc time APIs, environment `TZ`, FreeBSD/Linux conditional handling.
- **Integration role:** Time utility layer for EFI structures and formatting/parsing.
- **Risks/study notes:** Uses global static timezone state (`otz_`, `ntz_`) and environment mutation; not thread-safe/reentrant.

### `sources/base-system/efivar/src/ucs2.h`
- **Purpose:** Inline UTF-8/UCS-2 length/size conversion helpers and transcoders.
- **Important symbols/config:** `ucs2len/ucs2size`, `utf8len/utf8size`, `ucs2_to_utf8`, `utf8_to_ucs2`.
- **Dependencies:** stdlib/string, basic bit operations.
- **Integration role:** Encoding layer used by load-option and variable string handling.
- **Risks/study notes:** Explicitly limited UTF-8 handling (comments note caveats); surrogate pairs/full Unicode beyond UCS-2 are not fully addressed.

### `sources/base-system/efivar/src/util.c`
- **Purpose:** Defines global `page_size` and constructor initialization.
- **Important symbols/config:** `page_size`, `set_up_global_constants()`.
- **Dependencies:** `sysconf(_SC_PAGE_SIZE)`.
- **Integration role:** Shared runtime constant for aligned allocations/buffers across library.
- **Risks/study notes:** Low risk; constructor ordering assumptions may matter in unusual link setups.

### `sources/base-system/efivar/src/util.h`
- **Purpose:** Central utility header: file I/O helpers, allocation/string macros, logging, misc helpers.
- **Important symbols/config:** `read_file`, `get_file`, `asprintfa/vasprintfa`, logging macros (`debug`, `log`), `xfree`, pointer-list helpers.
- **Dependencies:** many libc/sys headers + efivar logging/error stack APIs.
- **Integration role:** Widely shared infrastructure across almost all source files.
- **Risks/study notes:** Extensive macro use with `alloca` and statement expressions couples code to GNU extensions; not portable C89/C11-plain environments.

### `sources/base-system/efivar/src/vars.c`
- **Purpose:** Backend for legacy `/sys/firmware/efi/vars` variable operations.
- **Important symbols/config:** `vars_ops`, `vars_get_variable`, `vars_set_variable`, `vars_del_variable`, ABI detection `is_64bit()`.
- **Dependencies:** sysfs file layout, `read_file`, generic var-name iterator, kernel ABI structs.
- **Integration role:** One of efivar variable-access backends (legacy path, env-overridable).
- **Risks/study notes:** Relies on deprecated/legacy sysfs interface behavior; contains race-prone chmod flow noted in comments; ABI-size inference is heuristic.

### `sources/base-system/efivar/src/x509.h`
- **Purpose:** Lightweight DER/ASN.1 sequence size sanity helper for X509-like blobs.
- **Important symbols/config:** `get_asn1_seq_size()`, `SMALLEST_POSSIBLE_DER_SEQ`.
- **Dependencies:** util debug/log helpers, integer types.
- **Integration role:** Fast pre-parse validation aid for certificate data buffers.
- **Risks/study notes:** Intentionally conservative parser; only structural length checks, not full ASN.1 validation.

