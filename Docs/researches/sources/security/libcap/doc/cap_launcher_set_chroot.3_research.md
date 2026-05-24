# Research: sources/security/libcap/doc/cap_launcher_set_chroot.3

Source group: `group-026758-e80ba087bfaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/libcap/doc/Makefile`
- **Purpose:** Build/install orchestration for libcap/libpsx manpage docs, plus optional HTML generation.
- **Important symbols/config:** `MAN1S/MAN3S/MAN5S/MAN7S/MAN8S`, aggregated `MANS`; includes `$(topdir)/Make.Rules`; uses `FAKEROOT`, `MANDIR`, `LOCALCLEAN`, `BUILD_EGREP`.
- **Dependencies/integration:** Depends on `groff`, `install`, shell loop logic; `html` target skips `.so` redirect pages via grep.
- **Risks/study notes:** Install loop relies on alternating “destination then file” pattern and shell `case`; fragile if list shape changes. `test/sudotest` are placeholders only.

### `sources/security/libcap/doc/__psx_syscall.3`
- **Purpose:** Manpage alias.
- **Important symbols/config:** `.so man3/libpsx.3`.
- **Integration/risk:** Delegates all semantics to `libpsx(3)`; broken if target path/name changes.

### `sources/security/libcap/doc/cap_clear.3`
- **Purpose:** Canonical API doc for in-memory `cap_t` manipulation primitives.
- **Important symbols/config:** `cap_clear`, `cap_clear_flag`, `cap_get_flag`, `cap_set_flag`, `cap_fill_flag`, `cap_fill`, `cap_compare`, `cap_max_bits`; types `cap_value_t`, `cap_flag_t`, `cap_flag_value_t`; macro `CAP_DIFFERS`.
- **Dependencies/integration:** Core dependency for most higher-level capability workflows before `cap_set_proc`/`cap_set_file`.
- **Risks/study notes:** `cap_max_bits()` is kernel-driven at runtime (can exceed compile-time named set); validate capability indexes and handle `EINVAL`.

### `sources/security/libcap/doc/cap_clear_flag.3`
- **Purpose:** Alias page for `cap_clear_flag`.
- **Important symbols/config:** `.so man3/cap_clear.3`.
- **Integration/risk:** Canonical behavior lives in `cap_clear(3)`.

### `sources/security/libcap/doc/cap_compare.3`
- **Purpose:** Alias page for `cap_compare`.
- **Important symbols/config:** `.so man3/cap_clear.3`.
- **Integration/risk:** Compare semantics and `CAP_DIFFERS` details are in canonical page.

### `sources/security/libcap/doc/cap_copy_ext.3`
- **Purpose:** Canonical doc for internal↔external `cap_t` serialization.
- **Important symbols/config:** `cap_size`, `cap_copy_ext`, `cap_copy_int`, `cap_copy_int_check`; errors include `ERANGE`, `ENOMEM`, `EINVAL`.
- **Dependencies/integration:** Used for persistence/transport of capability sets and compatibility across process boundaries.
- **Risks/study notes:** `cap_copy_int()` expects data emitted by `cap_copy_ext()`; prefer `_check` variant when input length is untrusted.

### `sources/security/libcap/doc/cap_copy_int.3`
- **Purpose:** Alias page for `cap_copy_int`.
- **Important symbols/config:** `.so man3/cap_copy_ext.3`.
- **Integration/risk:** Use canonical page for ABI/size semantics.

### `sources/security/libcap/doc/cap_copy_int_check.3`
- **Purpose:** Alias page for `cap_copy_int_check`.
- **Important symbols/config:** `.so man3/cap_copy_ext.3`.
- **Integration/risk:** Safety rationale (length check) is documented in canonical page.

### `sources/security/libcap/doc/cap_drop_bound.3`
- **Purpose:** Alias page for bounding-set drop API.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Privilege requirements (`CAP_SETPCAP`) documented in process manpage.

### `sources/security/libcap/doc/cap_dup.3`
- **Purpose:** Alias page for `cap_dup`.
- **Important symbols/config:** `.so man3/cap_init.3`.
- **Integration/risk:** Memory ownership and duplication semantics in canonical storage-management page.

### `sources/security/libcap/doc/cap_fill.3`
- **Purpose:** Alias page for `cap_fill`.
- **Important symbols/config:** `.so man3/cap_clear.3`.
- **Integration/risk:** Vector-copy behavior defined in canonical manipulation doc.

### `sources/security/libcap/doc/cap_fill_flag.3`
- **Purpose:** Alias page for `cap_fill_flag`.
- **Important symbols/config:** `.so man3/cap_clear.3`.
- **Integration/risk:** Flag-copy semantics centralized in canonical doc.

### `sources/security/libcap/doc/cap_free.3`
- **Purpose:** Alias page for `cap_free`.
- **Important symbols/config:** `.so man3/cap_init.3`.
- **Integration/risk:** Memory lifecycle for `cap_t` and libcap strings in canonical page.

### `sources/security/libcap/doc/cap_from_name.3`
- **Purpose:** Alias page for capability name/index conversion.
- **Important symbols/config:** `.so man3/cap_from_text.3`.
- **Integration/risk:** Unknown capability handling described in canonical text-conversion page.

### `sources/security/libcap/doc/cap_from_text.3`
- **Purpose:** Canonical text↔`cap_t` conversion doc and usage example.
- **Important symbols/config:** `cap_from_text`, `cap_to_text`, `cap_from_name`, `cap_to_name`; references `cap_text_formats(7)`.
- **Dependencies/integration:** Critical parser/formatter layer used by CLI tools (`setcap`, `getcap`, `capsh`) and app config flows.
- **Risks/study notes:** Parser rejects contradictory flag clauses; always `cap_free()` returned objects/strings.

### `sources/security/libcap/doc/cap_func_launcher.3`
- **Purpose:** Alias page for function-based launcher constructor.
- **Important symbols/config:** `.so man3/cap_launch.3`.
- **Integration/risk:** Full launch lifecycle is in `cap_launch(3)`.

### `sources/security/libcap/doc/cap_get_ambient.3`
- **Purpose:** Alias page for ambient capability read API.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Ambient support/kernel constraints are process-page content.

### `sources/security/libcap/doc/cap_get_bound.3`
- **Purpose:** Alias page for bounding-set query API.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Use canonical page for `CAP_IS_SUPPORTED` behavior.

### `sources/security/libcap/doc/cap_get_fd.3`
- **Purpose:** Alias page for fd-based file capability read.
- **Important symbols/config:** `.so man3/cap_get_file.3`.
- **Integration/risk:** File capability constraints and effective-bit behavior in canonical file page.

### `sources/security/libcap/doc/cap_get_file.3`
- **Purpose:** Canonical file capability read/write API doc.
- **Important symbols/config:** `cap_get_file`, `cap_set_file`, `cap_get_fd`, `cap_set_fd`, `cap_get_nsowner`, `cap_set_nsowner`.
- **Dependencies/integration:** Integrates with VFS file xattrs and user-namespace rootuid metadata.
- **Risks/study notes:** Undefined behavior on non-regular files; writes require `CAP_SETFCAP` plus owner/`CAP_FOWNER`; Linux effective file bit maps to all permitted/inheritable flags.

### `sources/security/libcap/doc/cap_get_flag.3`
- **Purpose:** Alias page for flag query API.
- **Important symbols/config:** `.so man3/cap_clear.3`.
- **Integration/risk:** Flag semantics centralized in manipulation page.

### `sources/security/libcap/doc/cap_get_mode.3`
- **Purpose:** Alias page for libcap mode query.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Mode interpretation and `UNCERTAIN` states in canonical process doc.

### `sources/security/libcap/doc/cap_get_nsowner.3`
- **Purpose:** Alias page for namespace rootuid getter.
- **Important symbols/config:** `.so man3/cap_get_file.3`.
- **Integration/risk:** Only affects file-write behavior; details in canonical file page.

### `sources/security/libcap/doc/cap_get_pid.3`
- **Purpose:** Alias page for querying another process’s capabilities.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** PID/user namespace caveats in canonical process page.

### `sources/security/libcap/doc/cap_get_proc.3`
- **Purpose:** Canonical process capability/secbits/mode/ambient/bounding API doc.
- **Important symbols/config:** `cap_get_proc`, `cap_set_proc`, `cap_get_pid`, `cap_get_bound`, `cap_drop_bound`, `cap_get_ambient`, `cap_set_ambient`, `cap_reset_ambient`, `cap_get_secbits`, `cap_set_secbits`, `cap_get_mode`, `cap_set_mode`, `cap_mode_name`, `cap_prctl`, `cap_prctlw`, `cap_setuid`, `cap_setgroups`, deprecated `capgetp/capsetp`.
- **Dependencies/integration:** Central integration point with kernel capability model and optional `libpsx` for process-wide pthread semantics.
- **Risks/study notes:** Thread vs process semantics are subtle without `-lpsx`; namespace-relative PID meaning can mislead audits; mode inference may return `UNCERTAIN`.

### `sources/security/libcap/doc/cap_get_secbits.3`
- **Purpose:** Alias page for securebits getter.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Locking/permission caveats in canonical process page.

### `sources/security/libcap/doc/cap_iab.3`
- **Purpose:** Canonical API doc for Linux IAB tuple (Inh/Amb/Bound) operations.
- **Important symbols/config:** `cap_iab_*` family, `CAP_IAB_INH/AMB/BOUND`, `CAP_IAB_DIFFERS`, `cap_proc_root`.
- **Dependencies/integration:** Extends libcap beyond POSIX.1e; used by `pam_cap`, `capsh`, `captree`; depends on `/proc/<pid>/status` for PID reads.
- **Risks/study notes:** Not thread-safe around `cap_proc_root()` global override; IAB semantics differ from file-capability path and can be neutralized on exec of files with caps.

### `sources/security/libcap/doc/cap_iab_compare.3`
- **Purpose:** Alias page for IAB compare API.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** Use canonical IAB doc for vector-diff interpretation.

### `sources/security/libcap/doc/cap_iab_dup.3`
- **Purpose:** Alias page for IAB duplication API.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** Memory lifecycle and ownership in canonical page.

### `sources/security/libcap/doc/cap_iab_fill.3`
- **Purpose:** Alias page for bulk copy into IAB vectors.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** Implicit Amb/Inh coupling rules described in canonical IAB doc.

### `sources/security/libcap/doc/cap_iab_from_text.3`
- **Purpose:** Alias page for IAB text parsing.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** Grammar details in `cap_text_formats(7)` and canonical IAB page.

### `sources/security/libcap/doc/cap_iab_get_pid.3`
- **Purpose:** Alias page for PID IAB query.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** `/proc` root override and namespace implications in canonical page.

### `sources/security/libcap/doc/cap_iab_get_proc.3`
- **Purpose:** Alias page for current-process IAB query.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** Kernel constraints and privilege checks in canonical doc.

### `sources/security/libcap/doc/cap_iab_get_vector.3`
- **Purpose:** Alias page for single-vector lookup.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** Vector enum interpretation centralized in canonical IAB page.

### `sources/security/libcap/doc/cap_iab_init.3`
- **Purpose:** Alias page for IAB initialization.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** “Mostly harmless tuple” semantics in canonical page.

### `sources/security/libcap/doc/cap_iab_set_proc.3`
- **Purpose:** Alias page for setting process IAB state.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** Permission requirements (`CAP_SETPCAP`) and constraints in canonical page.

### `sources/security/libcap/doc/cap_iab_set_vector.3`
- **Purpose:** Alias page for single-vector set API.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** Respect Amb<=Inh∩Permitted constraints from canonical doc.

### `sources/security/libcap/doc/cap_iab_to_text.3`
- **Purpose:** Alias page for IAB formatter.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** Canonical text canonicalization rules in IAB page.

### `sources/security/libcap/doc/cap_init.3`
- **Purpose:** Canonical storage management for capability objects.
- **Important symbols/config:** `cap_init`, `cap_free`, `cap_dup`.
- **Dependencies/integration:** Foundation for all APIs returning or consuming `cap_t`.
- **Risks/study notes:** `cap_free(void*)` accepts both `cap_t` and libcap-allocated strings; misuse of non-libcap pointers is undefined/error.

### `sources/security/libcap/doc/cap_launch.3`
- **Purpose:** Canonical launcher abstraction for privileged callback/program execution in forked context.
- **Important symbols/config:** `cap_new_launcher`, `cap_func_launcher`, `cap_launcher_callback`, `cap_launcher_set_mode`, `cap_launcher_set_iab`, `cap_launcher_set_chroot`, `cap_launcher_setuid`, `cap_launcher_setgroups`, `cap_launch`.
- **Dependencies/integration:** Bridges libcap privilege manipulation with subprocess execution; important with `-lpsx` threaded programs.
- **Risks/study notes:** IAB ownership is transferred/locked while attached; callback runs out-of-process so shared-memory/IPC needed for return state.

### `sources/security/libcap/doc/cap_launcher_callback.3`
- **Purpose:** Alias page for launcher callback setter.
- **Important symbols/config:** `.so man3/cap_launch.3`.
- **Integration/risk:** Error and ordering semantics defined in canonical launcher doc.

### `sources/security/libcap/doc/cap_launcher_set_chroot.3`
- **Purpose:** Alias page for launcher chroot modifier.
- **Important symbols/config:** `.so man3/cap_launch.3`.
- **Integration/risk:** Privilege requirements and failure handling in canonical launcher page.

### `sources/security/libcap/doc/cap_launcher_set_iab.3`
- **Purpose:** Alias page for launcher IAB association.
- **Important symbols/config:** `.so man3/cap_launch.3`.
- **Integration/risk:** Memory ownership/lock behavior documented in canonical launcher page.

### `sources/security/libcap/doc/cap_launcher_set_mode.3`
- **Purpose:** Alias page for launcher mode setter.
- **Important symbols/config:** `.so man3/cap_launch.3`.
- **Integration/risk:** Mode semantics tied to `cap_get_proc(3)` model.

### `sources/security/libcap/doc/cap_launcher_setgroups.3`
- **Purpose:** Alias page for launcher group-setting helper.
- **Important symbols/config:** `.so man3/cap_launch.3`.
- **Integration/risk:** Needs sufficient privilege in launched path; failure aborts launch.

### `sources/security/libcap/doc/cap_launcher_setuid.3`
- **Purpose:** Alias page for launcher uid-setting helper.
- **Important symbols/config:** `.so man3/cap_launch.3`.
- **Integration/risk:** Capability preparation/cleanup rules in canonical launcher page.

### `sources/security/libcap/doc/cap_max_bits.3`
- **Purpose:** Alias page for runtime capability-count API.
- **Important symbols/config:** `.so man3/cap_clear.3`.
- **Integration/risk:** Use runtime value, not compile-time assumptions.

### `sources/security/libcap/doc/cap_mode.3`
- **Purpose:** Alias page for mode concepts.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Supported mode enum and uncertain states in process page.

### `sources/security/libcap/doc/cap_mode_name.3`
- **Purpose:** Alias page for mode-to-string conversion.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Depends on mode inference rules from canonical page.

### `sources/security/libcap/doc/cap_new_launcher.3`
- **Purpose:** Alias page for argv/env launcher constructor.
- **Important symbols/config:** `.so man3/cap_launch.3`.
- **Integration/risk:** Return-value and lifecycle behavior in canonical launcher doc.

### `sources/security/libcap/doc/cap_prctl.3`
- **Purpose:** Alias page for read-oriented prctl wrapper.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Thread/process semantics tie back to `libpsx` guidance.

### `sources/security/libcap/doc/cap_prctlw.3`
- **Purpose:** Alias page for write-oriented prctl wrapper.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** POSIX-wide thread sharing requires `-lpsx` path.

### `sources/security/libcap/doc/cap_proc_root.3`
- **Purpose:** Alias page for `/proc` root override used by IAB PID lookup.
- **Important symbols/config:** `.so man3/cap_iab.3`.
- **Integration/risk:** Non-thread-safe global; canonical caution in IAB page.

### `sources/security/libcap/doc/cap_reset_ambient.3`
- **Purpose:** Alias page for dropping all ambient capabilities.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Ambient reset interactions with exec/inheritable in canonical process page.

### `sources/security/libcap/doc/cap_set_ambient.3`
- **Purpose:** Alias page for ambient capability setter.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Requires capability in both Permitted and Inheritable to raise.

### `sources/security/libcap/doc/cap_set_fd.3`
- **Purpose:** Alias page for fd-based file capability write.
- **Important symbols/config:** `.so man3/cap_get_file.3`.
- **Integration/risk:** Same privilege and file-type constraints as canonical file page.

### `sources/security/libcap/doc/cap_set_file.3`
- **Purpose:** Alias page for path-based file capability write.
- **Important symbols/config:** `.so man3/cap_get_file.3`.
- **Integration/risk:** `NULL cap_t` delete semantics and effective-bit behavior in canonical page.

### `sources/security/libcap/doc/cap_set_flag.3`
- **Purpose:** Alias page for flag mutation API.
- **Important symbols/config:** `.so man3/cap_clear.3`.
- **Integration/risk:** Input-array count/type validity constraints in canonical page.

### `sources/security/libcap/doc/cap_set_mode.3`
- **Purpose:** Alias page for mode setter.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Needs `CAP_SETPCAP`; state transitions defined in canonical process doc.

### `sources/security/libcap/doc/cap_set_nsowner.3`
- **Purpose:** Alias page for setting file-capability namespace rootuid in memory.
- **Important symbols/config:** `.so man3/cap_get_file.3`.
- **Integration/risk:** Affects write-out metadata only.

### `sources/security/libcap/doc/cap_set_proc.3`
- **Purpose:** Alias page for applying `cap_t` to current process.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Fails atomically if unsupported/unauthorized bits requested.

### `sources/security/libcap/doc/cap_set_secbits.3`
- **Purpose:** Alias page for securebits setter.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** One-way securebits locks can make later changes impossible.

### `sources/security/libcap/doc/cap_set_syscall.3`
- **Purpose:** Alias page for libcap syscall-hook setup.
- **Important symbols/config:** `.so man3/libcap.3`.
- **Integration/risk:** Critical for integrating libcap with libpsx syscall fanout.

### `sources/security/libcap/doc/cap_setgroups.3`
- **Purpose:** Alias page for convenience group-setting helper.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Effective caps are temporarily raised then lowered per canonical behavior.

### `sources/security/libcap/doc/cap_setuid.3`
- **Purpose:** Alias page for convenience uid-setting helper.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Preserves permitted availability but lowers effective set after call.

### `sources/security/libcap/doc/cap_size.3`
- **Purpose:** Alias page for serialized-size query.
- **Important symbols/config:** `.so man3/cap_copy_ext.3`.
- **Integration/risk:** Use before `cap_copy_ext` to avoid buffer sizing errors.

### `sources/security/libcap/doc/cap_text_formats.7`
- **Purpose:** Formal grammar/reference for capability set text and IAB tuple text formats.
- **Important symbols/config:** Operators `=`, `+`, `-`; flags `e/i/p`; IAB prefixes `%`/none (Inh), `!` (Bound), `^` (Amb).
- **Dependencies/integration:** Shared contract used by library converters and CLI/PAM tools.
- **Risks/study notes:** Distinguish omitted vs explicit empty semantics in downstream tools; numeric unnamed capabilities permit forward compatibility.

### `sources/security/libcap/doc/cap_to_name.3`
- **Purpose:** Alias page for cap index→name conversion.
- **Important symbols/config:** `.so man3/cap_from_text.3`.
- **Integration/risk:** Memory returned must be freed with `cap_free`.

### `sources/security/libcap/doc/cap_to_text.3`
- **Purpose:** Alias page for `cap_t`→text conversion.
- **Important symbols/config:** `.so man3/cap_from_text.3`.
- **Integration/risk:** Canonical formatting and allocation semantics in main text-conversion page.

### `sources/security/libcap/doc/capability.conf.5`
- **Purpose:** Config format for `pam_cap.so` capability grants by user/group.
- **Important symbols/config:** Line format `<IAB> <WHO>`; reserved `all` and `none`; `@group` and `*` matching; first matching rule wins.
- **Dependencies/integration:** Consumes IAB grammar from `cap_text_formats(7)`; used by PAM stack.
- **Risks/study notes:** Order-sensitive matching is easy to misconfigure; `all` is pass-through, not “grant everything”.

### `sources/security/libcap/doc/capability.md`
- **Purpose:** Historical guidance essay on capability-based hardening strategy.
- **Important symbols/config:** Discusses role-based ownership, sticky-bit + `CAP_FOWNER`, minimal privilege (`CAP_NET_BIND_SERVICE`), `/proc` concerns.
- **Dependencies/integration:** Not API spec; contextual/security philosophy material.
- **Risks/study notes:** Contains legacy assumptions and old kernel references; treat as historical, not normative current behavior.

### `sources/security/libcap/doc/capgetp.3`
- **Purpose:** Alias page for deprecated `capgetp`.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Deprecated path; prefer `cap_get_pid`.

### `sources/security/libcap/doc/capsetp.3`
- **Purpose:** Alias page for deprecated `capsetp`.
- **Important symbols/config:** `.so man3/cap_get_proc.3`.
- **Integration/risk:** Modern kernels with file capabilities largely invalidate old cross-process semantics.

### `sources/security/libcap/doc/capsh.1`
- **Purpose:** Power-user CLI for inspecting and mutating capability/security context.
- **Important symbols/config:** Large option surface (`--caps`, `--drop`, `--inh`, `--user`, `--mode`, `--iab`, `--addamb`, `--decode`, `--supports`, exec/re-exec modes).
- **Dependencies/integration:** Front-end over libcap/libpsx APIs, kernel prctl/set*id calls, and text grammars.
- **Risks/study notes:** Argument order is semantic; contains typo-level doc issues (`GIQ` likely `GID`) worth verifying against implementation.

### `sources/security/libcap/doc/captree.8`
- **Purpose:** Display process tree with capability sets and optional IAB tuples.
- **Important symbols/config:** Targets by PID or glob name; options `--verbose`, `--depth`, `--colour/--color`.
- **Dependencies/integration:** Reads process metadata, renders using `cap_from_text`/IAB formatting conventions.
- **Risks/study notes:** Output suppression defaults (empty/redundant IAB hidden) can surprise audits unless `--verbose` is used.

### `sources/security/libcap/doc/crosslink.sh`
- **Purpose:** Maintenance helper to validate `.so` manpage redirects and backlinks.
- **Important symbols/config:** Iterates `*.?`, extracts redirect target via `grep|awk|sed`, then grep-searches for basename references.
- **Dependencies/integration:** Depends on shell tools and manpage naming conventions.
- **Risks/study notes:** Heuristic parsing; may miss edge cases or false-positive when formatting differs.

### `sources/security/libcap/doc/getcap.8`
- **Purpose:** CLI to inspect file capabilities (optionally recursive).
- **Important symbols/config:** `-n` namespace rootuid display, `-r`, `-v`, `-h`; notes on explicit empty `=` capability meaning.
- **Dependencies/integration:** Uses file-capability APIs and text formatting conventions.
- **Risks/study notes:** Critical distinction between removed capability and empty set affects ambient inheritance and execution behavior.

### `sources/security/libcap/doc/getpcaps.8`
- **Purpose:** CLI to print process capabilities (and optional IAB).
- **Important symbols/config:** `--ugly/--legacy`, `--verbose`, `--iab`.
- **Dependencies/integration:** Uses process query APIs and text formatting contracts.
- **Risks/study notes:** Minor doc typo (`cap_text_format` vs `cap_text_formats`) suggests cross-reference hygiene issue.

### `sources/security/libcap/doc/libcap.3`
- **Purpose:** Top-level library reference aggregating core API surface and conformance notes.
- **Important symbols/config:** Function catalog, Linux extensions, raw syscall prototypes (`capget/capset`), `cap_set_syscall` hook for alternate syscall backends.
- **Dependencies/integration:** Defines how libcap can integrate with libpsx for POSIX-style multithreaded semantics.
- **Risks/study notes:** Synopsis has small inconsistencies/duplication (`cap_get_pid` twice; `cap_get_nsowner` return type mismatch vs dedicated page), so consult per-function manpages for exact signatures.

### `sources/security/libcap/doc/libpsx.3`
- **Purpose:** Reference for process-wide syscall mirroring helpers in multithreaded programs.
- **Important symbols/config:** `psx_syscall3`, `psx_syscall6`, pseudo `psx_syscall`, `psx_set_sensitivity`, `psx_load_syscalls`; sensitivity modes `PSX_IGNORE/WARNING/ERROR`.
- **Dependencies/integration:** Integrates with pthread/LWP signaling model; used by libcap to propagate privilege state changes across threads.
- **Risks/study notes:** Signal-handler interposition (`SIGSYS`) is complex; footprint and behavior differ from normal direct syscalls.

### `sources/security/libcap/doc/md2html.lua`
- **Purpose:** Pandoc Lua filter to rewrite markdown links from `.md` to `.html`.
- **Important symbols/config:** `Link(el)` callback with `string.gsub`.
- **Dependencies/integration:** Used during markdown→HTML generation pipeline.
- **Risks/study notes:** Blind extension replacement may affect unexpected link targets containing `.md` fragments.

### `sources/security/libcap/doc/mkmd.sh`
- **Purpose:** Generate markdown versions of manpages and index file.
- **Important symbols/config:** Requires `pandoc`; `do_page()` handles `.so` redirects by linking to target page; sections loop `1 3 5 7 8`; sed regex rewrites manpage refs.
- **Dependencies/integration:** Shell + pandoc + grep/sed; emits navigable docs bundle for publication.
- **Risks/study notes:** Regex-based conversion is brittle; assumes sorted filenames and manpage-section coverage only for listed sections.

### `sources/security/libcap/doc/pam_cap.8`
- **Purpose:** PAM auth module docs for assigning IAB capability tuples at login.
- **Important symbols/config:** Options `config=`, `keepcaps`, `autoauth`, `default=IAB`, `defer`; requires `CAP_SETPCAP` availability for meaningful operation.
- **Dependencies/integration:** Integrates Linux-PAM stack with libcap IAB format and `capability.conf`.
- **Risks/study notes:** Behavior depends heavily on PAM stack ordering and app setuid timing; `defer`/`keepcaps` interactions are operationally sensitive.

### `sources/security/libcap/doc/psx_load_syscalls.3`
- **Purpose:** Alias page for syscall function-pointer loader.
- **Important symbols/config:** `.so man3/libpsx.3`.
- **Integration/risk:** Hooking behavior and use cases in canonical libpsx page.

### `sources/security/libcap/doc/psx_set_sensitivity.3`
- **Purpose:** Alias page for sensitivity mode setter.
- **Important symbols/config:** `.so man3/libpsx.3`.
- **Integration/risk:** Error/warning policy details in canonical libpsx page.

### `sources/security/libcap/doc/psx_syscall.3`
- **Purpose:** Alias page for pseudo variadic syscall wrapper.
- **Important symbols/config:** `.so man3/libpsx.3`.
- **Integration/risk:** Macro expansion and footprint caveats in canonical libpsx page.

### `sources/security/libcap/doc/psx_syscall3.3`
- **Purpose:** Alias page for 3-arg mirrored syscall wrapper.
- **Important symbols/config:** `.so man3/libpsx.3`.
- **Integration/risk:** Thread fanout semantics in canonical libpsx page.

### `sources/security/libcap/doc/psx_syscall6.3`
- **Purpose:** Alias page for 6-arg mirrored syscall wrapper.
- **Important symbols/config:** `.so man3/libpsx.3`.
- **Integration/risk:** Same mirrored-call caveats as canonical libpsx page.

### `sources/security/libcap/doc/setcap.8`
- **Purpose:** CLI to set/remove/verify file capabilities.
- **Important symbols/config:** `-n <rootuid>`, `-v`, `-q`, special capability strings `-` (stdin) and `-r` (remove), plus `-f` force.
- **Dependencies/integration:** Front-end to file capability APIs and capability text grammar.
- **Risks/study notes:** Explicit empty set differs from removal and changes exec-time privilege behavior; automation should treat these as distinct states.

