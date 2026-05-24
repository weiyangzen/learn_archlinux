# Research: sources/base-system/systemd/src/analyze/analyze-service-watchdogs.c

Source group: `group-008575-df12b55ea0ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/analyze/analyze-architectures.c`
- **Purpose:** Implements `systemd-analyze architectures`, listing architecture IDs/names and whether each is native/uname/secondary/foreign.
- **Key symbols/config:** `add_arch()`, `verb_architectures()`, `native_architecture()`, `uname_architecture()`, optional `ARCHITECTURE_SECONDARY`, `arg_json_format_flags`, `arg_pager_flags`, `arg_legend`.
- **Dependencies/integration:** Uses architecture conversion helpers, `Table` formatting/printing, and shared analyze CLI globals; integrated as a verb handler.
- **Risks/study notes:** Behavior depends on build-time `ARCHITECTURE_SECONDARY`; positional args accept aliases (`native`, `uname`, `secondary`) and raw names; unknown names fail hard.

### `sources/base-system/systemd/src/analyze/analyze-architectures.h`
- **Purpose:** Declares `verb_architectures(...)` for command registration.
- **Integration role:** Thin interface layer consumed by analyze command dispatch.
- **Study note:** No logic; ABI surface is only the verb signature.

### `sources/base-system/systemd/src/analyze/analyze-blame.c`
- **Purpose:** Implements boot-time “blame” output (slowest units first).
- **Key symbols/config:** `verb_blame()`, `acquire_bus()`, `acquire_time_data(..., require_finished=false)`, table sort/reverse on time column.
- **Dependencies/integration:** Depends on sd-bus and `analyze-time-data` unit timing acquisition; prints through common table/pager paths.
- **Risks/study notes:** Skips units with `u->time <= 0`; accuracy is bounded by available manager timing data.

### `sources/base-system/systemd/src/analyze/analyze-blame.h`
- **Purpose:** Declares `verb_blame(...)`.
- **Integration role:** Export for analyze verb table.

### `sources/base-system/systemd/src/analyze/analyze-calendar.c`
- **Purpose:** Parses calendar expressions, normalizes them, and computes next elapses/iterations.
- **Key symbols/config:** `test_calendar_one()`, `verb_calendar()`, `calendar_spec_from_string()`, `calendar_spec_next_usec()`, `arg_iterations`, `arg_base_time`.
- **Dependencies/integration:** Uses `calendarspec` and time utilities; output via vertical `Table`.
- **Risks/study notes:** Handles `-ENOENT` as “never”; UTC row shown only outside UTC timezone; parse errors include `time_parsing_hint()` for user guidance.

### `sources/base-system/systemd/src/analyze/analyze-calendar.h`
- **Purpose:** Declares `verb_calendar(...)`.
- **Integration role:** Analyze subcommand entry point declaration.

### `sources/base-system/systemd/src/analyze/analyze-capability.c`
- **Purpose:** Lists Linux capabilities or decodes a capability bitmask.
- **Key symbols/config:** `verb_capabilities()`, `table_add_capability()`, `arg_capability == CAPABILITY_MASK`, `cap_last_cap()`, `CAP_LAST_CAP`.
- **Dependencies/integration:** Uses capability name/number mapping libs and parse helpers; shared table output.
- **Risks/study notes:** Mask path validates unknown high bits against kernel/compile-time max; input parsing is strict (`safe_atoux64`, capability name lookup).

### `sources/base-system/systemd/src/analyze/analyze-capability.h`
- **Purpose:** Declares `verb_capabilities(...)`.
- **Integration role:** Exported analyze verb signature.

### `sources/base-system/systemd/src/analyze/analyze-cat-config.c`
- **Purpose:** Implements config-file concatenation/inspection for known systemd config roots.
- **Key symbols/config:** `verb_cat_config()`, absolute path prefix check via `CONF_PATHS("")`, `conf_files_cat(..., CAT_FORMAT_HAS_SECTIONS)`.
- **Dependencies/integration:** Uses pager and config path utilities; integrates with global `arg_root`, `arg_cat_flags`.
- **Risks/study notes:** Rejects absolute paths outside known prefixes; prints separators between multiple targets.

### `sources/base-system/systemd/src/analyze/analyze-cat-config.h`
- **Purpose:** Declares `verb_cat_config(...)`.
- **Integration role:** Analyze command interface.

### `sources/base-system/systemd/src/analyze/analyze-chid.c`
- **Purpose:** Computes and displays CHIDs from SMBIOS fields plus optional EDID panel extension.
- **Key symbols/config:** `verb_chid()`, `smbios_fields_acquire()`, `edid_parse()/edid_search()`, `parse_chid_type()`, `chid_calculate()`, `add_chid()`, legend generation.
- **Dependencies/integration:** Heavy integration with SMBIOS sysfs, DRM device enumeration (`sd-device`), EDID parsing, EFI GUID conversion, CHID tables.
- **Risks/study notes:** Fails in containers by design; EDID extension skipped on zero/multiple monitors unless explicit `--drm-device`; strict input formatting checks (newline expectations, BIOS split parsing) can hard-fail malformed firmware data.

### `sources/base-system/systemd/src/analyze/analyze-chid.h`
- **Purpose:** Declares `verb_chid(...)`.
- **Integration role:** Public verb declaration.

### `sources/base-system/systemd/src/analyze/analyze-compare-versions.c`
- **Purpose:** Compares two version strings, optionally with explicit operator/pattern semantics.
- **Key symbols/config:** `verb_compare_versions()`, `strverscmp_improved()`, `parse_compare_operator(..., COMPARE_ALLOW_TEXTUAL)`, `version_or_fnmatch_compare()`.
- **Dependencies/integration:** Uses version/string compare utilities; CLI exit codes mimic `rpmdev-vercmp` in 3-arg mode.
- **Risks/study notes:** Invalid version chars only warn (not fail); 3-arg mode returns `11/12/0`, 4-arg mode returns success/failure predicate.

### `sources/base-system/systemd/src/analyze/analyze-compare-versions.h`
- **Purpose:** Declares `verb_compare_versions(...)`.
- **Integration role:** Analyze dispatcher hook.

### `sources/base-system/systemd/src/analyze/analyze-condition.c`
- **Purpose:** Evaluates unit `Condition*`/`Assert*` expressions, either ad-hoc from CLI lines or from a loaded unit.
- **Key symbols/config:** `parse_condition()`, `verify_conditions()`, `condition_test_list()`, custom `log_helper()` attaching unit context.
- **Dependencies/integration:** Uses manager test-run path (`manager_new/startup`), unit loading helpers, condition parsers from fragment loader.
- **Risks/study notes:** Returns failure (`-EIO`) when asserts/conditions fail; ad-hoc parser requires `key=value` and chooses path-vs-string parser by condition type.

### `sources/base-system/systemd/src/analyze/analyze-condition.h`
- **Purpose:** Declares `verb_condition(...)`.
- **Integration role:** Verb entry declaration.

### `sources/base-system/systemd/src/analyze/analyze-critical-chain.c`
- **Purpose:** Prints critical dependency chain timing tree for a target/unit.
- **Key symbols/config:** `verb_critical_chain()`, global `unit_times_hashmap`, recursive `list_dependencies_one()`, `arg_fuzz` thresholding.
- **Dependencies/integration:** Pulls unit times/boot times via sd-bus helpers; reads `After` dependencies and prints glyph tree.
- **Risks/study notes:** Recursion/cycle handling uses visited unit list and prints `...`; static global hashmap lifetime is process-wide (static destructor registered).

### `sources/base-system/systemd/src/analyze/analyze-critical-chain.h`
- **Purpose:** Declares `verb_critical_chain(...)`.
- **Integration role:** Analyze command surface.

### `sources/base-system/systemd/src/analyze/analyze-dlopen-metadata.c`
- **Purpose:** Extracts `.note.dlopen` metadata from ELF objects.
- **Key symbols/config:** `verb_dlopen_metadata()`, `chase_and_open()`, `parse_elf_object(..., ret_dlopen_metadata)`, table/json output paths.
- **Dependencies/integration:** ELF parser + JSON variant utilities; supports root prefixing via `arg_root`.
- **Risks/study notes:** Returns `ENODATA` if section absent; table output assumes expected JSON schema keys (`feature`, `description`, `soname`, `priority`).

### `sources/base-system/systemd/src/analyze/analyze-dlopen-metadata.h`
- **Purpose:** Declares `verb_dlopen_metadata(...)`.
- **Integration role:** Verb declaration header.

### `sources/base-system/systemd/src/analyze/analyze-dot.c`
- **Purpose:** Emits Graphviz DOT graph of unit dependencies (`After`, `Requires`, `Wants`, etc.).
- **Key symbols/config:** `verb_dot()`, `graph_one_property()`, `expand_patterns()`, `arg_dot` mode and from/to pattern filters.
- **Dependencies/integration:** Uses bus unit listing/property fetch and glob matching helpers; writes raw DOT to stdout.
- **Risks/study notes:** Non-glob input is expanded to canonical unit ID, potentially adding extra match terms; output may be large and unbounded on big systems.

### `sources/base-system/systemd/src/analyze/analyze-dot.h`
- **Purpose:** Declares `verb_dot(...)`.
- **Integration role:** Exposes DOT verb function.

### `sources/base-system/systemd/src/analyze/analyze-dump.c`
- **Purpose:** Dumps manager/unit internal state, optionally filtered by unit patterns.
- **Key symbols/config:** `dump_string()/dump_fd()`, `dump_patterns_*()`, `mangle_patterns()`, FD-capability probing via `sd_bus_can_send`.
- **Dependencies/integration:** D-Bus manager methods (`Dump*`, `DumpUnitsMatchingPatterns*`), pager, unit-name mangling.
- **Risks/study notes:** Graceful fallback from FD method for old/limited managers; pattern mangling defaults toward `.service` glob semantics.

### `sources/base-system/systemd/src/analyze/analyze-dump.h`
- **Purpose:** Declares `verb_dump(...)`.
- **Integration role:** Verb registration declaration.

### `sources/base-system/systemd/src/analyze/analyze-exit-status.c`
- **Purpose:** Lists/decodes systemd exit status names and classes.
- **Key symbols/config:** `verb_exit_status()`, `exit_status_from_string()`, `exit_status_mappings[]`, `exit_status_class()`.
- **Dependencies/integration:** Pure mapping + table rendering using shared globals for pager/json/legend.
- **Risks/study notes:** Input statuses validated strictly; no deduping for repeated arguments.

### `sources/base-system/systemd/src/analyze/analyze-exit-status.h`
- **Purpose:** Declares `verb_exit_status(...)`.
- **Integration role:** Analyze command interface.

### `sources/base-system/systemd/src/analyze/analyze-fdstore.c`
- **Purpose:** Dumps per-service fdstore content from PID 1 via D-Bus.
- **Key symbols/config:** `verb_fdstore()`, `dump_fdstore()`, manager method `DumpUnitFileDescriptorStore`, tuple schema `(suuutuusu)`.
- **Dependencies/integration:** Unit name mangling, sd-bus tuple parsing, mode/dev/inode table columns.
- **Risks/study notes:** Relies on precise D-Bus payload layout; empty fdstore logs informational message unless JSON mode.

### `sources/base-system/systemd/src/analyze/analyze-fdstore.h`
- **Purpose:** Declares `verb_fdstore(...)`.
- **Integration role:** Public verb declaration.

### `sources/base-system/systemd/src/analyze/analyze-filesystems.c`
- **Purpose:** Shows predefined filesystem groups and compares against kernel-available filesystems.
- **Key symbols/config:** `verb_filesystems()`, `dump_filesystem_set()`, `load_available_kernel_filesystems()`, `filesystem_set_remove()`.
- **Dependencies/integration:** Requires `HAVE_LIBBPF`; reads `/proc/filesystems`; uses `filesystem_sets` catalog and fs-type magic mappings.
- **Risks/study notes:** If `/proc/filesystems` unavailable, unlisted section omitted with notice; alias handling intentionally suppresses non-primary names in “ungrouped”.

### `sources/base-system/systemd/src/analyze/analyze-filesystems.h`
- **Purpose:** Declares `verb_filesystems(...)`.
- **Integration role:** Analyze verb export.

### `sources/base-system/systemd/src/analyze/analyze-has-tpm2.c`
- **Purpose:** Provides TPM2 presence check and detailed TPM2 vendor identification.
- **Key symbols/config:** `verb_has_tpm2()`, `verb_identify_tpm2()`, `tpm2_context_new_or_warn()`, `tpm2_get_vendor_info()`, `HAVE_TPM2`.
- **Dependencies/integration:** TPM2 utility layer + table rendering; date conversion from TPM spec year/day fields.
- **Risks/study notes:** Feature-gated at build time; partial/invalid vendor fields are conditionally omitted; spec-date conversion failures are non-fatal debug logs.

### `sources/base-system/systemd/src/analyze/analyze-has-tpm2.h`
- **Purpose:** Declares TPM2-related verbs.
- **Integration role:** Exposes `verb_has_tpm2` and `verb_identify_tpm2`.

### `sources/base-system/systemd/src/analyze/analyze-image-policy.c`
- **Purpose:** Parses/displays image partition security policies in normalized table form.
- **Key symbols/config:** `verb_image_policy()`, built-in policy aliases (`@sysext`, `@container`, etc.), `table_add_designator_line()`.
- **Dependencies/integration:** Uses image-policy parser/formatter and partition designator/flag enums.
- **Risks/study notes:** Color semantics encode risk posture; “magic @aliases” explicitly noted as not stable API.

### `sources/base-system/systemd/src/analyze/analyze-image-policy.h`
- **Purpose:** Declares `verb_image_policy(...)`.
- **Integration role:** Analyze verb declaration.

### `sources/base-system/systemd/src/analyze/analyze-inspect-elf.c`
- **Purpose:** Inspects ELF/package metadata (including coredump module metadata) and prints table or JSON.
- **Key symbols/config:** `analyze_elf()`, `verb_elf_inspection()`, `parse_elf_object(..., stacktrace, package_metadata)`.
- **Dependencies/integration:** ELF parser, JSON iteration helpers, table vertical output, pager.
- **Risks/study notes:** Metadata schema is traversed dynamically; coredump stacktrace appended only when ELF type says `coredump`.

### `sources/base-system/systemd/src/analyze/analyze-inspect-elf.h`
- **Purpose:** Declares `verb_elf_inspection(...)`.
- **Integration role:** Header-level verb interface.

### `sources/base-system/systemd/src/analyze/analyze-log-control.c`
- **Purpose:** Gets/sets log level/target-style controls through shared log-control helper.
- **Key symbols/config:** `verb_log_control()`, `verb_log_control_common(...)`, argc assertion `1 or 2`.
- **Dependencies/integration:** Requires bus connection to `org.freedesktop.systemd1`; reuses generic verb-log-control implementation.
- **Risks/study notes:** Minimal wrapper; behavior mostly defined in shared `verb-log-control` code.

### `sources/base-system/systemd/src/analyze/analyze-log-control.h`
- **Purpose:** Declares `verb_log_control(...)`.
- **Integration role:** Analyze command export.

### `sources/base-system/systemd/src/analyze/analyze-malloc.c`
- **Purpose:** Requests malloc info blobs from D-Bus services implementing `org.freedesktop.MemoryAllocation1`.
- **Key symbols/config:** `verb_malloc()`, `dump_malloc_info()`, default service `org.freedesktop.systemd1`, `sd_bus_can_send(...UNIX_FD)`.
- **Dependencies/integration:** Requires FD passing over bus; output via `bus_message_dump_fd`.
- **Risks/study notes:** Hard-fails if bus cannot receive FDs; validates service-name syntax before invoking.

### `sources/base-system/systemd/src/analyze/analyze-malloc.h`
- **Purpose:** Declares `verb_malloc(...)`.
- **Integration role:** Verb signature header.

### `sources/base-system/systemd/src/analyze/analyze-nvpcrs.c`
- **Purpose:** Lists NvPCR definitions and (if TPM2 available) current values/index/priority.
- **Key symbols/config:** `verb_nvpcrs()`, `add_nvpcr_to_table()`, `tpm2_nvpcr_read()`, `.nvpcr` discovery via `conf_files_list_nulstr`.
- **Dependencies/integration:** TPM2 utility layer and config-file search paths (`CONF_PATHS_NULSTR("nvpcr")`).
- **Risks/study notes:** Degrades to metadata-only view when TPM2 not fully supported; build-time gated by `HAVE_TPM2`.

### `sources/base-system/systemd/src/analyze/analyze-nvpcrs.h`
- **Purpose:** Declares `verb_nvpcrs(...)`.
- **Integration role:** Analyze verb declaration.

### `sources/base-system/systemd/src/analyze/analyze-pcrs.c`
- **Purpose:** Displays TPM PCR indices, names, and current digest values (if kernel + TPM support present).
- **Key symbols/config:** `verb_pcrs()`, `get_pcr_alg()` probing `/sys/class/tpm/tpm0/pcr-*`, `get_current_pcr()`, `add_pcr_to_table()`.
- **Dependencies/integration:** Sysfs reads + hex decode; TPM2 index name mapping.
- **Risks/study notes:** If no readable kernel PCR interface, hash column is hidden; default loop only across `_TPM2_PCR_INDEX_MAX_DEFINED`.

### `sources/base-system/systemd/src/analyze/analyze-pcrs.h`
- **Purpose:** Declares `verb_pcrs(...)`.
- **Integration role:** Header export for command wiring.

### `sources/base-system/systemd/src/analyze/analyze-plot.c`
- **Purpose:** Produces boot timeline output as SVG (default) or tabular/JSON timing data.
- **Key symbols/config:** `verb_plot()`, `produce_plot_as_svg()`, `produce_plot_as_text()`, timing scalars `SCALE_X/SCALE_Y`, host info mapping.
- **Dependencies/integration:** Uses boot/unit timing acquisition, bus property mapping, SVG text generation with dependency tooltips.
- **Risks/study notes:** Output size can grow significantly with many units; layout heuristics for text width are approximate; timing normalization (`limit_times_to_boot`) mutates in-memory unit times for rendering consistency.

### `sources/base-system/systemd/src/analyze/analyze-plot.h`
- **Purpose:** Declares `verb_plot(...)`.
- **Integration role:** Analyze verb API surface.

### `sources/base-system/systemd/src/analyze/analyze-security.c`
- **Purpose:** Core implementation of `systemd-analyze security`, scoring service hardening exposure from runtime unit properties or offline unit files.
- **Key symbols/config:** `SecurityInfo` struct, large `security_assessor_table[]`, `assess()` weighted scoring, `acquire_security_info()` (D-Bus), `offline_security_checks()` (manager test-run), JSON policy overrides (`arg_security_policy`).
- **Dependencies/integration:** Broad integration across sd-bus, unit parsing/manager internals, seccomp/capability/cgroup/network filters, table/json output; supports online/offline modes and threshold-based non-zero erroring.
- **Risks/study notes:** Very policy-sensitive; weights/ranges/descriptions can be overridden by JSON and materially change results; many NA/heuristic branches (e.g., default-dependencies-only checks, seccomp availability, service type filters) require careful interpretation when comparing scores across environments.

### `sources/base-system/systemd/src/analyze/analyze-security.h`
- **Purpose:** Declares flags (`AnalyzeSecurityFlags`) and `verb_security(...)`.
- **Integration role:** Shared flag contract for internal security-analysis call paths.

### `sources/base-system/systemd/src/analyze/analyze-service-watchdogs.c`
- **Purpose:** Gets or sets manager-wide `ServiceWatchdogs` runtime property.
- **Key symbols/config:** `verb_service_watchdogs()`, `bus_get_property_trivial()`, `bus_set_property()`, `parse_boolean()`.
- **Dependencies/integration:** D-Bus manager property access using shared locator/util helpers.
- **Risks/study notes:** Two-mode behavior by argc (query vs mutate); setting path validates boolean string strictly.

### `sources/base-system/systemd/src/analyze/analyze-service-watchdogs.h`
- **Purpose:** Declares `verb_service_watchdogs(...)`.
- **Integration role:** Analyze verb declaration.

### `sources/base-system/systemd/src/analyze/analyze-smbios11.c`
- **Purpose:** Reads and prints SMBIOS Type 11 OEM strings.
- **Key symbols/config:** `verb_smbios11()`, loop over `read_smbios11_field()`, NUL-split parsing, escaping via `cescape_length()`.
- **Dependencies/integration:** SMBIOS reader utility and logging/glyph helpers.
- **Risks/study notes:** Handles truncated/incomplete fields with ellipsis marker; skips empty strings; logs count unless quiet.

### `sources/base-system/systemd/src/analyze/analyze-smbios11.h`
- **Purpose:** Declares `verb_smbios11(...)`.
- **Integration role:** Command registration header.

### `sources/base-system/systemd/src/analyze/analyze-srk.c`
- **Purpose:** Exports TPM2 SRK public area in marshaled binary form to stdout.
- **Key symbols/config:** `verb_srk()`, `tpm2_get_srk()`, `tpm2_marshal_public()`, TTY safety guard.
- **Dependencies/integration:** TPM2 ESAPI wrappers and output flushing utility.
- **Risks/study notes:** Refuses binary write to TTY (requires redirection); build-time TPM2 gating and runtime “no SRK” handling are explicit error paths.

### `sources/base-system/systemd/src/analyze/analyze-srk.h`
- **Purpose:** Declares `verb_srk(...)`.
- **Integration role:** Header-level exposure of SRK verb.

