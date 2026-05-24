# Research: sources/base-system/systemd/tools/list-discoverable-partitions.py

Source group: `group-009178-74cc0f21d1cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/tools/analyze-dump-sort.py`
- **Purpose:** Normalize and diff `systemd-analyze dump` output by sorting unit blocks to reduce order noise.
- **Key symbols/config:** `sort_dump()`, `parse_args()`, redaction of `Timestamp`/`Invocation ID`/`PID`; unit start marker `->`.
- **Dependencies:** `argparse`, `subprocess`, `tempfile`, external `systemd-analyze`, `diff`, `less`.
- **Integration role:** Developer helper for before/after reboot state comparisons.
- **Risks:** Uses `assert unit` on indented lines; last buffered `same` block appears not flushed at unit boundary/end, which can drop lines in sorted output.
- **Study notes:** Good example of “canonicalize then diff”; verify edge cases with unit tail fields.

## `sources/base-system/systemd/tools/catalog-report.py`
- **Purpose:** Scan journal entries and report missing catalog entries or missing catalog placeholder fields.
- **Key symbols/config:** `log_entry()`, regex `@[A-Z0-9_]+@`, `mids` map from `id128` constants, `logged` dedupe set.
- **Dependencies:** `python-systemd` (`systemd.id128`, `systemd.journal`), `re`.
- **Integration role:** Documentation/diagnostics quality check for journal message catalogs.
- **Risks:** Full journal iteration can be heavy; relies on runtime journal/catalog availability.
- **Study notes:** Handles legacy `CODE_FUNCTION` vs `CODE_FUNC` compatibility.

## `sources/base-system/systemd/tools/check-api-docs.sh`
- **Purpose:** Ensure exported `sd_*`/`udev_*` symbols have matching manpage stubs in build output.
- **Key symbols/config:** `deprecated` exclusion list, checks `${MESON_BUILD_ROOT}/man/$symbol.3`, per-prefix counters.
- **Dependencies:** `nm`, `grep`, `cut`, `sort`, Meson env var.
- **Integration role:** CI gate for API documentation coverage.
- **Risks:** Unknown symbol prefixes hard-fail; shell word-splitting assumptions around `nm` output.
- **Study notes:** Explicitly exempts deprecated APIs from doc coverage.

## `sources/base-system/systemd/tools/check-coccinelle.sh`
- **Purpose:** Run all `check-*.cocci` semantic patches and fail on matches.
- **Key symbols/config:** `SRC_DIR`, `COCCI_DIR`, loop over patches, `FOUND` aggregate failure flag.
- **Dependencies:** `spatch`, `parsing_hacks.h`.
- **Integration role:** Static analysis guardrail for pointer-null handling patterns.
- **Risks:** Output parsing is coarse (non-empty stderr/stdout => failure); runtime cost scales with source size.
- **Study notes:** Error hint text encodes expected remediation patterns (`assert`, guards, `POINTER_MAY_BE_NULL`).

## `sources/base-system/systemd/tools/check-docs-urls.sh`
- **Purpose:** Extract external URLs from `docs/`, dedupe, probe HTTP status via `curl`.
- **Key symbols/config:** outputs to `${OUT_LIST}` and `${OUT_STATUS}`, timeout `--max-time 3`, redirect-follow `-L`.
- **Dependencies:** `git grep`, `sed`, `sort`, `curl`, `grep`.
- **Integration role:** Docs link rot detection.
- **Risks:** URL extraction regex/sed cleanup is heuristic; short timeout can produce false failures (`000`).
- **Study notes:** Reports non-2xx/3xx lines for quick triage.

## `sources/base-system/systemd/tools/check-efi-alignment.py`
- **Purpose:** Validate PE section file/virtual addresses are 512-byte aligned.
- **Key symbols/config:** `pefile.PE(..., fast_load=True)`, checks `% 512`.
- **Dependencies:** `pefile` module.
- **Integration role:** Build/test sanity check for EFI image layout constraints.
- **Risks:** Exits `77` if dependency missing (skip semantics); only checks section-level alignment.
- **Study notes:** Useful preflight before firmware/qemu tests.

## `sources/base-system/systemd/tools/check-help.sh`
- **Purpose:** Validate CLI `--help` behavior and formatting conventions.
- **Key symbols/config:** width limit `80`, `SYSTEMD_LOG_LEVEL=info`, checks stdout/stderr split and `-h` equivalence.
- **Dependencies:** target executable, `grep`, `awk`, `diff`.
- **Integration role:** UX consistency test for command-line tools.
- **Risks:** Width heuristic excludes lines containing `default:`; can miss/overflag unusual formatting.
- **Study notes:** Comments explain avoiding `grep -q` SIGPIPE behavior.

## `sources/base-system/systemd/tools/check-version-history.py`
- **Purpose:** Verify manpage XML includes version-history annotations for functions/command entries.
- **Key symbols/config:** `find_undocumented_functions()`, `construct_path()`, `find_undocumented_commands()`, ignorelists.
- **Dependencies:** `lxml.etree`, XML refentry structure assumptions, local `command_ignorelist`/`function_ignorelist`.
- **Integration role:** Documentation completeness CI for API and command evolution tracking.
- **Risks:** XPath/path assertions can break on doc structure refactors; ignorelists may mask stale issues.
- **Study notes:** Distinguishes command pages vs function pages by filename conventions.

## `sources/base-system/systemd/tools/check-version.sh`
- **Purpose:** Validate `--version` output exists, is on stdout, and contains expected project version string.
- **Key symbols/config:** args `BINARY VERSION`, exact substring check with `grep -F`.
- **Dependencies:** executable under test, shell tools.
- **Integration role:** Release/version output consistency test.
- **Risks:** Any branding/format change can fail test even if semantically okay.
- **Study notes:** Mirrors structure of `check-help.sh`.

## `sources/base-system/systemd/tools/command_ignorelist`
- **Purpose:** Data file of `(filename, xpath)` exceptions for command history checks.
- **Key symbols/config:** XPath-like paths keyed by doc filename; supports escaped `\n`.
- **Dependencies:** Consumed by `check-version-history.py`.
- **Integration role:** Baseline suppression for known reorg/non-versioned doc nodes.
- **Risks:** Very large/static list can drift from docs and hide regressions.
- **Study notes:** Header comments document path stability strategy (predicate by `title`/`term`).

## `sources/base-system/systemd/tools/coverity.sh`
- **Purpose:** Download Coverity tool, run instrumented build, upload analysis archive.
- **Key symbols/config:** `COVERITY_SCAN_*` env vars, `cov-build`, `cov-import-scm`, upload with `curl`.
- **Dependencies:** `wget`, `tar`, `meson`, `ninja`, Coverity account/token/email.
- **Integration role:** External static-analysis pipeline automation.
- **Risks:** Secrets in env; network/service dependency; fixed `/tmp` paths; assumes Linux-like tooling.
- **Study notes:** Uses `set +x` blocks to reduce token leakage in logs.

## `sources/base-system/systemd/tools/dbus_exporter.py`
- **Purpose:** Export D-Bus introspection XML from binaries supporting `--bus-introspect`.
- **Key symbols/config:** `extract_interfaces_xml()`, optional `LD_ORIGIN_PATH` workaround if `/proc/self` absent.
- **Dependencies:** target executables, `subprocess.run`, filesystem write access.
- **Integration role:** API snapshot generation for interface review/docs/tests.
- **Risks:** Parsing assumes `list` output token format; no per-interface error recovery.
- **Study notes:** Forces output dir mode `0755` and XML files `0644` for deterministic permissions.

## `sources/base-system/systemd/tools/dbus_ignorelist`
- **Purpose:** Large allowlist of D-Bus members intentionally ignored by D-Bus interface checks.
- **Key symbols/config:** `Interface.Member` and `Interface.Method()` style entries.
- **Dependencies:** Consumed by D-Bus verification tooling (not shown in this chunk).
- **Integration role:** Prevents expected/legacy API surface from failing strict checks.
- **Risks:** Scale/entropy can conceal real interface drift if not curated.
- **Study notes:** Includes manager/unit/property heavy surfaces, especially `org.freedesktop.systemd1.*`.

## `sources/base-system/systemd/tools/debug-sd-boot.sh`
- **Purpose:** Build a GDB attach script for `systemd-boot`/`systemd-stub` in QEMU and optionally launch GDB.
- **Key symbols/config:** parses arch from filename, reads serial pipe for `${target}@0x...` base address, writes `symbol-file ... -o`.
- **Dependencies:** `realpath`, `gdb`, QEMU `-s -serial pipe:...`.
- **Integration role:** Low-level EFI boot debugging helper.
- **Risks:** Tight filename/serial-format assumptions; blocks waiting for serial line; arch mapping must stay current.
- **Study notes:** Supports script-generation mode for manual attach workflows.

## `sources/base-system/systemd/tools/dump-auxv.py`
- **Purpose:** Decode binary auxv blobs (`/proc/*/auxv`) with configurable endianness/word size.
- **Key symbols/config:** `AT_AUXV` map, click options (`--32/--64`, `--big-endian/--little-endian`), `struct.iter_unpack`.
- **Dependencies:** `click`, `struct`.
- **Integration role:** Debug/inspection utility for process bootstrap metadata.
- **Risks:** Assumes full-record alignment; trailing bytes only reported indirectly.
- **Study notes:** Flags missing `AT_NULL` terminator and trailing data after terminator.

## `sources/base-system/systemd/tools/elf2efi.py`
- **Purpose:** Convert static PIE ELF into runnable PE/EFI image with translated relocation data.
- **Key symbols/config:** PE structure classes (`PeCoffHeader`, `PeOptionalHeader*`, `PeSection`), alignment constants (`4096`/`512`), relocation conversion pipeline (`convert_elf_relocations`).
- **Dependencies:** `pyelftools`, `ctypes`, ELF relocation enums, deterministic timestamp via `SOURCE_DATE_EPOCH`.
- **Integration role:** Core build tooling for EFI artifacts (`systemd-boot`, stubs) without relying on fragile objcopy behavior.
- **Risks:** Strict assumptions (little-endian, PIE, supported arches/reloc types); failures on unexpected sections/layout; high complexity.
- **Study notes:** Key algorithm: preserve ELF VMA layout, apply relative relocations, emit PE `.reloc` blocks, adjust segment offset to avoid PE header overlap.

## `sources/base-system/systemd/tools/fetch-distro.py`
- **Purpose:** Clone/update distro packaging repos under `pkg/`, then update pinned commit hashes in mkosi config and commit.
- **Key symbols/config:** `read_config()` via `mkosi --json ... summary`, `checkout_distro()`, `update_distro()`.
- **Dependencies:** `mkosi`, `git`, local config files under `mkosi/mkosi.pkgenv/mkosi.conf.d`.
- **Integration role:** Packaging maintenance automation.
- **Risks:** `read_config()` depends on global `args`; replaces first matching file then `break` (possible partial updates); assumes hash exists in target files.
- **Study notes:** Special handling for Debian clone reference and Fedora `.packit.yml` update.

## `sources/base-system/systemd/tools/fetch-mkosi.py`
- **Purpose:** Clone mkosi repo and update pinned commit references in systemd repo files/workflows.
- **Key symbols/config:** `URL`, `BRANCH=main`, `CONFIG=mkosi/mkosi.conf`, `WORKFLOWS` list.
- **Dependencies:** `git`, regex parsing of `MinimumVersion=commit:<sha>`.
- **Integration role:** Keeps mkosi toolchain pin in sync with upstream.
- **Risks:** Assumes exactly one `MinimumVersion` match; unconditional `assert old_commit in s` across all files.
- **Study notes:** Commit message includes summarized upstream commit range.

## `sources/base-system/systemd/tools/find-build-dir.sh`
- **Purpose:** Resolve build directory automatically or via `$BUILD_DIR`.
- **Key symbols/config:** scans sibling dirs for `build.ninja`, excludes basename `mkosi.builddir`.
- **Dependencies:** `realpath`, shell globbing.
- **Integration role:** Shared helper for scripts needing build dir discovery.
- **Risks:** Fails on multiple candidates; relies on repository layout assumptions.
- **Study notes:** Distinct exit codes: `1` none found, `2` ambiguous.

## `sources/base-system/systemd/tools/find-double-newline.sh`
- **Purpose:** Detect or patch double blank lines in C/XML files, recursively or per-file.
- **Key symbols/config:** verbs `recdiff|recpatch|diff|patch`, sed rule `'/^$/N;/^\n$/D'`.
- **Dependencies:** `git`, `find`, `sed`, `diff`, `mktemp`.
- **Integration role:** Style hygiene/cleanup utility.
- **Risks:** In-place patch can alter formatting broadly; limited file extensions.
- **Study notes:** Nice split between audit (`diff`) and autofix (`patch`).

## `sources/base-system/systemd/tools/find-tabs.sh`
- **Purpose:** Detect or replace tab characters with eight spaces in C/XML files.
- **Key symbols/config:** same verb model as double-newline script; sed substitution `s/\t/        /g`.
- **Dependencies:** `git`, `find`, `sed`, `diff`.
- **Integration role:** Formatting policy enforcement.
- **Risks:** Blind replacement may touch intentional tabs in literals/comments.
- **Study notes:** Works recursively for bulk cleanup or single-file review.

## `sources/base-system/systemd/tools/find-unused-library-symbols.py`
- **Purpose:** Identify exported non-`sd_` symbols in a shared library that appear unused by internal refs and provided executables.
- **Key symbols/config:** symbol extraction via `nm`, internal refs via `objdump -R`, optional linkage check via `ldd`.
- **Dependencies:** binutils tools, executable/library paths.
- **Integration role:** API surface pruning and dead-code discovery.
- **Risks:** Dynamic/runtime-loaded consumers aren’t visible; `ldd`/symbol heuristics can misclassify usage.
- **Study notes:** Exits non-zero when unused symbols exist, making it CI-friendly.

## `sources/base-system/systemd/tools/function_ignorelist`
- **Purpose:** Exception list of function names excluded from History-section enforcement.
- **Key symbols/config:** one symbol per line (mostly `sd_*` login/notify/socket helpers).
- **Dependencies:** Consumed by `check-version-history.py`.
- **Integration role:** Prevents noisy failures for legacy/special APIs.
- **Risks:** Stale entries can hide missing documentation updates.
- **Study notes:** Complements `command_ignorelist` for function-manpages.

## `sources/base-system/systemd/tools/gdb-sd_dump_hashmaps.py`
- **Purpose:** Add `sd_dump_hashmaps` custom GDB command to inspect systemd hashmap internals.
- **Key symbols/config:** reads globals `hashmap_debug_list`, `hashmap_type_info`; optional histogram/block analysis when arg is set.
- **Dependencies:** GDB Python API, matching debug symbols/types from systemd build.
- **Integration role:** Runtime debugging/perf analysis aid for hashmap behavior (DIB distribution, cluster blocks).
- **Risks:** Fragile against internal struct layout changes; assumes symbols exist in target process.
- **Study notes:** Useful for diagnosing load-factor/collision pathologies.

## `sources/base-system/systemd/tools/generate-gperfs.py`
- **Purpose:** Generate gperf input source from a plain list file.
- **Key symbols/config:** args `name prefix file [includes...]`; emits struct and `%null-strings` block.
- **Dependencies:** Python runtime, downstream gperf pipeline.
- **Integration role:** Codegen step for name-to-id lookup tables.
- **Risks:** Reads file without context manager (minor); no input sanitization for malformed lines.
- **Study notes:** Includes GCC pragma guards for warning compatibility.

## `sources/base-system/systemd/tools/git-contrib.sh`
- **Purpose:** Produce formatted contributor line(s) from last release tag to HEAD.
- **Key symbols/config:** tag match `v[0-9][0-9][0-9]`, `git shortlog --group=author --group=trailer:Co-authored-by`, filters bots.
- **Dependencies:** `git`, `sed`, `tr`, `fold`.
- **Integration role:** Release note/changelog contributor summary helper.
- **Risks:** Formatting pipeline is locale/text-sensitive; assumes tag pattern exists.
- **Study notes:** Replaces spaces with non-breaking spaces for layout stability.

## `sources/base-system/systemd/tools/git-setup.sh`
- **Purpose:** Enable `.git/hooks/pre-commit` from sample if missing.
- **Key symbols/config:** `MESON_SOURCE_ROOT` required; returns `0` on activation, `2` otherwise.
- **Dependencies:** git working tree with sample hook.
- **Integration role:** Developer setup bootstrap step (likely meson custom target).
- **Risks:** Non-zero (`2`) on no-op may be surprising outside expected caller logic.
- **Study notes:** Minimal, idempotent for already-configured repos.

## `sources/base-system/systemd/tools/list-discoverable-partitions.py`
- **Purpose:** Parse `SD_GPT_*` macro definitions from stdin and generate Markdown table for discoverable partition types.
- **Key symbols/config:** `ARCHITECTURES`, `TYPES`, `DESCRIPTIONS`, parser regexes for ROOT/USR arch variants and generic entries.
- **Dependencies:** input header format consistency, `uuid`, `re`.
- **Integration role:** Documentation generation for GPT partition UUID reference.
- **Risks:** In `extract()`, `ptype = f'{type}{suffix}'` likely bug (`type` builtin used instead of parsed `ptype`), which can break ROOT/USR handling.
- **Study notes:** Also checks for duplicate UUID reuse via `assert puuid not in uuids`.

## `sources/base-system/systemd/tools/make-autosuspend-rules.py`
- **Purpose:** Emit autosuspend modalias rules from ChromiumOS-tested PCI/USB ID lists.
- **Key symbols/config:** reads `PCI_IDS`/`USB_IDS`, formats uppercase fixed-width hex patterns, appends `ID_AUTOSUSPEND=1`.
- **Dependencies:** `chromiumos.gen_autosuspend_rules` module availability.
- **Integration role:** Rule-generation helper for power management policy data.
- **Risks:** External module/source of truth can drift or be missing in some environments.
- **Study notes:** Pure generator; deterministic output for given upstream ID lists.

