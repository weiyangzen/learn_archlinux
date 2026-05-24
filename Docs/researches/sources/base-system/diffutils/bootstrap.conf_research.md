# Research: sources/base-system/diffutils/bootstrap.conf

Source group: `group-001466-43747d9c43c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/diffutils/bootstrap`

- **Purpose**: Generated top-level bootstrap driver for Diffutils. It orchestrates two phases: `autopull` (network fetch/sync of gnulib and translations) and `autogen` (local regeneration via autotools/gnulib).
- **Important symbols/config**:
  - Phase toggles/options: `--pull`, `--gen`, `--copy`, `--no-git`, `--skip-po`, `--bootstrap-sync`.
  - Key dirs/vars: `build_aux=build-aux`, `source_base=lib`, `m4_base=m4`, `tests_base=tests`, `GNULIB_SRCDIR`, `GNULIB_REFDIR`, `GNULIB_URL`.
  - Hook extension points (usually overridden in `bootstrap.conf`): `bootstrap_option_hook`, `bootstrap_post_pull_hook`, `bootstrap_post_import_hook`, `bootstrap_epilogue`.
  - Prereq/version machinery: `check_build_prerequisites`, `check_versions`, `get_version`, `sort_ver`.
- **Dependencies**:
  - Heavy reliance on GNU build toolchain (`autoconf`, `automake`, `autoreconf`, `autopoint`, `libtoolize` when needed, `wget`, `perl`, etc.).
  - Git is primary for gnulib acquisition unless `--no-git` + valid `GNULIB_SRCDIR`.
- **Integration role**:
  - Reads `bootstrap.conf` to inject package-specific module lists, prerequisite versions, and post-processing hooks.
  - Imports gnulib modules/files, regenerates `configure`/`Makefile.in`, updates gettext metadata, and prepares project for `./configure`.
- **Risks/edge cases**:
  - Network and git-state sensitivity (submodules, shallow fetch behavior, revision pinning, legacy git capabilities).
  - Uses `eval` for `po_download_command_format`; customization errors can break or become unsafe.
  - Running outside checked-out tree is explicitly treated as risky unless `--force`.
- **Study notes**:
  - Conceptually split into reusable funclib + package policy from `bootstrap.conf`.
  - Good place to study gnulib lifecycle: source selection, sync/upgrades, import, autoreconf ordering constraints.

## `sources/base-system/diffutils/bootstrap.conf`

- **Purpose**: Diffutils-specific policy overlay for the generic bootstrap script.
- **Important symbols/config**:
  - `gnulib_modules`: large curated module set for core code + maintainer tooling.
  - `avoided_gnulib_modules` / `avoided_gnulib_tests`: explicitly drops locale/multibyte-sensitive pieces and related tests.
  - `gnulib_tool_option_extras`: enables tests import (`--with-tests`, `--tests-base=gnulib-tests`), symlink mode, local overrides.
  - `buildreq`: minimum tool versions and required tools for bootstrap.
  - Hooks:
    - `bootstrap_post_import_hook`: touches `ChangeLog`, copies `tests/init.sh`, resolves/copies `pkg.m4`.
    - `bootstrap_epilogue`: patches generated files, installs git hooks if possible.
- **Dependencies**:
  - `aclocal`, `pkg-config` macro path (`pkg.m4`), `perl`, `git`, `cp --backup` behavior.
- **Integration role**:
  - Defines what bootstrap imports and how resulting tree is post-processed for Diffutils conventions and maintainer workflow.
- **Risks/edge cases**:
  - Fails hard if `pkg.m4` cannot be located.
  - Epilogue modifies generated gettext files with Perl substitutions; upstream template changes may break regex patch assumptions.
- **Study notes**:
  - This file captures Diffutils’ deliberate “no multibyte C locale concern” stance via avoided modules/tests and is the quickest summary of build-time policy decisions.

## `sources/base-system/diffutils/cfg.mk`

- **Purpose**: Maintainer customization layer for `maint.mk` checks, release metadata, and local helper targets.
- **Important symbols/config**:
  - Release/doc metadata: `url_dir_list`, `manual_title`, `bootstrap-tools`, `announcement_Cc_`.
  - Syntax-check tuning: `local-checks-to-skip`, multiple `exclude_file_name_regexp--...`.
  - Build behavior: `export VERBOSE = yes`, `_gl_TS_extern` customization, `codespell_ignore_words_list`.
  - Local state helpers: `config-save` / `config-compare` using `._config-state` snapshots of `lib/config.h` and `config.status`.
- **Dependencies**:
  - Assumes GNU make + `maint.mk` infrastructure and standard tools (`diff`, `date`, `ln`, `cp`).
- **Integration role**:
  - Central package policy for maintainer CI-style checks and release automation consistency.
- **Risks/edge cases**:
  - `config-save/config-compare` ignore selected volatile macros only; additional volatile fields could cause noisy diffs.
  - Skip/exclude lists can hide real issues if over-broad.
- **Study notes**:
  - Read alongside gnulib `maint.mk` rules to understand which checks are intentionally relaxed for this project.

## `sources/base-system/diffutils/configure.ac`

- **Purpose**: Autoconf entrypoint defining package identity, feature tests, gnulib init, warning policy, i18n, and generated outputs.
- **Important symbols/config**:
  - `AC_INIT` uses `build-aux/git-version-gen` for dynamic versioning.
  - Gnulib setup: `gl_EARLY`, `gl_USE_SYSTEM_EXTENSIONS`, `gl_INIT`, plus multiple `AC_DEFINE` knobs optimizing for single-threaded/non-VLA behavior.
  - Locale/multibyte policy overrides: cached guesses for `mbrtowc`/`mbrtoc32` in C locale.
  - Linux-specific runtime test: `du_cv_O_PATH_fstat` via `AC_RUN_IFELSE`, defining `O_PATH_SUPPORTS_FSTAT` when available.
  - Warning control:
    - `--enable-gcc-warnings[=no|yes|expensive]`
    - Auto-enables warnings in git checkouts with sufficiently new GCC.
    - Adds `-Werror` and curated warn flags via gnulib macros.
  - i18n tooling: external gettext, custom `XGETTEXT` wrapper using `exgettext`.
- **Dependencies**:
  - Autoconf/automake/gettext/gnulib macro stack; compile/run tests depend on build-vs-host context.
- **Integration role**:
  - Produces project `Makefile`s and `lib/config.h`, bridging source policy to generated build system.
- **Risks/edge cases**:
  - `AC_RUN_IFELSE` tests are guessed during cross-compilation (`guessing no` path), which can alter feature enablement.
  - Warning policy tied to compiler identity/version parsing.
- **Study notes**:
  - Key file for portability intent: many explicit `AC_DEFINE`s document which standards/locale/thread corner cases Diffutils chooses to ignore for practicality.

## `sources/base-system/diffutils/dist-check.mk`

- **Purpose**: Extra distribution verification targets beyond default `distcheck`, focused on install correctness, path tainting, and tarball reproducibility.
- **Important symbols/config**:
  - `taint-distcheck`: builds/tests from space-tainted paths and protected fake `$HOME` to catch unsafe test/build behavior.
  - `install-transform-check`: validates `--program-transform-name` affects binaries/manpages consistently.
  - `my-instcheck`: verifies expected install footprint for built programs/manpages.
  - `coreutils-path-check`: injects failing shadow binaries into `PATH` to detect tests accidentally invoking system tools.
  - Tar extraction strategy picks fastest archive type (`xz`/`gz`/`bz2`) via `DIST_ARCHIVES`.
- **Dependencies**:
  - GNU make shell constructs, tar tools (`AMTAR`), standard Unix utilities, and availability of generated dist archives.
- **Integration role**:
  - Augments maintainer release gates (`my-distcheck`) to reduce regressions that only appear in packaged artifacts or hostile environments.
- **Risks/edge cases**:
  - Marked as somewhat coreutils-centric; portability assumptions may not generalize.
  - Uses aggressive cleanup and path manipulation; failures can be noisy and environment-sensitive.
- **Study notes**:
  - Useful reference for hardening release QA: especially PATH poisoning and tainted-path checks.

## `sources/base-system/diffutils/exgettext`

- **Purpose**: Shell wrapper around `xgettext` for Diffutils’ msgid conventions, adding extraction intelligence not provided by plain gettext scanning.
- **Important symbols/config**:
  - Forces `C` locale (`LANG`, `LANGUAGE`, `LC_ALL`) for deterministic parsing.
  - Parses `--directory=` and `--files-from=` inputs to locate scan targets.
  - AWK generator `generate_keyword_options`: finds functions whose parameter names end with `msgid`, emits `--keyword=...` options dynamically.
  - AWK generator `generate_emsgids`: extracts `%e...}`-style embedded message IDs and feeds synthetic `_()` calls to `xgettext` stdin.
- **Dependencies**:
  - `awk` (configurable via `AWK`), `expr`, and external `xgettext`.
- **Integration role**:
  - Wired from `configure.ac` (`XGETTEXT=... exgettext ...`) so gettext catalog generation includes project-specific translatable strings.
- **Risks/edge cases**:
  - Heuristic source parsing can miss unusual formatting/macros or produce false positives if patterns change.
  - Relies on `%` semantics in extracted embedded strings; unconventional content may be skipped.
- **Study notes**:
  - Good example of lightweight preprocessor augmentation for localization pipelines without modifying upstream gettext.

