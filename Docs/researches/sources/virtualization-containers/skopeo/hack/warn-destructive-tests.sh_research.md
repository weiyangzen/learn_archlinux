# Research: sources/virtualization-containers/skopeo/hack/warn-destructive-tests.sh

Source group: `group-037211-9b9326cc8bcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/hack/btrfs_installed_tag.sh`
- **Purpose:** Probe whether Btrfs development headers are available; emits `exclude_graphdriver_btrfs` when missing.
- **Important symbols/config:** `CPP`/`CC`, `CPPFLAGS`; compile-preprocess check of `#include <btrfs/ioctl.h>`.
- **Dependencies:** C toolchain preprocessor, system Btrfs headers.
- **Integration role:** Likely consumed by build/test tag logic to skip Btrfs graphdriver-related paths.
- **Risks:** Silent failure (`/dev/null` redirection) can hide root cause; assumes header presence is sufficient proxy for feature readiness.
- **Study notes:** This script is negative-gating (prints exclusion token on failure, not success).

## `sources/virtualization-containers/skopeo/hack/get_ci_vm.sh`
- **Purpose:** Entry and adapter script for obtaining/debugging Cirrus-CI-like VMs via `quay.io/libpod/get_ci_vm`.
- **Important symbols/config:** `--config` outputs VM/repo settings (`GCLOUD_*`, `DESTDIR`, `UPSTREAM_REPO`); `--setup` delegates to `${GOSRC}/${SCRIPT_BASE}/runner.sh setup`; `GET_CI_VM` context guard.
- **Dependencies:** `podman`, Google Cloud auth/config files, get_ci_vm container image.
- **Integration role:** Bridges repository-specific config into shared CI VM tooling; also local developer workflow for reproducing CI tasks.
- **Risks:** Hardcoded cloud project/image values may drift; volume mounts and `:O` overlay semantics are Podman-specific; weak quoting on some vars.
- **Study notes:** Script has two modes: container-callback mode (`--config`/`--setup`) and user-facing VM launch mode (default).

## `sources/virtualization-containers/skopeo/hack/get_fqin.sh`
- **Purpose:** Resolve CI dev container FQIN so local tooling matches CI image selection.
- **Important symbols/config:** Prefers env `SKOPEO_CIDEV_CONTAINER_FQIN`; runtime detection `podman` then fallback `docker`; parses `.cirrus.yml` through `cirrus-ci_env.py`.
- **Dependencies:** Container runtime, `quay.io/libpod/get_ci_vm:latest`, `grep/awk/tr`.
- **Integration role:** Makefile helper for consistent local-vs-CI container identity.
- **Risks:** Text-pipeline parsing is brittle; assumes specific Cirrus env naming (`"Skopeo Test"`); no explicit error handling if parse yields empty.
- **Study notes:** Read-only mount of repo indicates pure metadata extraction behavior.

## `sources/virtualization-containers/skopeo/hack/libsubid_tag.sh`
- **Purpose:** Detect usable `libsubid` support at build time; prints `libsubid` when compile+link test succeeds.
- **Important symbols/config:** `GO env GOOS` Linux gate; temp dir with trap cleanup; compile snippet includes ABI switch (`SUBID_ABI_MAJOR >= 4` => `subid_get_uid_ranges`, else `get_subuid_ranges`).
- **Dependencies:** Go toolchain (for GOOS check), C compiler/linker, `shadow/subid.h`, `-l subid`.
- **Integration role:** Feature tag emission for conditional compilation/use of subid functionality.
- **Risks:** ABI macro assumptions may fail on exotic distros; silent stderr/stdout suppression hides diagnostics.
- **Study notes:** Good example of forward/backward ABI compatibility probing in shell.

## `sources/virtualization-containers/skopeo/hack/man-page-checker`
- **Purpose:** Cross-check consistency across man-page filenames, NAME/SYNOPSIS sections, parent `skopeo.1.md` subcommand table, and runtime `--help` usage.
- **Important symbols/config:** `rc` aggregate exit status; passes 1/2/3; helper `compare_usage()` compares normalized man vs help syntax.
- **Dependencies:** `grep/sed/awk/expr`, markdown docs under `docs`, built executable `../bin/$cmd`.
- **Integration role:** Documentation QA gate ensuring internal coherence and help/man sync.
- **Risks:** Parsing depends on strict markdown formatting conventions; false positives possible with formatting changes; assumes binaries exist and are runnable.
- **Study notes:** It is a “between-manpages + synopsis/help” checker, explicitly distinct from `xref-helpmsgs-manpages`.

## `sources/virtualization-containers/skopeo/hack/sqlite_tag.sh`
- **Purpose:** Probe for SQLite headers; emits `libsqlite3` when available.
- **Important symbols/config:** `CPP`/`CC`, `CPPFLAGS`; preprocess include test for `<sqlite3.h>`.
- **Dependencies:** C preprocessor/compiler and SQLite dev headers.
- **Integration role:** Build tag/feature switch enabling SQLite-backed code paths.
- **Risks:** Header-only check may pass even when linker/runtime libs are missing.
- **Study notes:** Opposite emission semantics from `btrfs_installed_tag.sh` (success token vs failure token).

## `sources/virtualization-containers/skopeo/hack/test-system.sh`
- **Purpose:** Prepare container storage config for destructive/system tests, then run `bats --tap systemtest`.
- **Important symbols/config:** `SKOPEO_CONTAINER_TESTS`, `CI`, optional rewrite/create `/etc/containers/storage.conf`, force `CONTAINERS_STORAGE_CONF`.
- **Dependencies:** `bats`, writable `/etc/containers`, container stack expectations (Podman/Skopeo storage logic).
- **Integration role:** Normalizes test environment to avoid overlay-on-overlay issues inside containers.
- **Risks:** Destructive host config edits; conditional semantics are subtle (`SKOPEO_CONTAINER_TESTS` true both in some VM and container contexts).
- **Study notes:** Core nuance is “safe-to-modify” vs “needs VFS override”; comments document historical complexity.

## `sources/virtualization-containers/skopeo/hack/tree_status.sh`
- **Purpose:** Fail when git worktree is dirty.
- **Important symbols/config:** `git status --porcelain` parsed into `STATUS`; non-empty triggers exit 1.
- **Dependencies:** Git.
- **Integration role:** Clean-tree guard before operations that assume committed/synced state (e.g., vendor sync checks).
- **Risks:** Any untracked/temporary file causes failure; message references `vendor.conf` specifically, so intent may be broader than implementation.
- **Study notes:** Minimal deterministic cleanliness check used as a CI/preflight primitive.

## `sources/virtualization-containers/skopeo/hack/validate-git-marks.sh`
- **Purpose:** Detect unresolved merge-conflict markers in tracked files (excluding `vendor/`).
- **Important symbols/config:** File list from `git ls-tree`; grep pattern for `<<<<<<<`, `>>>>>>>`, `=======`; accumulates `badFiles`.
- **Dependencies:** Git, grep.
- **Integration role:** CI/review hygiene gate preventing conflict artifacts from landing.
- **Risks:** Uses `grep -r` on single files (inefficient/odd); unquoted command substitution in test can misbehave on grep errors/large output.
- **Study notes:** Restricts scan to `HEAD`-tracked paths, so untracked files are ignored by design.

## `sources/virtualization-containers/skopeo/hack/validate-vet.sh`
- **Purpose:** Run `go vet` with build tags and fail on findings.
- **Important symbols/config:** `BUILDTAGS` passed to `go vet -tags=... ./...`; captures stderr/stdout into `errors`.
- **Dependencies:** Go toolchain.
- **Integration role:** Static-analysis quality gate in developer/CI workflows.
- **Risks:** Capturing full output in a variable can be heavy; no `set -e`, so relies solely on output emptiness, not exit code semantics.
- **Study notes:** User-friendly failure message suggests local reproduction command.

## `sources/virtualization-containers/skopeo/hack/warn-destructive-tests.sh`
- **Purpose:** Warn developers when running tests directly on host without enabling destructive/container-test mode.
- **Important symbols/config:** Exports default `SKOPEO_CONTAINER_TESTS=0`; warns when `SKOPEO_CONTAINER_TESTS=="0"` and `CI!="true"`; `sleep 5`.
- **Dependencies:** None beyond shell.
- **Integration role:** Safety UX guard steering users toward safer Makefile targets.
- **Risks:** Only warning (non-blocking), so unsafe runs still proceed; CI detection is string-based and strict.
- **Study notes:** Messaging clarifies that `-local` Make targets are intentionally limited/skipping important items.

## `sources/virtualization-containers/skopeo/hack/xref-helpmsgs-manpages`
- **Purpose:** Perl modulino that recursively cross-references `skopeo --help` command/flag trees against `docs/skopeo*.1.md`.
- **Important symbols/config:** `Default_Skopeo`, `SKOPEO` env override, `Docs_Path`, global `$Errs`; main flows `skopeo_help`, `skopeo_man`, `xref_by_help`, `xref_by_man`; CLI opts via `Getopt::Long`.
- **Dependencies:** Perl 5.14+, skopeo binary, markdown docs, Cobra-style help output formatting assumptions.
- **Integration role:** Strong doc/runtime parity checker complementary to `man-page-checker`; catches missing flags/commands in either direction.
- **Risks:** Parser is format-sensitive (markdown conventions, help section labels); known noisy behavior (`FIXME` in `xref_by_man`); recursion depends on stable subcommand/help structure.
- **Study notes:** Distinguishes command-tree keys and flag keys as nested hashes; `_path` metadata supports clearer diagnostics.

