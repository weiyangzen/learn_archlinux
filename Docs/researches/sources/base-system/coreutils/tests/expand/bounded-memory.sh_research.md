# Research: sources/base-system/coreutils/tests/expand/bounded-memory.sh

Source group: `group-001187-993f54fc5cbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/coreutils/tests/expand/bounded-memory.sh](/home/sansha/Github/learn_archlinux/sources/base-system/coreutils/tests/expand/bounded-memory.sh)
- **Purpose:** Regression/perf test to ensure `expand` processes unbounded input (`/dev/zero`) without unbounded memory growth.
- **Important symbols/configuration:** `get_min_ulimit_v_ timeout 10 expand /dev/null` calibrates minimal VM limit; test then runs with `ulimit -v $(($vm+6000))` and `timeout 0.5`.
- **Dependencies:** Coreutils test harness from `tests/init.sh` (`path_prepend_`, `print_ver_`, `skip_`, `Exit`), external `timeout`, shell `ulimit`.
- **Integration role:** Complements functional tests by enforcing a resource-usage contract for `expand` under streaming input.
- **Risks:** Timing/memory-headroom sensitivity (`0.5s`, `+6000`) can be flaky across slow/loaded systems; assumes timeout exit code `124`; stderr text is surfaced only on failure.
- **Study notes:** This is a “bounded resource” sentinel test, not an output-correctness test; it encodes expected behavior as “keeps running until killed by timeout under tight VM limit.”

### [sources/base-system/coreutils/tests/expand/expand.pl](/home/sansha/Github/learn_archlinux/sources/base-system/coreutils/tests/expand/expand.pl)
- **Purpose:** Main table-driven behavioral test suite for `expand`, covering normal tab expansion, option parsing variants, error handling, file-input behavior, and backspace/tab-stop interactions.
- **Important symbols/configuration:** `@Tests` cases with `{IN}`, `{OUT}`, optional `{ERR}`, `{EXIT}`; `getlimits()` and `$UINTMAX_OFLOW` for overflow boundary testing; locale forced to `C` via `LANGUAGE/LANG/LC_ALL`.
- **Dependencies:** Perl harness helpers (`getlimits`, `run_tests`) from coreutils test infra; executable under test is `expand`.
- **Integration role:** Canonical conformance suite for `expand` CLI semantics, including legacy/undocumented forms (`-3`, `-3,9`) and trailing tab specifiers (`/N`, `+N`).
- **Risks:** Error-message assertions are string-exact and can break on wording changes; some behavior is intentionally undocumented (tests may lock in legacy quirks); broad matrix increases maintenance cost when parser rules evolve.
- **Study notes:** Useful map of supported tab grammar: absolute stops, trailing repeat (`/`), incremental repeat (`+`), empty/loose separators, ascending constraints, and invalid forms.

### [sources/base-system/coreutils/tests/expand/mb.sh](/home/sansha/Github/learn_archlinux/sources/base-system/coreutils/tests/expand/mb.sh)
- **Purpose:** Multibyte/Unicode-focused shell tests for `expand`, validating column-width handling, combining characters, non-Unicode bytes, BOM preservation, and multi-file behavior under UTF-8 locale.
- **Important symbols/configuration:** Requires `LOCALE_FR_UTF8`; sets `LC_ALL` accordingly; builds `in/exp/out` fixtures with `printf` and heredocs; checks via `compare`.
- **Dependencies:** `tests/init.sh` harness helpers, `expand`, `printf`, locale availability, shell byte-escape handling.
- **Integration role:** Guards internationalization/display-width correctness beyond ASCII, ensuring tab alignment uses display columns rather than byte counts.
- **Risks:** Locale-dependent and therefore skippable in environments missing `fr_FR.UTF-8`; Unicode width expectations can vary with libc/locale tables; byte-level cases (`\xFF`, BOM) may expose platform encoding edge differences.
- **Study notes:** Key coverage areas are composed vs decomposed accents, full-width/ideographic width=2 chars, mixed invalid bytes, and BOM passthrough consistency across stdin and multi-file invocations.

