# Research: sources/base-system/efivar/src/libefiboot.abixml

Source group: `group-002001-c0bd37c3e428`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/efivar/src/libefiboot.abixml`

- **Purpose:** Machine-readable ABI snapshot for `libefiboot.so.1` (functions, symbol versions, dependent DSOs, and type signatures from multiple `src/*.c` compilation units). Used for ABI compatibility checking, not implementation logic.
- **Important symbols/configuration:**
  - Exported public API includes boot path/load option helpers such as `efi_generate_file_device_path*`, `efi_generate_ipv4_device_path`, `efi_loadopt_*`, and `efi_get_libefiboot_version`.
  - Symbol versioning visible in ABI: most APIs on `libefiboot.so.0`; version query on `LIBEFIBOOT_1.31`.
  - Large type surface in `loadopt.c` (`efidp_*` structs/unions) defines device-path binary layout contract.
- **Dependencies:**
  - Direct ELF deps: `libefivar.so.1`, `libc.so.6`.
  - Many undefined symbols resolved at link/runtime from `libefivar` (`efi_error_*`, `efidp_make_*`, logging helpers) and libc/syscalls (`open64`, `ioctl`, `setmntent`, networking/filesystem string/memory APIs).
- **Integration role:** Acts as ABI truth for CI/release checks; validates that externally visible signatures and symbol versions of `libefiboot` remain stable across changes.
- **Risks:**
  - ABI drift risk if struct layout/type width/signedness changes (especially `efidp_*` unions and load option parsers).
  - Runtime portability risk from glibc-specific symbols (`__isoc23_sscanf`, `open64`-style symbols).
  - Version-map mismatch risk if exported symbol/version in build scripts diverges from this snapshot.
- **Study notes:** Treat this file as a contract artifact. For behavior, cross-read real sources (`creator.c`, `loadopt.c`, Linux probe files). For release work, diff this XML between tags to detect breaking API/ABI changes early.

---

## `sources/base-system/efivar/src/libefiboot.map.in`

- **Purpose:** Linker version script template controlling exported symbols and symbol-version inheritance for `libefiboot`.
- **Important symbols/configuration:**
  - `libefiboot.so.0` namespace exports core API and hides everything else via `local: *;`.
  - Explicitly exports `efi_va_generate_file_device_path_from_esp` in map (not shown in provided exported-symbol list from `abixml` snippet), plus all main `efi_loadopt_*` and path-generation APIs.
  - Version chain: `LIBEFIBOOT_0.0 -> 0.24 -> 1.28 -> 1.29 -> 1.30 -> 1.31`, with `efi_get_libefiboot_version` added at `1.31`.
- **Dependencies:** Build-time interaction with linker and release/versioning policy; runtime effect is symbol visibility/version resolution.
- **Integration role:** Canonical export gate for shared library ABI; must stay aligned with headers, implementation, and ABI baselines.
- **Risks:**
  - Accidental API breakage if symbol removed/renamed/re-versioned.
  - Hidden API regression if new intended public symbol is missing from map.
  - Potential inconsistency with ABI reports if map and build outputs diverge.
- **Study notes:** When adding API, update this map first, then regenerate/check ABI XML; verify version node selection reflects compatibility intent.

---

## `sources/base-system/efivar/src/libefisec.abixml`

- **Purpose:** ABI snapshot for `libefisec.so.1`, focused on Secure Boot signature database (secdb) API surface and type contracts.
- **Important symbols/configuration:**
  - Public functions: `efi_secdb_new/free/parse/realize/add_entry/del_entry/set_bool`, plus `efi_secdb_visit_entries` (versioned newer).
  - Exported data symbol: `efi_secdb_algs_` (algorithm table), size shown as `576`.
  - Enums/types model supported secdb entry classes (`EFI_SECDB_TYPE_*`, visitor status/flags, hash/cert/rsa payload unions).
  - Versioning: main API under `LIBEFISEC_1.38`; visitor API under `LIBEFISEC_1.39`.
- **Dependencies:**
  - ELF dep only `libc.so.6`, but undefined external symbols include efivar-provided GUID/log/error symbols (`efi_guid_*`, `efi_error_set`, `efi_get_logfile`, `efi_set_loglevel`, `efi_guid_cmp`).
  - Uses glibc APIs including `qsort_r`, allocation/memory/string/stdio helpers.
- **Integration role:** Compatibility contract for consumers manipulating EFI signature lists/databases; supports parse-edit-serialize workflows and entry iteration callbacks.
- **Risks:**
  - High ABI sensitivity around exported data symbol (`efi_secdb_algs_`) and enum ordering/semantic assumptions.
  - Callback ABI risk (`efi_secdb_visitor_t` signature must remain stable).
  - Platform/toolchain variability risk around `qsort_r` and glibc-specific behavior.
- **Study notes:** Prioritize reading `secdb.c` for actual ownership/lifetime and sorting semantics; ABI alone cannot confirm data validation rules or duplicate-handling behavior.

---

## `sources/base-system/efivar/src/libefisec.map.in`

- **Purpose:** Version script template defining public symbol visibility/versioning for `libefisec`.
- **Important symbols/configuration:**
  - Baseline `libefisec.so.0` hides all by default (`local: *;`).
  - `LIBEFISEC_1.38` exports core secdb APIs plus `efi_secdb_algs_`.
  - `LIBEFISEC_1.39` adds `efi_secdb_visit_entries` and inherits `1.38`.
- **Dependencies:** Tied to linker symbol-versioning and to ABI documentation artifacts (`libefisec.abixml`).
- **Integration role:** Defines stable external contract boundaries for secdb consumers and upgrade path across minor library versions.
- **Risks:**
  - Exported variable (`efi_secdb_algs_`) creates stronger compatibility burden than function-only API.
  - Any version-node mistakes can break downstream dynamic linking.
- **Study notes:** Keep this file and `libefisec.abixml` synchronized during API evolution; validate with ABI checker in CI before release.

