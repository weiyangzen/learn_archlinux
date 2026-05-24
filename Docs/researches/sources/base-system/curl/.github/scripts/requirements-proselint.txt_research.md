# Research: sources/base-system/curl/.github/scripts/requirements-proselint.txt

Source group: `group-001309-f4a9973dcb4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/.github/scripts/cleancmd.pl`
- **Purpose:** Preprocess markdown docs in-place for spellchecking by stripping YAML front matter, markdown formatting, URLs/links, known curl options, and known curl symbols.
- **Important symbols/config:** Builds `@asyms` from `docs/libcurl/symbols-in-versions` + `.github/scripts/spellcheck.curl`; builds `@aopts` from `docs/options-in-versions` plus aliases (`--ftp-ssl-reqd`, synthesized `--no-*`/`--disable-*` variants); sorts longest-first to reduce partial-match issues.
- **Dependencies:** Perl core (`strict`, `warnings`), local docs index files, `git ls-files`.
- **Integration role:** Normalization step before spellcheck tooling so CI doesn’t flag API names/options as typos.
- **Risks:** In-place overwrite is destructive; regex replacement is broad (`s/$_//g`) and may remove substrings unexpectedly; assumes repo-relative paths and specific file layout.
- **Study notes:** Confirm how/where this script is invoked in CI and whether option/symbol stripping should be word-boundary constrained for options too.

### `sources/base-system/curl/.github/scripts/cmp-config.pl`
- **Purpose:** Compare autotools vs CMake generated config headers after normalizing away expected/environment-specific defines.
- **Important symbols/config:** `%remove` allowlist of lines to ignore; `grepit()` collects `#def*` lines, sorts, filters, writes `/tmp/autotools` and `/tmp/cmake`, then `diff -u`.
- **Dependencies:** Perl, `diff`, writable `/tmp`.
- **Integration role:** Build-system parity guard to detect unexpected config divergence.
- **Risks:** Uses fixed temp paths (race/collision risk); only matches exact whole lines; `^#def` is broad (captures `#define`, maybe other directives starting similarly).
- **Study notes:** Consider safer temp handling (`File::Temp`) and whether ignore set needs periodic review as features evolve.

### `sources/base-system/curl/.github/scripts/cmp-pkg-config.sh`
- **Purpose:** Normalize ordering of dependency/library/cflag lists from `libcurl.pc` and `curl-config`, then diff autotools vs CMake outputs.
- **Important symbols/config:** `sort_lists()` parses `Requires|Libs|Cflags(.private)` and selected curl-config sections (`--libs`, `--static-libs`); special handling for `--cc`/`--configure` outputs (`<IGNORED>`).
- **Dependencies:** Bash, `mktemp`, `sort`, `tr`, `diff`.
- **Integration role:** Prevent false diffs caused by ordering differences, focusing on semantic mismatches.
- **Risks:** Parsing is regex-fragile to format changes; temporary files are deleted but still filesystem-dependent.
- **Study notes:** Validate against new `curl-config` output formats when script templates change.

### `sources/base-system/curl/.github/scripts/codespell-ignore.words`
- **Purpose:** Project-specific ignore list for `codespell`.
- **Important symbols/config:** Contains intentional/non-standard tokens (`aNULL`, `htpts`, `proxys`, etc.).
- **Dependencies:** Consumed by `codespell --ignore-words`.
- **Integration role:** Reduces false positives in typo CI.
- **Risks:** Can mask real typos if list grows without review.
- **Study notes:** Track additions with rationale, especially short/common fragments.

### `sources/base-system/curl/.github/scripts/codespell.sh`
- **Purpose:** Run `codespell` over tracked files with curated exclusions.
- **Important symbols/config:** `git ls-files -z | xargs -0 codespell`; skip list includes generated/special files; ignore regex `spellchecker:disable-line`; ignore words file points to `codespell-ignore.words`.
- **Dependencies:** POSIX shell, `git`, `xargs`, `codespell`.
- **Integration role:** Primary repo-wide spelling gate.
- **Risks:** Exclusion drift may hide issues; relies on `git ls-files` (untracked files not checked).
- **Study notes:** Compare overlap/divergence with `typos` and `pyspelling` scopes.

### `sources/base-system/curl/.github/scripts/distfiles.sh`
- **Purpose:** Compare release tarball file list vs git-tracked list after filtering expected git-only files.
- **Important symbols/config:** `gitonly` regex block; tar listing normalized by removing top-level dir; reports “Only in tarball” and fails if files are “Missing from tarball”.
- **Dependencies:** Bash, `tar`, `sed`, `grep`, `sort`, `diff`, `mktemp`, `git`.
- **Integration role:** Packaging integrity check for release artifacts.
- **Risks:** Complex regex escaping/transformation can misfilter; hidden-file and wildcard patterns are broad.
- **Study notes:** Validate `gitonly` against release policy changes and new metadata files.

### `sources/base-system/curl/.github/scripts/pyspelling.words`
- **Purpose:** Large custom dictionary for documentation spellchecking.
- **Important symbols/config:** Thousands of protocol/tool/people/platform terms and project jargon.
- **Dependencies:** Used by pyspelling dictionary generation.
- **Integration role:** Keeps docs spellcheck signal useful by whitelisting valid domain vocabulary.
- **Risks:** Over-whitelisting can hide mistakes; manual curation burden.
- **Study notes:** Audit near-typo pairs periodically (e.g., similar spellings with/without case/plural).

### `sources/base-system/curl/.github/scripts/pyspelling.yaml`
- **Purpose:** Configure pyspelling for Markdown docs.
- **Important symbols/config:** Matrix entry `Markdown`; `aspell` mode `en`; dictionary from `wordlist.txt`; markdown+html filters; ignores code/pre/strong/em; scoped source glob with explicit exclusions.
- **Dependencies:** `pyspelling`, aspell backend, markdown/html filters.
- **Integration role:** Docs-specific spellcheck pipeline complementing `codespell`/`typos`.
- **Risks:** Source pattern exclusions may miss important docs; ignores may suppress legitimate prose checks in formatted text.
- **Study notes:** Confirm `wordlist.txt` provenance and whether exclusion list still matches doc structure.

### `sources/base-system/curl/.github/scripts/randcurl.pl`
- **Purpose:** Fuzz-ish random CLI option exerciser for `curl`, including direct args and `-K config` mode.
- **Important symbols/config:** Discovers options via `$curl --help all`; random arg/string generators; expected RC set `%commonrc` (`0,1,2,26`); prints failing command/output and exits on unexpected RC.
- **Dependencies:** Perl, runnable curl binary (default `../src/curl`), local filesystem for `config`/`curl-output`.
- **Integration role:** Stress-test command-line parser/behavior quickly in CI/dev loops.
- **Risks:** Writes random files in CWD; command string execution via `system("$cmd ...")` is shell-based; RC allowlist may become stale.
- **Study notes:** Useful to pair with sanitizers/valgrind (comment already present) and isolate execution directory.

### `sources/base-system/curl/.github/scripts/requirements-docs.txt`
- **Purpose:** Pin docs spellcheck dependency set.
- **Important symbols/config:** `pyspelling==2.12.1`.
- **Dependencies:** Python/pip environment.
- **Integration role:** Reproducible docs-check tooling for CI/local runs.
- **Risks:** Version pin can lag security/compat updates.
- **Study notes:** Track pyspelling/aspell compatibility when upgrading.

### `sources/base-system/curl/.github/scripts/requirements-proselint.txt`
- **Purpose:** Pin prose lint dependency.
- **Important symbols/config:** `proselint==0.16.0`.
- **Dependencies:** Python/pip.
- **Integration role:** Reproducible prose lint environment.
- **Risks:** Stale pin vs rule quality/security updates.
- **Study notes:** Verify where proselint is invoked in workflows (not shown in this file set).

### `sources/base-system/curl/.github/scripts/requirements.txt`
- **Purpose:** Pin general script/CI tooling dependencies.
- **Important symbols/config:** `cmakelang`, `codespell`, `pytype`, `reuse`, `ruff` versions pinned.
- **Dependencies:** Python/pip.
- **Integration role:** Shared tooling baseline for style, lint, licensing, typing checks.
- **Risks:** Tight pins can conflict with newer Python runtimes or external actions.
- **Study notes:** Check upgrade cadence and lockstep with CI runner images.

### `sources/base-system/curl/.github/scripts/shellcheck-ci.sh`
- **Purpose:** Shellcheck inline shell snippets embedded in CI YAML files (GitHub Actions + CircleCI).
- **Important symbols/config:** Requires `yq`; extracts `.run` / `.command` strings, wraps with shebang + `set -eu`; replaces GHA expressions with placeholder; uses `SHELLCHECK_OPTS` exclusions/enables.
- **Dependencies:** `git`, `yq`, `sed`, `shellcheck`.
- **Integration role:** Extends shell lint coverage beyond standalone `.sh` files.
- **Risks:** YAML query assumptions may miss nested/templated commands; expression substitution can hide interpolation-related issues.
- **Study notes:** Revisit exclusions (`1090,1091,2086,2153`) and ensure they remain intentional.

### `sources/base-system/curl/.github/scripts/shellcheck.sh`
- **Purpose:** Run shellcheck on repo scripts detected by shell shebang.
- **Important symbols/config:** `git grep` for `#!/usr/bin/env bash|/bin/sh|/bin/bash`; shellcheck excludes `1091,2248` and enables selected checks.
- **Dependencies:** `git`, `xargs`, `shellcheck`.
- **Integration role:** Baseline shell script lint pass.
- **Risks:** Shebang-based discovery can miss shell fragments without shebang.
- **Study notes:** Compare file coverage with `shellcheck-ci.sh` for gaps.

### `sources/base-system/curl/.github/scripts/spellcheck.curl`
- **Purpose:** Curl/libcurl symbol whitelist used during spellcheck preprocessing.
- **Important symbols/config:** Function/type names, callbacks, structs, manpage-like tokens.
- **Dependencies:** Consumed by `cleancmd.pl`.
- **Integration role:** Prevents API identifiers from triggering spelling errors.
- **Risks:** Missing new symbols creates false positives; stale/removed symbols may reduce strictness.
- **Study notes:** Likely needs sync with exported symbol lists during release/update workflows.

### `sources/base-system/curl/.github/scripts/trimmarkdownheader.pl`
- **Purpose:** Remove YAML front matter from a curldown markdown manpage, preserving line count with blank lines.
- **Important symbols/config:** Detects header only if first line is `---`; replaces stripped lines with `"\n"`.
- **Dependencies:** Perl file I/O.
- **Integration role:** Input normalization for downstream doc checks/tools that dislike metadata headers.
- **Risks:** Assumes simple front-matter delimiter semantics; in-place rewrite.
- **Study notes:** Blank-line replacement suggests line-number stability is important for diagnostics.

### `sources/base-system/curl/.github/scripts/typos.sh`
- **Purpose:** Run `typos` checker on tracked files using project config.
- **Important symbols/config:** `git ls-files | typos --isolated --force-exclude --config .github/scripts/typos.toml --file-list -`.
- **Dependencies:** `git`, `typos`.
- **Integration role:** Complementary typo detection pipeline (identifier-aware, config-driven).
- **Risks:** `--force-exclude` means config exclusions are absolute; untracked files skipped.
- **Study notes:** Overlap with `codespell` should be tuned to avoid duplicate noise.

### `sources/base-system/curl/.github/scripts/typos.toml`
- **Purpose:** Custom `typos` policy for ignored identifiers/patterns and excluded files.
- **Important symbols/config:** `extend-ignore-identifiers-re` for protocol/cipher/test tokens; `extend-ignore-re` for inline disable marker; `files.extend-exclude` mirrors known noisy paths.
- **Dependencies:** Parsed by `typos`.
- **Integration role:** Balances typo detection precision in a protocol-heavy codebase.
- **Risks:** Regex breadth can suppress genuine errors; duplicated policy with other spell tools can drift.
- **Study notes:** Cipher/hex/base64 regexes are high-impact; worth periodic targeted review.

### `sources/base-system/curl/.github/scripts/verify-examples.pl`
- **Purpose:** Extract `# EXAMPLE` code blocks from markdown pages, compile them, and run `checksrc` style checks.
- **Important symbols/config:** Writes `test.c` with `#include <curl/curl.h>` and `#line` mapping; injects `checksrc` suppression pragmas; compile flags include strict warnings + legacy/deprecation defines.
- **Dependencies:** Perl, `gcc`, local `include`, `./scripts/checksrc.pl`.
- **Integration role:** Ensures documented examples are syntactically valid and style-checked.
- **Risks:** Assumes `~~~` fenced blocks and `# EXAMPLE` marker format; shared `test.c` can conflict in parallel runs.
- **Study notes:** Error reporting includes original markdown line mapping, useful for docs maintenance.

### `sources/base-system/curl/.github/scripts/verify-synopsis.pl`
- **Purpose:** Extract `# SYNOPSIS` code blocks from man pages and compile-check declarations.
- **Important symbols/config:** Looks for fenced `~~~`; rewrites `, parameter);` to `, ...);` for vararg docs compatibility; compile with strict flags + `-DCURL_DISABLE_TYPECHECK`.
- **Dependencies:** Perl, `gcc`, local `include`.
- **Integration role:** Guards API synopsis correctness in docs.
- **Risks:** Parsing is format-sensitive; writes fixed `test.c`; open calls lack explicit error messages.
- **Study notes:** The vararg rewrite is a targeted doc normalization rule worth validating if synopsis conventions change.

### `sources/base-system/curl/.github/scripts/yamlcheck.sh`
- **Purpose:** Lint all tracked YAML files with project yamllint config.
- **Important symbols/config:** `git ls-files '*.yaml' '*.yml' -z | xargs yamllint --strict --config-data .github/scripts/yamlcheck.yaml`.
- **Dependencies:** `git`, `xargs`, `yamllint`.
- **Integration role:** YAML quality gate for workflows/config files.
- **Risks:** `--strict` with custom relaxed rules may still produce noisy warnings if conventions shift.
- **Study notes:** Check that generated YAML files (if any) are intentionally in/out of tracked scope.

### `sources/base-system/curl/.github/scripts/yamlcheck.yaml`
- **Purpose:** Central yamllint policy.
- **Important symbols/config:** Extends `default`; sets `line-length.max=500` at warning level; disables `braces`, `commas`, `comments`, `document-start`.
- **Dependencies:** Consumed by yamllint.
- **Integration role:** Tailors lint strictness for existing repo YAML style.
- **Risks:** Very permissive line-length and disabled rules can allow readability issues.
- **Study notes:** Rule choices suggest pragmatism for CI/workflow YAML; revisit if style tightening is desired.

