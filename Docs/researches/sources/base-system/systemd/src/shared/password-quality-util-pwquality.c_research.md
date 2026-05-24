# Research: sources/base-system/systemd/src/shared/password-quality-util-pwquality.c

Source group: `group-008820-54d728bb356a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/shared/nss-util.h`
- Purpose: shared NSS-module glue header that standardizes exported NSS entrypoints and compatibility fallbacks across libc NSS ABI variants.
- Important symbols/configuration: `NSS_ENTRYPOINT_BEGIN` (sets up logging + blocks async signals), prototype macros (`NSS_GETHOSTBYNAME_PROTOTYPES`, `NSS_GETPW_PROTOTYPES`, etc.), fallback macros for legacy resolver behavior using `_res.options & DEPRECATED_RES_USE_INET6`, function-pointer typedefs for NSS dispatch.
- Dependencies: glibc NSS/POSIX headers (`<nss.h>`, `<netdb.h>`, `<pwd.h>`, `<grp.h>`, `<resolv.h>`), systemd signal/logging helpers.
- Integration role: lets individual `nss-systemd`-style modules define consistent exported symbols without repeating ABI signatures and fallback wrappers.
- Risks: macro-heavy API is easy to misuse; fallback logic depends on deprecated resolver flag semantics; signal masking scope must remain correct per entrypoint.
- Study notes: trace one concrete module using these macros to verify expansion and error/h_errno/TTL propagation.

## `sources/base-system/systemd/src/shared/numa-util.c`
- Purpose: NUMA policy validation/conversion/application helpers plus NUMA node/CPU mapping utilities.
- Important symbols/configuration: `numa_policy_is_valid()`, `numa_policy_to_mempolicy()`, `apply_numa_policy()`, `numa_node_get_cpus()`, `numa_to_cpu_set()`, `numa_get_node_from_cpu()`, `numa_mask_add_all()`, `mpol_table`.
- Dependencies: kernel mempolicy syscalls, sysfs `/sys/devices/system/node/*`, `CPUSet` helpers, parse/log/file IO utilities.
- Integration role: used by components that accept NUMA policy settings and must translate them to kernel bitmasks or derive CPU affinity from NUMA topology.
- Risks: sysfs enumeration assumptions (`d_type == DT_DIR`) and fallback-to-node0 behavior may mask topology issues; `maxnode = bits + 1` semantics must match kernel expectations.
- Study notes: confirm callers handle `-EOPNOTSUPP` (ENOSYS mempolicy) and treat debug-only parse failures during node scans appropriately.

## `sources/base-system/systemd/src/shared/numa-util.h`
- Purpose: public NUMA policy type and helper declarations.
- Important symbols/configuration: `NUMAPolicy`, `mpol_is_valid()`, `numa_policy_get_type()` defaulting logic (`type<0` infers preferred if nodes set), `numa_policy_reset()`.
- Dependencies: `<sys/mempolicy.h>`, `CPUSet`.
- Integration role: contract layer between config parsing/runtime policy application and `numa-util.c`.
- Risks: implicit type inference (`-1` handling) can surprise callers if `nodes` state is stale.
- Study notes: verify lifecycle of `NUMAPolicy.nodes` ownership and reset behavior in all parse/exec paths.

## `sources/base-system/systemd/src/shared/open-file.c`
- Purpose: parse/validate/serialize `OpenFile` spec strings (`path[:fdname[:flags]]`).
- Important symbols/configuration: `open_file_parse()`, `open_file_validate()`, `open_file_to_string()`, flag table (`read-only`, `append`, `truncate`, `graceful`).
- Dependencies: word extraction/escaping, path validation, fd-name validation, string-table mapping.
- Integration role: shared parser for CLI/unit config options describing files pre-opened/passed to services.
- Risks: strict separator rules reject extra colons; mutually-exclusive mode flags enforced; path must be absolute and valid.
- Study notes: round-trip test (`parse -> to_string`) is valuable, especially when `fdname` omitted and inferred from basename.

## `sources/base-system/systemd/src/shared/open-file.h`
- Purpose: `OpenFile` data model, flags, list linkage, and API declarations.
- Important symbols/configuration: `OpenFileFlag` bitmask and `_OPENFILE_MASK_PUBLIC`, `OpenFile` struct with intrusive list fields, `open_file_free_many()`.
- Dependencies: list macros, shared forward declarations.
- Integration role: used by parsers and execution code that accumulates multiple open-file directives.
- Risks: public mask enforcement requires future flags to be intentionally exposed.
- Study notes: inspect all writers/readers of `OpenFile.flags` to ensure new bits are validated.

## `sources/base-system/systemd/src/shared/options.c`
- Purpose: custom option parser supporting namespaces/groups, partial long-option matches, positional handling modes, and help-table generation.
- Important symbols/configuration: `option_parse()`, parser states (`INIT/RUNNING/STOPPING/DONE/FAILED`), `shift_arg()` argv reordering, ambiguity handler `partial_match_error()`, synopsis/help generators.
- Dependencies: logging, string/strv/table helpers, `Option` metadata from linker section.
- Integration role: common CLI parsing engine replacing ad hoc `getopt_long` usage with richer structured metadata.
- Risks: mutates `argv` in-place; partial-prefix matching can create ambiguity surprises; parser becomes invalid permanently after first error.
- Study notes: understand `positional_offset`/`optind` invariants and how STOPPING interacts with `--`.

## `sources/base-system/systemd/src/shared/options.h`
- Purpose: declares option metadata schema, parser state structs, and macros used to register options into `SYSTEMD_OPTIONS` linker section.
- Important symbols/configuration: `OptionFlags`, `Option`, `_OPTION(...)` macro family, namespace/group markers, common option macro presets, `OptionParser`.
- Dependencies: compiler/linker attributes (`_section_`, `_no_reorder_`, etc.), shared type forward decls.
- Integration role: declarative CLI option definitions consumed by `options.c`.
- Risks: relies on linker section ordering and careful namespace marker placement; macro misuse can silently break parser assumptions.
- Study notes: review how each binary’s `parse_argv` switch cases correspond to generated `.id` values.

## `sources/base-system/systemd/src/shared/osc-context.c`
- Purpose: builds OSC 3008 terminal context open/close sequences for boot/container/vm/chpriv/session/service scopes.
- Important symbols/configuration: `osc_context_open_*`, `osc_context_close()`, `osc_context_default_id()`, `osc_context_id_from_invocation_id()`, identity fields (`user`, `hostname`, `machineid`, `bootid`, `pid`, `pidfdid`, `comm`).
- Dependencies: id128 utilities, hostname/user/process helpers, terminal escape constants, pidfd inode ID lookup.
- Integration role: allows terminal-aware tooling to annotate nested execution contexts and later close them reliably.
- Risks: relies on terminals honoring OSC 3008; context close correctness depends on ID retention or deterministic regeneration rules.
- Study notes: check caller discipline for passing/closing `ret_context_id` and handling `SD_ID128_ALLF` sentinel behavior.

## `sources/base-system/systemd/src/shared/osc-context.h`
- Purpose: OSC context API declarations and cleanup helper.
- Important symbols/configuration: open functions per context type, `osc_context_closep()` cleanup inline, invocation-id mapping API.
- Dependencies: `sd-id128.h`.
- Integration role: stable interface for commands/services emitting OSC context markers.
- Risks: misuse of close helper with null/allf IDs can produce no-op vs regenerated close.
- Study notes: verify all call sites choose `ret_seq` vs immediate stdout emission paths appropriately.

## `sources/base-system/systemd/src/shared/output-mode.c`
- Purpose: maps `OutputMode` to JSON formatting flags and string names.
- Important symbols/configuration: `output_mode_to_json_format_flags()`, `output_mode_table`, lookup macro expansion.
- Dependencies: `sd-json` format flags, string-table infra.
- Integration role: central translation layer for CLI `--output=` style parsing and renderer behavior.
- Risks: non-JSON modes default to newline JSON flag in mapper; callers must guard with `OUTPUT_MODE_IS_JSON`.
- Study notes: audit consumers to ensure SSE/SEQ only used where stream framing is expected.

## `sources/base-system/systemd/src/shared/output-mode.h`
- Purpose: declares output mode enum, helper predicate, and shared output flag bits.
- Important symbols/configuration: `OutputMode`, `OUTPUT_MODE_IS_JSON()`, `OutputFlags` (log vs process-tree specific bits).
- Dependencies: shared forward decls, JSON flags typedef.
- Integration role: shared vocabulary across log printers and process tree formatters.
- Risks: mixing flags across output backends may yield ignored bits or inconsistent behavior.
- Study notes: map each `OutputFlags` bit to concrete renderer support in consuming modules.

## `sources/base-system/systemd/src/shared/pager.c`
- Purpose: pager lifecycle management (`pager_open/close`) with secure-mode handling and fallback pager execution.
- Important symbols/configuration: env vars `SYSTEMD_PAGER`, `PAGER`, `SYSTEMD_LESS`, `SYSTEMD_LESSCHARSET`, `SYSTEMD_PAGERSECURE`; global redirect state and `PidRef`; `show_man_page()`.
- Dependencies: process forking helpers, signal utilities, terminal detection, env/string/file helpers, `sd-login`.
- Integration role: wraps stdout/stderr through pager pipe for long CLI output while preserving secure behavior under privilege escalation.
- Risks: global mutable state (not thread-safe except main-thread guard), env parsing/security mode edge cases, signal handling differences when pager is `less` without `K`.
- Study notes: verify failure paths restore stdio correctly and don’t leave partial redirection.

## `sources/base-system/systemd/src/shared/pager.h`
- Purpose: pager API and flags declarations.
- Important symbols/configuration: `PagerFlags` (`PAGER_DISABLE`, `PAGER_JUMP_TO_END`), `pager_have()`, `show_man_page()`.
- Dependencies: shared forward types.
- Integration role: lightweight entry point for command tools to opt into pager behavior.
- Risks: callers must pair `pager_open()` and `pager_close()`.
- Study notes: inspect command entrypoints for consistent close on all exit paths.

## `sources/base-system/systemd/src/shared/pam-util.c`
- Purpose: PAM utility layer with dynamic symbol loading, PAM-aware logging wrappers, PAM data helpers, and cached sd-bus connection management.
- Important symbols/configuration: `pam_log_setup()`, `pam_syslog_errno()`, `pam_syslog_pam_error()`, `PamBusData` lifecycle, `pam_acquire_bus_connection()`, vararg getters, `pam_prompt_graceful()`, `pam_putenv_assign()`, `dlopen_libpam()`.
- Dependencies: Linux-PAM APIs, sd-bus, dlopen symbol loader, process/fd/string helpers.
- Integration role: shared foundation for systemd PAM modules to avoid direct hard-linking and centralize robust error handling.
- Risks: forked PAM session semantics around cached bus handles; PAM data destructor ordering; format-string safety around PAM error substitution.
- Study notes: examine module-specific `module_name` usage to prevent cache-key collisions.

## `sources/base-system/systemd/src/shared/pam-util.h`
- Purpose: PAM utility declarations/macros and exported dynamic symbol prototypes.
- Important symbols/configuration: `sym_pam_*` prototypes, `pam_debug_syslog*` macros, bus helper APIs, vararg convenience macros, conditional compilation under `HAVE_PAM`.
- Dependencies: PAM headers, `dlfcn-util`.
- Integration role: compile-time façade so modules can build with or without PAM and call resolved symbols uniformly.
- Risks: callers outside `#if HAVE_PAM` must not reference PAM-only APIs.
- Study notes: ensure sentinel-terminated vararg helpers are used via provided macros (`pam_get_item_many`, `pam_get_data_many`).

## `sources/base-system/systemd/src/shared/parse-argument.c`
- Purpose: shared command-line argument parsers for common typed options with consistent logging semantics.
- Important symbols/configuration: boolean/tristate/json/path/signal/machine/background parsers; return conventions (`parse_json_argument`: `0` help shown, `1` parsed).
- Dependencies: parse/path/signal/table/bus/hostname utilities.
- Integration role: reduces duplicated argument validation logic across many CLI tools.
- Risks: mixed return semantics require careful caller handling; `parse_path_argument()` frees previous pointer on success.
- Study notes: check each caller’s branching on `0/1/<0` for JSON/signal helpers.

## `sources/base-system/systemd/src/shared/parse-argument.h`
- Purpose: declarations for common CLI parse helpers.
- Important symbols/configuration: exported parse function prototypes and transport typing via `BusTransport`.
- Dependencies: shared forward declarations.
- Integration role: header-only contract for CLI modules.
- Risks: none beyond caller misuse of return semantics.
- Study notes: cross-reference with `parse-argument.c` comments for behavior expectations.

## `sources/base-system/systemd/src/shared/parse-helpers.c`
- Purpose: generic config parsing helpers for path validation, address-family sets, socket bind item parsing, and path-or-ignore config assignment.
- Important symbols/configuration: `path_simplify_and_warn()`, `parse_address_families()`, token parser chain in `parse_socket_bind_item()`, `config_parse_path_or_ignore()`.
- Dependencies: AF/protocol name maps, set implementation, path/mount/log/UTF-8 utilities.
- Integration role: reused by config-file parsers in multiple subsystems.
- Risks: parser chain in `parse_socket_bind_item()` is order-dependent and strict; API VFS checks controlled by flags can silently ignore invalid config when non-fatal.
- Study notes: test inversion semantics in `parse_address_families()` (`~` allowlist/denylist transitions).

## `sources/base-system/systemd/src/shared/parse-helpers.h`
- Purpose: declarations + flags enum for parse helper behavior.
- Important symbols/configuration: `PathSimplifyWarnFlags`, parser prototypes.
- Dependencies: shared forwards including `Set`.
- Integration role: shared parser contract for config modules.
- Risks: incompatible flag combinations are asserted in implementation.
- Study notes: validate flag usage at call sites to avoid assert-only failures in debug builds.

## `sources/base-system/systemd/src/shared/password-quality-util-passwdqc.c`
- Purpose: passwdqc backend for password suggestion and quality checking via runtime-loaded `libpasswdqc`.
- Important symbols/configuration: context allocator `pwqc_allocate_context()`, `suggest_passwords()`, `check_password_quality()`, `dlopen_passwdqc()`, `N_SUGGESTIONS` usage.
- Dependencies: passwdqc API, dlopen loader, secure memory/string helpers.
- Integration role: one selectable implementation behind `password-quality-util.h`.
- Risks: optional dependency behavior (`EOPNOTSUPP` treated as soft no-op in suggestions), configuration load failures only logged at debug.
- Study notes: compare quality-check result conventions (`1` good, `0` bad, `<0` internal error) across backends.

## `sources/base-system/systemd/src/shared/password-quality-util-passwdqc.h`
- Purpose: passwdqc backend API declarations.
- Important symbols/configuration: functions under `#if HAVE_PASSWDQC`, always-exported `dlopen_passwdqc()`.
- Dependencies: shared forwards.
- Integration role: included conditionally by umbrella header.
- Risks: build-time feature gating must align with implementation selection.
- Study notes: verify symbol exposure when both passwdqc and pwquality are available in build config.

## `sources/base-system/systemd/src/shared/password-quality-util-pwquality.c`
- Purpose: pwquality backend for password suggestion and quality checking via runtime-loaded `libpwquality`.
- Important symbols/configuration: `pwq_allocate_context()`, dictionary auto-disable helper `pwq_maybe_disable_dictionary()`, `suggest_passwords()`, `check_password_quality()`, `dlopen_pwquality()`.
- Dependencies: pwquality API, optional config file, access checks, dynamic loading.
- Integration role: alternative backend selected when `HAVE_PWQUALITY` and passwdqc not selected.
- Risks: dictionary-path existence issues alter behavior; auxerror handling depends on library-provided diagnostics.
- Study notes: understand why missing dictionary downgrades policy (better availability vs strict quality).

## `sources/base-system/systemd/src/shared/password-quality-util-pwquality.h`
- Purpose: pwquality backend API declarations.
- Important symbols/configuration: backend functions under `#if HAVE_PWQUALITY`, `dlopen_pwquality()`.
- Dependencies: shared forwards.
- Integration role: conditionally re-exported by umbrella quality header.
- Risks: same build gating caveats as passwdqc header.
- Study notes: ensure callers only include umbrella header unless backend-specific behavior is needed.

## `sources/base-system/systemd/src/shared/password-quality-util.h`
- Purpose: backend-selection façade for password quality APIs.
- Important symbols/configuration: `N_SUGGESTIONS`, compile-time dispatch to passwdqc/pwquality, fallback inline stubs when neither library is enabled.
- Dependencies: backend headers and `HAVE_*` feature macros.
- Integration role: single include for consumers, hiding backend differences.
- Risks: fallback `check_password_quality()` always returns good; policy enforcement depends entirely on build features.
- Study notes: confirm distro build flags to know whether checks are real or stubbed.

## `sources/base-system/systemd/src/shared/pcre2-util.c`
- Purpose: dynamic PCRE2 loader plus pattern compile/match wrappers with logging and case-mode policy.
- Important symbols/configuration: `dlopen_pcre2()`, `pattern_compile_and_log()`, `pattern_matches_and_log()`, hash ops for `pcre2_code`.
- Dependencies: PCRE2 API (runtime-resolved), hash/log utilities.
- Integration role: provides regex capability without hard runtime dependency and with consistent diagnostics.
- Risks: `PATTERN_COMPILE_CASE_AUTO` heuristic infers case-sensitivity from presence of uppercase class matches; may not match user expectation for complex Unicode patterns.
- Study notes: inspect callers for correct `size` passed to matcher and optional `ret_ovec` interpretation.

## `sources/base-system/systemd/src/shared/pcre2-util.h`
- Purpose: PCRE2 wrapper declarations with compile-time fallback type stubs.
- Important symbols/configuration: `PatternCompileCase`, cleanup funcs, `pcre2_code_hash_ops_free`, dlopen and match APIs.
- Dependencies: conditional inclusion of `<pcre2.h>` with `PCRE2_CODE_UNIT_WIDTH 8`.
- Integration role: stable regex API used by higher-level filtering components.
- Risks: non-PCRE2 builds only support null-safe stubs; callers must handle `-EOPNOTSUPP`.
- Study notes: track where hash ops are used to cache compiled regex safely.

## `sources/base-system/systemd/src/shared/pcrextend-util.c`
- Purpose: builds canonical measurement “words” for PCR/NvPCR extension events and can send extend requests via varlink.
- Important symbols/configuration: `pcrextend_file_system_word()`, `pcrextend_machine_id_word()`, `pcrextend_product_id_word()`, `pcrextend_verity_word()/now()`, `pcrextend_imds_userdata_word()/now()`, `IMDS_USERDATA_TRUNCATED_MAX`.
- Dependencies: blkid/device probing, mount/path chasing, id128, PKCS#7 signer extraction, hashing/base64/hex, TPM2 varlink endpoint.
- Integration role: shared attestation formatting and extension client logic for systemd measured-boot related flows.
- Risks: behavior depends on optional TPM2/blkid support; varlink error mapping can return generic failures; encoded strings rely on escaping to avoid delimiter ambiguity.
- Study notes: verify event field choices (`eventType`, PCR index/NvPCR name) against policy in the varlink service implementation.

## `sources/base-system/systemd/src/shared/pcrextend-util.h`
- Purpose: declarations for PCR extension word builders and immediate extension calls.
- Important symbols/configuration: API split between pure word construction and side-effecting `*_now` calls.
- Dependencies: `<sys/uio.h>` for iovec.
- Integration role: keeps measurement data generation reusable even when no TPM extension is performed immediately.
- Risks: callers must validate iovec contents/ownership lifetime.
- Study notes: use word-only APIs in tests to avoid TPM/varlink dependency.

## `sources/base-system/systemd/src/shared/pe-binary.c`
- Purpose: PE/COFF parsing utilities plus Authenticode-style hashing, checksum calculation, and UKI section hashing.
- Important symbols/configuration: header/section loaders (`pe_load_headers`, `pe_load_sections`), section accessors, type checks (`pe_is_uki`, `pe_is_addon`, `pe_is_native`), `pe_hash()`, `pe_checksum()`, `uki_hash()`.
- Dependencies: PE structs, endian helpers, file/stat/pread, sorting, OpenSSL (hash/checksum/UKI hash paths).
- Integration role: core binary-inspection logic for boot artifacts (UKI/add-ons) and signature/hash validation flows.
- Risks: strict format checks may reject malformed-but-loadable files; hash logic depends on exact Authenticode region rules and section ordering; large-file/short-read handling must remain robust.
- Study notes: map each hash region in `pe_hash()` against Authenticode spec comments; verify callers choose `VirtualSize` vs `SizeOfRawData` semantics consistently.

## `sources/base-system/systemd/src/shared/pe-binary.h`
- Purpose: PE/COFF structure definitions, helper macros, and API declarations.
- Important symbols/configuration: packed `IMAGE_*` structs, optional-header union for PE32/PE32+, `PE_HEADER_OPTIONAL_FIELD*` macros, `IMAGE_DATA_DIRECTORY_INDEX_CERTIFICATION_TABLE`, EFI subsystem constant.
- Dependencies: sparse endian types, UKI section enum (`uki.h`).
- Integration role: typed foundation for PE parsing/hashing code and any consumer needing section/header introspection.
- Risks: packed struct and endian conversions require careful field access discipline; macro-based field selection can hide width differences.
- Study notes: review all consumers for correct `leXXtoh` usage and bounds validation before pointer arithmetic.

