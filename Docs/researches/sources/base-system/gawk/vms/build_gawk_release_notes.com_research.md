# Research: sources/base-system/gawk/vms/build_gawk_release_notes.com

Source group: `group-002191-1fdecffb040f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/vms/ChangeLog`
- **Purpose:** Current-era VMS port change history (post-2019), including release tags and port maintenance.
- **Important symbols/config:** Tracks shifts like static `config_vms.h`, `%z` formatting wrapper (`vms_printf`), x86_64 OpenVMS bring-up, and VAX/VMS support deprecation.
- **Dependencies:** References build/test/packaging files (`descrip.mms`, `vmstest.com`, `generate_config_*`, headers under `vms/`).
- **Integration role:** Primary chronology for why current VMS build logic/configuration exists.
- **Risks:** Behavioral changes (compiler/platform support, header strategy) are spread across many commits; easy to miss compatibility implications.
- **Study notes:** Key breakpoint is 2026-02-03 (VAX support removal path + static config direction).

### `sources/base-system/gawk/vms/ChangeLog.0`
- **Purpose:** Early VMS port history (1996–2011).
- **Important symbols/config:** Heavy churn in `vmstest.com`, `redirect.h`, `vms-conf.h`, VMS CLI/qualifier behavior, and compatibility shims.
- **Dependencies:** Ties old runtime quirks to CRTL, VAX/Alpha differences, and build script evolution.
- **Integration role:** Historical rationale for many legacy wrappers/macros still visible later.
- **Risks:** Old assumptions may no longer hold on modern OpenVMS; duplicated/near-duplicate entries indicate maintenance complexity.
- **Study notes:** Useful for tracing origin of command-line emulation and exit/status translation behavior.

### `sources/base-system/gawk/vms/ChangeLog.1`
- **Purpose:** Mid-era history (2011–2019), bridging 4.x evolution to modern packaging workflow.
- **Important symbols/config:** Introduces many PCSI helper scripts, `config_h.com`/`generate_config_vms_h_gawk.com` flow, extension test expansion.
- **Dependencies:** Connects packaging scripts, test harness, and configuration generation.
- **Integration role:** Explains how the current VMS kit-building toolchain was assembled.
- **Risks:** Frequent script-level procedural updates can drift from current tree behavior.
- **Study notes:** 2014 entries are pivotal for PCSI automation footprint.

### `sources/base-system/gawk/vms/backup_gawk_src.com`
- **Purpose:** Creates source backup savesets for PCSI distribution compliance.
- **Important symbols/config:** Requires `GNV_PCSI_KITNAME`, `GNV_PCSI_PRODUCER`, `GNV_PCSI_FILENAME_BASE`; uses `src_root/src_root1` and `vms_root/vms_root1`; arch/version-conditioned `/interchange` handling.
- **Dependencies:** Must run after `make_pcsi_gawk_kit_name`; depends on VMS `BACKUP`, logical names, and directory layout.
- **Integration role:** Produces `*_original_src.bck` and optional `*_vms_src.bck` consumed by kit descriptor option `SOURCE`.
- **Risks:** Logical-name/environment sensitivity; exclusion patterns and parse mode differences can cause missing or malformed backups.
- **Study notes:** Validate behavior on NFS-backed vs local ODS-5 volumes.

### `sources/base-system/gawk/vms/build_gawk_pcsi_desc.com`
- **Purpose:** Generates the PCSI descriptor (`.pcsi$desc`) for install/upgrade/remove packaging.
- **Important symbols/config:** Parses kit name into producer/base/product/version; emits dependency check (`NEED_VMSxxxx`); derives alias add/remove commands from `pcsi_gawk_file_list.txt`; emits postinstall hooks.
- **Dependencies:** `GNV_PCSI_*` logicals, file list input, alias/remove helper scripts, staged source backups.
- **Integration role:** Core packaging manifest tying files, directories, release notes, source option, and lifecycle scripts together.
- **Risks:** Complex string/goto flow makes descriptor generation fragile; rename/alias logic is easy to break with file-list changes.
- **Study notes:** Diff generated descriptor for each architecture, especially alias and postinstall sections.

### `sources/base-system/gawk/vms/build_gawk_pcsi_text.com`
- **Purpose:** Builds PCSI text metadata (`.pcsi$text`) from product header + README + COPYING + producer/footer prompts.
- **Important symbols/config:** Uses `GNV_PCSI_KITNAME`, `GNV_PCSI_PRODUCER`, `GNV_PCSI_PRODUCER_FULL_NAME`; fallback lookup for `$README.` and `$COPYING.`.
- **Dependencies:** Presence of README/COPYING in expected working directory naming variants.
- **Integration role:** Supplies installer-facing descriptive/promotional/legal text and prompt blocks.
- **Risks:** Formatting depends on first-column escaping convention; variable-name typos can leak into output.
- **Study notes:** Check generated prompt keys and verify section token syntax accepted by PCSI.

### `sources/base-system/gawk/vms/build_gawk_release_notes.com`
- **Purpose:** Concatenates release-note components into `<base>.release_notes`.
- **Important symbols/config:** Uses `GNV_PCSI_FILENAME_BASE`; combines `gawk_release_note_start.txt`, upstream readme/copying, VMS readme, and build steps.
- **Dependencies:** Relies on multiple filename variants for ODS/NFS-mangled names.
- **Integration role:** Produces release notes referenced by PCSI descriptor.
- **Risks:** Path/name lookup failure halts generation; final `rename`/`purge` sequence is brittle.
- **Study notes:** Confirm generated release notes are in expected case/location before packaging.

### `sources/base-system/gawk/vms/compare_gawk_source.com`
- **Purpose:** Compares/syncs reference and working trees (including backup staging modes).
- **Important symbols/config:** Modes via `P1` (`""`, `SRCBCK`, `VMSBCK`), `P2=UPDATE`; logical roots `src_root`, `vms_root`, `*_root1`; skip filters for VCS/binary files.
- **Dependencies:** DCL `DIFF`, `COPY`, generation handling, logical-name topology.
- **Integration role:** Keeps source mirrors and backup-staging trees aligned for packaging.
- **Risks:** Highly stateful; update mode deletes/copies; typo-prone string handling and version assumptions can misreport differences.
- **Study notes:** Run in non-update mode first and validate skip/exclusion behavior for `.git`/ODS-5 name encodings.

### `sources/base-system/gawk/vms/config_h.com`
- **Purpose:** Auto-generates `config.h` for VMS from `config.h.in` + heuristics against `configure` and DEC C runtime metadata.
- **Important symbols/config:** Optional `P1=NOBUILTINS`; creates stub `config_vms.h`; many special-case `HAVE_*` decisions; uses `decc$rtldef` and `decc$shr` symbol/header probing.
- **Dependencies:** `configure`, `config*.in` variants, DEC C runtime libraries/headers, scratch file I/O.
- **Integration role:** Autoconf compatibility bridge for VMS builds; feeds all core compile units.
- **Risks:** Heuristic-heavy and acknowledged imperfect; false positives/negatives likely; maintenance burden very high.
- **Study notes:** Treat generated output as candidate config, then audit with `config_vms.h` overrides and build/test results.

### `sources/base-system/gawk/vms/config_vms.h`
- **Purpose:** Static VMS override header (now preferred over generated variant per recent changelog).
- **Important symbols/config:** Injects VMS wrapper headers (`vms/stdint.h`, `vms/stdio.h`), printf-family remapping to `vms_printf*`, path defaults (`DEFPATH`, `DEFLIBPATH`), pipe/exit behavior, many feature toggles.
- **Dependencies:** `redirect.h`, VMS status constants, custom headers, wrapper implementations (`vms_printf.c` etc.).
- **Integration role:** Central compatibility contract for VMS-specific compile/runtime behavior.
- **Risks:** Macro-heavy global rewrites can cause subtle ABI/runtime side effects; several legacy blocks look error-prone and stale.
- **Study notes:** Cross-check each override against actual OpenVMS 9.x behavior and current compiler diagnostics.

### `sources/base-system/gawk/vms/descrip.mms`
- **Purpose:** Main MMS/MMK build script for gawk, debug image, and dynamic extensions.
- **Important symbols/config:** Compiler/flags (`CC`, `CFLAGS`, `CEFLAGS`, `CDEFS`), object groupings, VAX conditional exclusions, generated `gawk.opt`, `config.h/config_vms.h` rules, extension link rules with plugin options.
- **Dependencies:** Full source tree (`support`, `missing_d`, `extension`, `vms`), `config_h.com`, `gawk_ident.com`, `gawk_plugin.opt`.
- **Integration role:** Build orchestrator and linker graph for VMS artifacts.
- **Risks:** Architecture-conditional object sets can drift from upstream; disabled parser regeneration means grammar C files must remain pre-generated and current.
- **Study notes:** Verify target spellings/object names and extension build coverage per architecture.

### `sources/base-system/gawk/vms/gawk.cld`
- **Purpose:** DCL command definition for native `GAWK`/`AWK` verb.
- **Important symbols/config:** Required positional parameter plus qualifiers mapping to GNU options (`/INPUT`, `/COMMANDS`, `/LINT`, `/TRADITIONAL`, `/SANDBOX`, `/PROFILE`, etc.); disallow rules for incompatible qualifiers.
- **Dependencies:** Compiled into `gawk_cmd.obj`; interpreted by VMS CLI path in runtime code.
- **Integration role:** Native VMS UX layer on top of GNU awk semantics.
- **Risks:** Option parity drift between CLD and actual runtime parser behavior.
- **Study notes:** Validate qualifier-to-option mapping with current `vms_cli.c`/runtime docs.

### `sources/base-system/gawk/vms/gawk.hlp`
- **Purpose:** Full VMS HELP documentation for gawk usage, language reference, and VMS-specific behavior.
- **Important symbols/config:** Detailed topic tree; documents GNU vs DCL syntax, redirection emulation, exit code mapping, known VMS limitations.
- **Dependencies:** Loaded via `install.help` target into help library.
- **Integration role:** User/operator documentation and support reference.
- **Risks:** Contains explicitly stale sections and historical notes that may no longer match implementation.
- **Study notes:** Prioritize updating option docs and known-problem sections to current 5.x behavior.

### `sources/base-system/gawk/vms/gawk_alias_setup.com`
- **Purpose:** Installs/removes alias links needed by PCSI-installed files.
- **Important symbols/config:** Mode from `P1` (`install` vs `remove`), `do_alias` dispatcher, FID-validated link updates, special handling for executables/manpage aliases.
- **Dependencies:** Called by PCSI descriptor execute phases; relies on `gnv$gnu:` destination layout.
- **Integration role:** Restores expected Unix-style command/man aliases under VMS packaging constraints.
- **Risks:** Alias correctness depends on filename/case/path conventions and FID checks; silent message suppression can hide issues.
- **Study notes:** Test idempotent install/remove cycles and alias integrity after upgrades.

### `sources/base-system/gawk/vms/gawk_build_steps.txt`
- **Purpose:** Operational runbook for building, staging, and kitting gawk on OpenVMS.
- **Important symbols/config:** Environment topology (`SRC_ROOT`, `VMS_ROOT`, `LCL_ROOT`, `REF_ROOT`, `PRJ_ROOT`, `STAGE_ROOT`), producer branding logicals, staging/backup workflows, MMK invocation.
- **Dependencies:** MMK tool, compiler versions, logical-name setup, helper scripts referenced throughout.
- **Integration role:** Human procedure that ties all build/package scripts into one end-to-end flow.
- **Risks:** Environment-specific and partly dated; manual steps are easy to misapply.
- **Study notes:** Good candidate for scripted validation of prerequisites and logical-name sanity checks.

### `sources/base-system/gawk/vms/gawk_ident.com`
- **Purpose:** Appends version identification string to linker options file.
- **Important symbols/config:** Parses `#define VERSION` from `config.h`, derives `REL/PATCHLVL`, writes `identification="Vx.y.z"` into `gawk.opt`.
- **Dependencies:** Requires pre-generated `config.h` and existing `gawk.opt`.
- **Integration role:** Embeds build version metadata in produced image.
- **Risks:** Fragile parser assumptions about `config.h` formatting.
- **Study notes:** Confirm call order in build (`descrip.mms`) and behavior when version format changes.

### `sources/base-system/gawk/vms/gawk_plugin.opt`
- **Purpose:** Linker option fragment for dynamic extensions/plugins.
- **Important symbols/config:** `CASE_SENSITIVE=YES`; exports compatibility and loader symbols in multiple case forms via `SYMBOL_VECTOR`.
- **Dependencies:** Consumed by extension link rules in `descrip.mms`.
- **Integration role:** Ensures plugin loader symbol visibility across case/calling-convention expectations.
- **Risks:** Symbol list must stay aligned with loader implementation; duplicated alias exports can be confusing.
- **Study notes:** Verify exported symbol set against runtime module-loading code and ABI expectations.

