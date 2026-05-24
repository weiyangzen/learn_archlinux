# Research: sources/security/gnutls/devel/abi-unchecked-symbols.txt

Source group: `group-026519-a2922d0726ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/devel/README-ci.freebsd.md`
- **Purpose:** Runbook to provision a FreeBSD host as a GitLab Runner for GnuTLS CI.
- **Important symbols/config:** Creates `gitlab-runner` user/group, installs runner binary, writes `/usr/local/etc/rc.d/gitlab_runner`, sets `gitlab_runner_enable=YES`; exports `GNULIB_SRCDIR` and `GNULIB_TOOL` in service start.
- **Dependencies:** FreeBSD `pkg`, long package list (toolchain + crypto libs), `daemon`, `sysrc`, `service`, `git`.
- **Integration role:** Enables self-hosted FreeBSD CI and prepares shared `/builds/common/gnulib` checkout.
- **Risks:** Pulls runner binary from `latest` URL (non-pinned); rc script `status` logic looks inverted; hardcoded paths assume host layout.
- **Study notes:** Good reference for reproducing CI parity and debugging FreeBSD-specific failures.

### FILE: `sources/security/gnutls/devel/abi-unchecked-symbols`
- **Purpose:** Explicit list of symbols excluded from ABI checking.
- **Important symbols/config:** `_gnutls_*` entries versioned `@@GNUTLS_PRIVATE`.
- **Dependencies:** Used by ABI tooling in `devel` workflow.
- **Integration role:** Prevents private/internal symbols from generating ABI noise.
- **Risks:** If public-relevant symbol is misclassified private, ABI regressions could be missed.
- **Study notes:** Cross-check with exported symbol lists when triaging ABI diffs.

### FILE: `sources/security/gnutls/devel/abi-unchecked-symbols.txt`
- **Purpose:** Human-readable policy note for unchecked ABI symbols.
- **Important symbols/config:** `GNUTLS_PRIVATE: All symbols skipped they are private.`
- **Dependencies:** Companion doc for ABI scripts/reports.
- **Integration role:** Documents why skipped symbols are acceptable.
- **Risks:** Overly broad wording can mask accidental non-private exposure.
- **Study notes:** Keep synced with actual suppression behavior.

### FILE: `sources/security/gnutls/devel/check-headers.sh`
- **Purpose:** Enforce local-header include style (`"foo.h"` not `<foo.h>`) under `lib/`, `src/`, `tests/`.
- **Important symbols/config:** Modes `check`/`--format`; builds regex sets from `git ls-files`; excludes `lib/includes` and `lib/dlwrap`.
- **Dependencies:** `git`, `grep`, `sed`, `paste`, POSIX shell.
- **Integration role:** Style/consistency guard for include semantics across tree.
- **Risks:** Regex generation may be fragile with unusual filenames; relies on GNU-like `sed -i`.
- **Study notes:** Useful pre-commit cleanup tool before formatting/style CI jobs.

### FILE: `sources/security/gnutls/devel/check_if_signed`
- **Purpose:** CI gate to enforce DCO-style `Signed-off-by` matching commit author email.
- **Important symbols/config:** Uses `CI_MERGE_REQUEST_TARGET_BRANCH_NAME` fallback to upstream master; checks each commit body.
- **Dependencies:** `git`, GitLab CI env vars, network fetch from `gitlab.com/gnutls/gnutls.git`.
- **Integration role:** Blocks unsigned or mismatched-signoff commits in MR pipelines.
- **Risks:** `git remote add` fails if remote already exists; strict email match can fail on alias/case variations.
- **Study notes:** Core compliance control for contribution policy.

### FILE: `sources/security/gnutls/devel/ci-local.sh`
- **Purpose:** Run GitLab CI jobs locally via `gitlab-ci-local` with workarounds.
- **Important symbols/config:** Env knobs `CI_REGISTRY`, `CONTAINER_EXECUTABLE`, `SKIP_COMMIT_CHECK`, `CLONE_SUBMODULES`; generates `.gitlab-ci-local.yml`.
- **Dependencies:** `gitlab-ci-local`, `yq`, `rsync`, `git`, `podman`/`docker`, shell utilities.
- **Integration role:** Developer productivity path for reproducing CI jobs without pushing.
- **Risks:** Temp repo commit may fail if local git identity missing; heuristic overrides can diverge from real CI behavior.
- **Study notes:** Key for fast iteration and container-runtime compatibility quirks.

### FILE: `sources/security/gnutls/devel/cppcheck.suppressions`
- **Purpose:** Suppression database for known/accepted `cppcheck` findings.
- **Important symbols/config:** Suppresses categories like `allocaCalled`, `variableScope`, `uninitvar`, `invalidLifetime` at specific files/lines.
- **Dependencies:** `cppcheck` using this suppression file.
- **Integration role:** Keeps static-analysis CI signal clean by muting acknowledged false positives or accepted patterns.
- **Risks:** Stale suppressions can hide newly introduced real defects nearby.
- **Study notes:** Review periodically when touched files change substantially.

### FILE: `sources/security/gnutls/devel/gen-ciphersuite-names.py`
- **Purpose:** Generate mapping between GnuTLS ciphersuite macro names and IANA canonical TLS names.
- **Important symbols/config:** `read_c()`, `read_csv()`, `UNASSIGNED` fallback map; outputs tab-separated pairs.
- **Dependencies:** Python stdlib (`argparse`, `csv`, `re`), input C file + IANA CSV.
- **Integration role:** Maintainer helper for keeping ciphersuite naming alignment.
- **Risks:** Assumes all GnuTLS suite IDs exist in CSV or `UNASSIGNED`; missing keys trigger runtime errors.
- **Study notes:** Data-shape assumptions are strict; validate inputs before automation runs.

### FILE: `sources/security/gnutls/devel/generate-dlwrap.sh`
- **Purpose:** Regenerate checked-in dynamic-loader wrappers under `lib/dlwrap/*`.
- **Important symbols/config:** `DLWRAP` tool; per-library generation commands for zlib, zstd, brotli, TSS2 with prefixes/header guards/symbol files/licenses.
- **Dependencies:** `dlwrap`, system headers in `/usr/include`, shell tools.
- **Integration role:** Produces wrapper sources used by runtime optional loading.
- **Risks:** Hardcoded include paths and soname placeholders are platform-sensitive; generation not in normal build, so drift is possible.
- **Study notes:** Run only in maintainer workflows; commit generated diffs.

### FILE: `sources/security/gnutls/devel/git-template`
- **Purpose:** Commit template snippet enforcing `Signed-off-by` line.
- **Important symbols/config:** Placeholder identity format.
- **Dependencies:** Git commit template configuration.
- **Integration role:** Helps contributors satisfy signoff checks.
- **Risks:** Placeholder can be left unchanged if user misconfigures template.
- **Study notes:** Pairs directly with `check_if_signed`.

### FILE: `sources/security/gnutls/devel/gnutls-ktls.config`
- **Purpose:** Minimal config enabling kernel TLS mode.
- **Important symbols/config:** `[global]` + `ktls = true`.
- **Dependencies:** Consumer must support this config schema.
- **Integration role:** Toggle file for KTLS-related tests or runtime behavior.
- **Risks:** Enabling KTLS on unsupported kernels/configs can change test outcomes.
- **Study notes:** Treat as targeted feature-flag fixture.

### FILE: `sources/security/gnutls/devel/import-from-nettle.sh`
- **Purpose:** Script scaffold to import/backport files from upstream nettle with local rewrites.
- **Important symbols/config:** `IMPORTS`/`PUBLIC` lists, include rewrite to `<nettle/...>`, assert include pruning, header-guard/symbol prefix rewriting.
- **Dependencies:** Shell, `cp`, `sed`, `grep`; local `devel/nettle` clone.
- **Integration role:** Vendor-sync path for `lib/nettle/backport`.
- **Risks:** Pattern-based rewrites are brittle; currently empty `IMPORTS` means no-op unless edited.
- **Study notes:** Understand rewrite stages before enabling new imports.

### FILE: `sources/security/gnutls/devel/import-minitasn1.sh`
- **Purpose:** Copy selected libtasn1 sources into bundled `lib/minitasn1` and stamp version macros.
- **Important symbols/config:** Fixed `IMPORTS` list; derives `ASN1_VERSION*` via `git describe`; substitutes placeholders in `libtasn1.h`.
- **Dependencies:** Local `devel/libtasn1` git repo, shell utilities, `git`.
- **Integration role:** Maintains vendored minitasn1 subset used by GnuTLS.
- **Risks:** Version parsing assumptions can break on unusual tag formats.
- **Study notes:** Verify generated `libtasn1.h` values after upstream updates.

### FILE: `sources/security/gnutls/devel/indent-gnutls`
- **Purpose:** Formatting/check wrapper around `clang-format` for C/C headers.
- **Important symbols/config:** `--check` vs default in-place mode, `--parallel/-p`; excludes `devel/`, `lib/dlwrap/`, `lib/crau/`.
- **Dependencies:** `clang-format`, `git`, `xargs`, shell.
- **Integration role:** Enforces code style in contributor and CI workflows.
- **Risks:** Parallel xargs can make error attribution noisier; excludes require maintenance as tree evolves.
- **Study notes:** Primary formatter entrypoint for project C sources.

### FILE: `sources/security/gnutls/devel/libgnutls.abignore`
- **Purpose:** libabigail suppression spec for acceptable ABI differences.
- **Important symbols/config:** Suppresses `GNUTLS_PRIVATE_3_4`, `_gnutls*`, max-enumerator churn, FIPS-only symbols, documented benign return-type change.
- **Dependencies:** `abidiff`/libabigail in ABI-check pipeline.
- **Integration role:** Reduces false ABI alarms while preserving public ABI gating.
- **Risks:** Suppression creep can hide real ABI regressions; trailing “should be removed” section needs lifecycle discipline.
- **Study notes:** Critical file to inspect when ABI checks unexpectedly pass/fail.

### FILE: `sources/security/gnutls/devel/lsan.supp`
- **Purpose:** LeakSanitizer suppression file.
- **Important symbols/config:** `leak:__gmp_default_allocate`.
- **Dependencies:** LSan/ASan runtime honoring suppression file.
- **Integration role:** Mutes known allocator leak report from GMP path.
- **Risks:** Could hide genuine leak chains that pass through same allocator symbol.
- **Study notes:** Keep narrow; expand only with strong justification.

### FILE: `sources/security/gnutls/devel/preserve-timestamp`
- **Purpose:** Save/restore mtimes for tracked files (including submodules) to stabilize timestamp-sensitive workflows.
- **Important symbols/config:** Modes `--save`/`--restore`, optional `--verbose`; timestamp format from `stat --printf="@%.Y "`.
- **Dependencies:** `git`, GNU `stat`, `touch -d`, shell.
- **Integration role:** Helps reproducibility/caching around generated artifacts and build systems.
- **Risks:** Filename parsing via `read t f` is fragile for whitespace in paths; GNU-specific `stat` reduces portability.
- **Study notes:** Validate platform compatibility before using outside GNU userlands.

### FILE: `sources/security/gnutls/devel/release-steps.md`
- **Purpose:** Maintainer checklist for GnuTLS release execution.
- **Important symbols/config:** Milestone management, NEWS/version/soname updates, ABI dump/check steps, signed tags/tarballs, FTP + Windows artifacts, announcements.
- **Dependencies:** GitLab, GPG, `make distcheck`, abi-dump submodule/repo, ftp upload access, CI artifacts.
- **Integration role:** Operational backbone for consistent, auditable releases.
- **Risks:** Largely manual sequence; missed step can cause ABI, packaging, or announcement inconsistency.
- **Study notes:** High-value document for release readiness reviews and process automation candidates.

### FILE: `sources/security/gnutls/devel/symbols.last`
- **Purpose:** Baseline exported symbol/version map for libgnutls ABI tracking.
- **Important symbols/config:** Version nodes (`GNUTLS_3_4` … `GNUTLS_3_8_13`) and exhaustive `symbol@version` entries for public API.
- **Dependencies:** ABI validation/release tooling that compares expected exports.
- **Integration role:** Canonical snapshot for symbol-version stability across releases.
- **Risks:** Large manual artifact is easy to desync from actual linker exports; incorrect updates can break compatibility guarantees.
- **Study notes:** When touching public API, update this alongside ABI checks and `abignore` rationale.

### FILE: `sources/security/gnutls/devel/tsan.supp`
- **Purpose:** ThreadSanitizer suppressions for known inherent races.
- **Important symbols/config:** Suppresses races in `_gnutls_io_write_buffered`, `_gnutls_io_write_flush`, `reset_errno`, `check_session_status`.
- **Dependencies:** TSan runtime with suppression support.
- **Integration role:** Keeps concurrency testing focused on actionable races.
- **Risks:** Suppression scope may conceal regressions in nearby synchronization logic.
- **Study notes:** Revisit suppressed sites after transport/session refactors.

