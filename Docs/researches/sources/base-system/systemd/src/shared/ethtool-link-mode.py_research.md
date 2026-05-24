# Research: sources/base-system/systemd/src/shared/ethtool-link-mode.py

Source group: `group-008812-ff403886ff7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/shared/dns-rr.c`
- **Purpose:** Core implementation for DNS RR/key lifecycle, comparison, hashing, string/JSON/wire serialization, copy/clamp helpers, and RR-type-specific payload handling.
- **Important symbols/config:**
  - Key APIs: `dns_resource_key_new*`, `dns_resource_key_equal/match_*`, `dns_resource_key_reduce`.
  - RR APIs: `dns_resource_record_new*`, `dns_resource_record_equal/payload_equal`, `dns_resource_record_to_string`, `dns_resource_record_to_wire_format`, `dns_resource_record_copy`, `dns_resource_record_clamp_ttl`.
  - DNSSEC helpers: `dnssec_keytag`, algorithm/digest/SSHFP lookup tables.
  - JSON bridge: `dns_resource_key_{to,from}_json`, `dns_resource_record_{to,from}_json`.
- **Dependencies:** `dns-domain`, `dns-packet`, `dns-type`, `bitmap`, `json-util/sd-json`, SIPHash, string/alloc utilities, network address formatting helpers.
- **Integration role:** Shared DNS data model used by resolver/caching/packet logic; defines canonical behavior for equality, hashing, conversion, and memory ownership.
- **Risks/edge cases:**
  - Large type-switches are maintenance-heavy; adding new RR types requires synchronized changes across free/copy/equal/hash/string/json paths.
  - Hashing intentionally omits some NSEC/NSEC3 bitmap fields (`FIXME` comments), reducing hash quality.
  - `dns_resource_record_from_json()` only decodes a subset of RR types.
  - Potential serialization bug to verify: SOA JSON `"expire"` is populated from `rr->soa.retry` instead of `rr->soa.expire`.
- **Study notes:** Read alongside `dns-packet` encode/decode paths and `dns-type.c` policy helpers; track ownership rules (`_name` inline vs heap, const key `n_ref == UINT_MAX`).

## `sources/base-system/systemd/src/shared/dns-rr.h`
- **Purpose:** Public structs/macros/APIs for DNS resource keys and records.
- **Important symbols/config:**
  - `DnsResourceKey`, `DnsResourceRecord`, `DnsTxtItem`, `DnsSvcParam`.
  - Flags/constants: `DNSKEY_FLAG_*`, `MDNS_RR_CACHE_FLUSH_OR_QU`, DNSSEC/SSHFP enums.
  - Replacement macros: `DNS_RESOURCE_KEY_REPLACE`, `DNS_RR_REPLACE`.
  - Inline helpers: `DNS_RESOURCE_RECORD_RDATA*`, `DNS_RESOURCE_RECORD_OPT_VERSION_SUPPORTED`.
- **Dependencies:** `dns-def.h`, `dns-type.h`, `list.h`, forward declarations.
- **Integration role:** Contract boundary for DNS RR consumers throughout shared/networkd/resolved code.
- **Risks:** Union-heavy layout requires strict type discipline; any ABI/layout change must be mirrored in copy/free/serialize logic.
- **Study notes:** Use this as the canonical field map when auditing switch coverage in `dns-rr.c`.

## `sources/base-system/systemd/src/shared/dns-type.c`
- **Purpose:** DNS type/class parsing and policy classification (query validity, pseudo-types, redirect/wildcard constraints, DNSSEC relevance, auth sensitivity).
- **Important symbols/config:**
  - `dns_type_from_string()` with `TYPE####` fallback (RFC3597 style).
  - Policy checks: `dns_type_is_pseudo`, `dns_type_is_valid_query`, `dns_type_may_redirect`, `dns_type_may_wildcard`, `dns_type_needs_authentication`, etc.
  - TLSA descriptor functions and class conversions.
- **Dependencies:** gperf-generated tables via included `dns_type-from-name.inc` and `dns_type-to-name.inc`, parse/string utilities.
- **Integration role:** Central policy oracle used by resolver logic and RR validation code.
- **Risks:** Policy lists are explicit deny-lists; new record types may need manual classification updates.
- **Study notes:** Compare these predicates with call sites in query generation, cache admission, and CNAME/DNAME handling.

## `sources/base-system/systemd/src/shared/dns-type.h`
- **Purpose:** DNS type/class enum catalog + API declarations for type/class helpers.
- **Important symbols/config:**
  - Full `DNS_TYPE_*` and `DNS_CLASS_*` enums with compile-time assertions on key numeric values.
  - String lookup declarations and CAA flag constant.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Shared authoritative numeric namespace used across parser/serializer layers.
- **Risks:** Enum drift from IANA assignments can cause parsing/formatting mismatches.
- **Study notes:** Keep in sync with generation scripts and gperf sources.

## `sources/base-system/systemd/src/shared/dns_type-to-name.awk`
- **Purpose:** Codegen script that emits `dns_type_to_string(int)` switch from symbolic type names.
- **Important symbols/config:** Replaces first `_` with `-` to match textual DNS type style.
- **Dependencies:** AWK pipeline and upstream type list input.
- **Integration role:** Part of build-time generation for fast name mapping tables.
- **Risks:** Transform logic is simple; unusual names may need explicit handling upstream.
- **Study notes:** Pair with the from-name generator to ensure round-trip behavior.

## `sources/base-system/systemd/src/shared/dropin.c`
- **Purpose:** Build/write unit drop-in file paths and discover drop-in directories/files with template/prefix/type fallback rules.
- **Important symbols/config:**
  - Path creation: `drop_in_file`, `write_drop_in`, `write_drop_in_format`.
  - Discovery: `unit_file_find_dirs`, `unit_file_find_dropin_paths`.
  - Recursive prefix logic for dashed unit names and instance/template handling.
- **Dependencies:** path/chase/conf-files/unit-name/unit-def/set/strv/log helpers.
- **Integration role:** Used by tooling/manager code to place and locate override snippets deterministically.
- **Risks:** Recursive path expansion complexity; ordering is semantically important for override precedence.
- **Study notes:** Verify precedence expectations: specific unit drop-ins first, generic type drop-ins last.

## `sources/base-system/systemd/src/shared/dropin.h`
- **Purpose:** Drop-in helper API declarations.
- **Important symbols/config:** `drop_in_file`, `write_drop_in*`, `unit_file_find_dropin_paths`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Stable interface for unit override management.
- **Risks:** None beyond implementation coupling in `dropin.c`.
- **Study notes:** Track consumers that rely on return values (`0/1/<0`) semantics.

## `sources/base-system/systemd/src/shared/edit-util.c`
- **Purpose:** Multi-file staged editing utility with temp-file creation, optional marker-bounded editing, editor invocation, stdin mode, and atomic install.
- **Important symbols/config:**
  - Context lifecycle: `edit_file_context_done`, `edit_files_add`.
  - Editor flow: `create_edit_temp_file`, `run_editor_child/run_editor`, `strip_edit_temp_file`, install helpers.
  - Entry point: `do_edit_files_and_install`.
- **Dependencies:** file I/O, tempfiles, process fork helpers, string/path utilities, logging.
- **Integration role:** Shared editing backend for commands that open drop-ins or config files interactively.
- **Risks:**
  - Marker mode discards edits outside marker block by design; user confusion mitigated by warning.
  - Editor command parsing uses whitespace split; complex shell quoting in env vars may behave unexpectedly.
- **Study notes:** Distinguish behavior for `read_from_stdin` vs interactive mode; note optimization copying one stdin payload to multiple files.

## `sources/base-system/systemd/src/shared/edit-util.h`
- **Purpose:** Types/constants/API for edit utility.
- **Important symbols/config:** `EditFileContext`, marker constants (`DROPIN_MARKER_START/END`), `do_edit_files_and_install`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Public control surface for edit workflows.
- **Risks:** Marker strings are protocol-like; changing them affects parsing in `strip_edit_temp_file`.
- **Study notes:** Understand context flags (`remove_parent`, `overwrite_with_origin`, `read_from_stdin`) before use.

## `sources/base-system/systemd/src/shared/efi-api.c`
- **Purpose:** Low-level EFI variable operations for firmware reboot flag, boot entries/order management, and TPM2 PCR-bank discovery.
- **Important symbols/config:**
  - Feature gating via `#if ENABLE_EFI` and `is_efi_boot()`.
  - Variable readers/writers: `efi_get/set_reboot_to_firmware`, `efi_get/add/remove_boot_option`, `efi_get/set_boot_order`, `efi_get_boot_options`.
  - TPM probing: `efi_get_active_pcr_banks`, `efi_has_tpm2`.
  - GUID conversion: `efi_guid_to_id128`, `efi_id128_to_guid`.
- **Dependencies:** efivars/efi helpers, stat caching, UTF-16 conversion, TPM2 constants, filesystem probes.
- **Integration role:** Core EFI abstraction used by bootloader and TPM measurement higher layers.
- **Risks:**
  - Binary structure parsing must match packed UEFI layout exactly.
  - Firmware quirks handled with caches/fallbacks; stale cache possible if external changes bypass mtime assumptions.
- **Study notes:** Pay attention to endian/layout assumptions in boot option parsing and device path walking.

## `sources/base-system/systemd/src/shared/efi-api.h`
- **Purpose:** Public EFI API declarations.
- **Important symbols/config:** Boot option/order APIs, reboot-to-firmware APIs, TPM2 presence/banks, GUID converters.
- **Dependencies:** `sd-id128.h`, forwards.
- **Integration role:** Interface boundary for EFI consumers in shared/system components.
- **Risks:** API returns `-EOPNOTSUPP` broadly when EFI disabled/not booted; callers must branch accordingly.
- **Study notes:** Audit caller handling of partial outputs (`ret_*` optional pointers).

## `sources/base-system/systemd/src/shared/efi-loader.c`
- **Purpose:** Implements systemd Boot Loader Interface variable readers, feature detection, measured-boot heuristics, and loader entry validation.
- **Important symbols/config:**
  - Timing/partition vars: `efi_loader_get_boot_usec`, `efi_loader_get_device_part_uuid`, `efi_stub_get_device_part_uuid`.
  - Entry/features: `efi_loader_get_entries`, `efi_loader_get_features`, `efi_stub_get_features`.
  - Measurement logic: `efi_measured_uki`, `efi_measured_os`.
  - One-shot cache helpers: `efi_loader_get_config_timeout_one_shot`, `efi_loader_update_entry_one_shot_cache`.
- **Dependencies:** EFI var helpers, command-line parsing, TPM2/PCR constants, UTF-16 decoding, stat cache.
- **Integration role:** High-level boot-state introspection layer for manager/generator logic.
- **Risks:** Heuristic fallbacks (older loaders, ACPI/TPM files) can produce ambiguous positives; cached decisions may hide runtime changes.
- **Study notes:** `efi_measured_uki()` has explicit override via `SYSTEMD_FORCE_MEASURE`; useful for testing flows.

## `sources/base-system/systemd/src/shared/efi-loader.h`
- **Purpose:** Header for EFI loader/stub interface helpers.
- **Important symbols/config:** Measurement APIs, entry validation helpers, one-shot cache updater.
- **Dependencies:** forwards.
- **Integration role:** Contract used by components consuming boot-loader EFI state.
- **Risks:** Validation helpers are intentionally strict (`filename_is_valid`, ASCII-safe checks).
- **Study notes:** Use these validators before persisting/accepting entry names/resources.

## `sources/base-system/systemd/src/shared/elf-util.c`
- **Purpose:** Safe ELF/core inspection using runtime-loaded elfutils/libelf, extracting backtraces and JSON metadata (package + dlopen), executed in a forked sandboxed child.
- **Important symbols/config:**
  - Dynamic loading: `dlopen_dw`, `dlopen_elf`, optional `dwfl_set_sysroot`.
  - Parse pipeline: `parse_elf_object` -> child `parse_elf`/`parse_core`.
  - Metadata extraction: build-id (`parse_buildid`), ELF notes (`parse_metadata`), module/thread/frame callbacks.
  - Limits: `FRAMES_MAX`, `THREADS_MAX`, `COREDUMP_PIPE_MAX`.
- **Dependencies:** elfutils/libdwfl/libelf, sd-json, process sandbox/fork helpers, memstream, set/log utilities.
- **Integration role:** Used by coredump/diagnostic paths to produce human-readable traces and structured metadata without crashing parent.
- **Risks:**
  - Complex parser over untrusted core data; mitigated by isolated child and bounded pipe output.
  - Feature variance across elfutils versions (optional symbols) changes behavior.
  - Metadata extraction is best-effort; missing build-id/package data is common.
- **Study notes:** Strong exemplar of “parse untrusted input out-of-process”; review error propagation via error pipe.

## `sources/base-system/systemd/src/shared/elf-util.h`
- **Purpose:** Public interface for dynamic ELF backend loading and forked ELF parsing.
- **Important symbols/config:** `parse_elf_object(...)` contract includes optional text output and two JSON metadata channels.
- **Dependencies:** forwards.
- **Integration role:** Small facade used by higher-level crash/diagnostic subsystems.
- **Risks:** Callers must handle `-EOPNOTSUPP` when elfutils is disabled.
- **Study notes:** Respect `fork_disable_dump` when avoiding recursive coredump loops.

## `sources/base-system/systemd/src/shared/enable-mempool.c`
- **Purpose:** Runtime gate for mempool feature via environment variable.
- **Important symbols/config:** `mempool_enabled()` caches `SYSTEMD_MEMPOOL` parse result; only true in main thread.
- **Dependencies:** env parsing + thread check.
- **Integration role:** Lightweight global toggle for memory pool behavior.
- **Risks:** Static cache means env changes after first call are ignored.
- **Study notes:** Thread restriction prevents non-main-thread activation surprises.

## `sources/base-system/systemd/src/shared/env-file-label.c`
- **Purpose:** SELinux-aware wrappers for writing env/vconsole config files with proper labeling.
- **Important symbols/config:** `write_env_file_label`, `write_vconsole_conf_label`; both prepare label, write, then clear label state.
- **Dependencies:** env-file I/O, locale setup path helper, SELinux utilities.
- **Integration role:** Ensures MAC context correctness for generated config files.
- **Risks:** Must always clear SELinux create context; code does this even on write failure.
- **Study notes:** Pattern is reusable for other labeled writes.

## `sources/base-system/systemd/src/shared/ethtool-link-mode.py`
- **Purpose:** Build helper script parsing preprocessed `linux/ethtool.h` enum to generate C mapping entries or XML table rows.
- **Important symbols/config:**
  - Mode flags: `--xml` vs default C output.
  - `OVERRIDES` normalizes names (e.g., `autoneg`).
  - Regex extracts `ETHTOOL_LINK_MODE_*_BIT` constants.
  - Sanity check: `assert len(entries) >= 99`.
- **Dependencies:** Python stdlib (`subprocess`, `shlex`, `re`), host C preprocessor, kernel headers.
- **Integration role:** Keeps link-mode name tables/docs aligned with kernel definitions.
- **Risks:** Regex/format assumptions can break if header enum formatting changes; hard assert may fail with unexpected older headers.
- **Study notes:** Inputs include configurable preprocessor command and include dirs, making it adaptable in build environments.

