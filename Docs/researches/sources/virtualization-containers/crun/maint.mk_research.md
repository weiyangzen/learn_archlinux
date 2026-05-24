# Research: sources/virtualization-containers/crun/maint.mk

Source group: `group-029439-dc82f12395ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/crun/maint.mk`

**Purpose**
- Central maintainer automation fragment (from gnulib style) for code hygiene, release gating, packaging, announcement generation, and auxiliary maintenance tasks.
- Defines `syntax-check` ecosystem (`sc_*` rules), release entry points (`alpha`, `beta`, `stable`, `release`), and maintenance helpers (coverage, po refresh, gnulib patch refresh, copyright updates).

**Important Symbols / Configuration**
- Core tool vars: `AWK`, `GREP`, `SED`, `GIT`, `VC`, `VC_LIST`, `VC_LIST_EXCEPT`.
- Release controls: `RELEASE`, `RELEASE_TYPE`, `RELEASE_TYPES`, `release-type`, `gnu_rel_host`, `url_dir_list`, `release_archive_dir`, `prev_version_file`, `PREV_VERSION`.
- Generic check engines:
  - `_sc_search_regexp`: reusable prohibit/require scanner with file-selection and filters.
  - `_sc_header_without_use`: enforces “include only if used” for many headers.
- Check collections: auto-discovers `sc_*` rules, wraps them with timing (`%.m`, `%.z`), binds to `syntax-check`.
- Release pipeline targets: `writable-files`, `vc-diff-check`, `news-check`, `distcheck`, `dist`, `announcement`, `release-prep`, `upload`.
- Project customization hooks expected in `cfg.mk`: exclusion regexes, release host/url overrides, NEWS format regex, extra exceptions, tight-scope exports, etc.

**Dependencies**
- Heavy shell tooling dependency: GNU `make`, `grep`, `sed`, `awk`, `perl`, `xargs`, `find`, `diff`, `md5sum`, `date`, `git`, `gpg/gpgv`, `wget`, `lcov/genhtml`, `indent`, autotools commands.
- Depends on repository helper scripts under `$(_build-aux)` (e.g., `vc-list-files`, `announce-gen`, `gnupload`, `do-release-commit-and-tag`, `gendocs.sh`).
- Optional but important: `gnulib` checkout for header/macro derived checks and version stamping.

**Integration Role**
- Acts as policy and process enforcement layer for the project lifecycle:
  - Pre-commit/pre-release style and semantic checks.
  - Release integrity checks (clean VC state, NEWS/version consistency, submodule-publicity).
  - Artifact/release communication preparation.
  - Ongoing maintenance utilities (translations, formatting, coverage, gnulib patch maintenance).
- Likely included from top-level Makefile flow via gnulib maintainer module conventions.

**Risks / Fragility**
- GNU-specific behavior is assumed in multiple rules; portability to non-GNU userlands is limited.
- Many checks rely on regex heuristics and can false-positive/false-negative in edge syntax cases.
- `xargs`/whitespace handling can be fragile for unusual filenames.
- Release targets perform stateful actions (`commit`, tags, symlink/chmod, writing `.prev-version`/`NEWS`); misuse can mutate repo unexpectedly.
- Some rules depend on optional files (`cfg.mk`, `NEWS`, `po/POTFILES.in`, test scripts); behavior becomes skip-or-fail based on presence.

**Study Notes**
- First read path: `syntax-check` construction, then `_sc_search_regexp`, then high-level release targets (`alpha/beta/stable/release`).
- Track which `sc_*` rules are project-relevant vs inherited defaults; many are override-friendly through `cfg.mk`.
- For adapting this file, focus on:
  - `VC_LIST_EXCEPT` filtering model.
  - Release-type resolution and GNU host/url selection logic.
  - Targets that modify git state (`release-prep`, `release-commit`).
- When debugging check failures, inspect the specific `sc_*` rule’s `prohibit/require/exclude` and file-selection parameters first.

