# Research: sources/base-system/e2fsprogs/util/android-README.version.in

Source group: `group-001992-c0f751bccfbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/util/Makefile.in`
- **Purpose:** Build helper utilities in `util/` (`subst`, `mkutf8data`, `copy_sparse`, `symlinks`) and generate script wrappers (`install-symlink`, `gen-tarball`) via `config.status`.
- **Important symbols/config:** `PROGS`, pattern rule `.c.o` using `$(BUILD_CC)` and static checks (`CHECK_CMD`, `CPPCHECK_CMD`), synthetic `dirpaths.h` for `subst`.
- **Dependencies:** Autoconf substitutions (`@MCONFIG@`, `config.status`), source files `subst.c`, `mkutf8data.c`, and other util C files.
- **Integration role:** Central build entry for util-side build tools used by packaging and codegen workflows.
- **Risks:** Mix of generated and compiled tools can hide stale artifacts; `clean`/`distclean` logic is manual and may miss new generated files.
- **Study notes:** `tarballs` target delegates to generated `gen-tarball`; `install-symlink` script is configured, not compiled.

### `sources/base-system/e2fsprogs/util/all.exclude`
- **Purpose:** Exclusion list consumed by tarball generation.
- **Important symbols/config:** Pattern-like entries (`build[^/]*`, `.git`, `.hg`, `Meta`, etc.).
- **Dependencies:** Used by `util/gen-tarball.in`.
- **Integration role:** Keeps distribution tarballs free of VCS/build/patch metadata.
- **Risks:** Regex/glob expectations depend on `tar -X` matching semantics; easy to drift from repo layout.
- **Study notes:** Contains project-specific exclusions (`README.subset`, `powerquest`, `po` artifacts).

### `sources/base-system/e2fsprogs/util/android-README.version.in`
- **Purpose:** Template for Android-facing version metadata.
- **Important symbols/config:** `@VER@`, `@FN@` placeholders; `BugComponent: 95221`.
- **Dependencies:** Filled by `util/gen-android-files` via `sed`.
- **Integration role:** Produces `README.version` included in Android generated-file commit flow.
- **Risks:** Hardcoded URL layout depends on kernel.org path conventions.
- **Study notes:** `Version` field tracks filename variant (`FN`), not necessarily raw semantic version.

### `sources/base-system/e2fsprogs/util/android_config.h`
- **Purpose:** Android-oriented static config header replacing autoconf outputs.
- **Important symbols/config:** Feature macros (`HAVE_*`), platform guards (`__APPLE__`, `__linux__`, `_WIN32`), `ENABLE_LIBSPARSE`, `ROOT_SYSCONFDIR`.
- **Dependencies:** Copied to `lib/config.h` by `gen-android-files`.
- **Integration role:** Enables cross-platform build behavior in Android pipeline without full configure step.
- **Risks:** Manual macro curation can get stale vs upstream probe-based config.
- **Study notes:** Linux-only filesystem/ioctl capabilities are explicitly gated.

### `sources/base-system/e2fsprogs/util/android_types.h`
- **Purpose:** Provide Linux-style integer/endian typedefs for Android-generated headers.
- **Important symbols/config:** `__u*` typedefs, `_LINUX_TYPES_H` guard strategy, `__le*`/`__be*` bitwise-tagged types.
- **Dependencies:** `stdint.h`; copied/retagged into `ext2_types.h`, `blkid_types.h`, `uuid_types.h`.
- **Integration role:** Normalizes type availability across Android toolchains.
- **Risks:** Custom guard macro rewriting is fragile; type collisions possible if included with other platform headers.
- **Study notes:** `__CHECKER__` support indicates sparse/static-analysis friendliness.

### `sources/base-system/e2fsprogs/util/copy_sparse.c`
- **Purpose:** Linux-only sparse file copier using block map ioctls to skip holes.
- **Important symbols/config:** `FIBMAP`, `FIGETBSZ`, `full_read`, `copy_sparse_file`, `-v` option.
- **Dependencies:** Linux ioctls (`<linux/fd.h>`), root privileges (for `FIBMAP`), large-file APIs (`stat64`, `lseek64`).
- **Integration role:** Utility for efficient copying/preservation of sparse layout.
- **Risks:** Root requirement; legacy APIs; potential short-write/seek edge cases; non-Linux path is hard fail stub.
- **Study notes:** Also heuristically detects all-zero blocks when stdin path (`src == "-"`) is used.

### `sources/base-system/e2fsprogs/util/gen-android-files`
- **Purpose:** Regenerate Android-checked-in derived files and commit them.
- **Important symbols/config:** `ANDROID_GENERATED_FILES` list; `git describe` embedding; `.et`/`.ct` codegen; version/date normalization logic.
- **Dependencies:** `awk`, `sed`, `gcc`, shell tools, git state, source generator scripts in `lib/et`, `lib/ss`.
- **Integration role:** One-shot reproducible-ish Android sync script for generated sources/headers.
- **Risks:** Side-effectful (`git add`, `git mv`, `git commit`); depends on local git cleanliness and toolchain; writes `/tmp` script.
- **Study notes:** Rewrites header guards after copy to avoid identical-header debug noise in remote builds.

### `sources/base-system/e2fsprogs/util/gen-git-tarball`
- **Purpose:** Build a release tarball directly from a git commit.
- **Important symbols/config:** `commit` arg default `HEAD`; version extraction from `version.h`; `git archive --prefix`.
- **Dependencies:** git and gzip.
- **Integration role:** Lightweight release artifact generator independent of configure-generated scripts.
- **Risks:** Version string is parsed textually; assumes `version.h` layout stability.
- **Study notes:** Uses `gzip -9n` for deterministic header behavior.

### `sources/base-system/e2fsprogs/util/gen-sample-fs`
- **Purpose:** Create a synthetic ext4 image with ACL/xattr/inline-data/symlink edge cases.
- **Important symbols/config:** Fixed paths `MNT=/mnt`, `FS=/tmp/foo.img`; `mke2fs` options enabling `inline_data`.
- **Dependencies:** root mount privileges, `mke2fs`, `setfacl`, `attr`, `e2fsck`, perl.
- **Integration role:** Test fixture generator for filesystem feature behavior.
- **Risks:** Hardcoded mountpoint/image path; destructive if `/mnt` in use; assumes required tools/features present.
- **Study notes:** Includes long symlink targets and diverse metadata to stress parsers/checkers.

### `sources/base-system/e2fsprogs/util/gen-tarball.in`
- **Purpose:** Configured script to produce distribution tarballs (generic and Debian-style names).
- **Important symbols/config:** `@E2FSPROGS_PKGVER@`, `@E2FSPROGS_PKGREL@`, `SOURCE_DATE_EPOCH`, exclude-file assembly.
- **Dependencies:** `find`, `tar`, `gzip`, git (for timestamp fallback), `all.exclude`.
- **Integration role:** Main source-distribution packager with reproducibility flags (`--sort`, owner/group normalization, mtime pinning).
- **Risks:** Relies on GNU tar transform/sort options; exclusion coverage can drift.
- **Study notes:** Includes WIP/debian naming workaround related to `~` path issues in toolchain.

### `sources/base-system/e2fsprogs/util/get-ver`
- **Purpose:** Print one-line project version + last commit date.
- **Important symbols/config:** `git describe --dirty --match 'v*'`, `git log -1 --pretty=%cD`.
- **Dependencies:** git metadata presence.
- **Integration role:** Quick diagnostics/version stamping helper.
- **Risks:** Output format tightly coupled to git tag strategy.
- **Study notes:** Emits tab-separated `e2fsprogs <ver> (<date>)`.

### `sources/base-system/e2fsprogs/util/install-symlink.in`
- **Purpose:** Install symlink from source to destination, choosing relative vs absolute policy.
- **Important symbols/config:** Flags `--relative`, `--absolute`, `--debian`, `--symlinks=...`; `LN_S`, `RM`.
- **Dependencies:** generated `symlinks` helper executable for post-fixups, configured shell vars.
- **Integration role:** Packaging/install-time link creation with distro policy knobs.
- **Risks:** Path validation is strict absolute-only; behavior differs if `LN_S` is not literal `ln -s`.
- **Study notes:** Same-directory links are minimized to basename targets.

### `sources/base-system/e2fsprogs/util/libecho.c`
- **Purpose:** Windows/DOS helper to expand wildcard arguments and echo files, optionally prefixed.
- **Important symbols/config:** `_findfirst/_findnext`, `stricmp`, `-p` option.
- **Dependencies:** `<io.h>` and MS runtime APIs.
- **Integration role:** Legacy portability utility, likely for build scripts on DOS/Windows toolchains.
- **Risks:** Fixed 256-byte `filepath` buffer; in-place slash rewriting on input arg.
- **Study notes:** Emits original pattern when no match is found.

### `sources/base-system/e2fsprogs/util/mkutf8data.c`
- **Purpose:** Generate `utf8data.h`: compact trie tables for UTF-8 normalization (`nfkdi`, `nfkdicf`) used by e2fsprogs filename normalization logic.
- **Important symbols/config:**  
  - Input files: `DerivedAge`, `DerivedCombiningClass`, `DerivedCoreProperties`, `UnicodeData`, `CaseFolding`, `NormalizationCorrections`, `NormalizationTest`.  
  - Core structs: `unicode_data`, `tree`, `node`, `utf8cursor`.  
  - Pipeline: parse Unicode data -> build decompositions/corrections -> build/reduce/index/emit tries -> verify -> run normalization tests -> write header.
- **Dependencies:** Standard C libs + Unicode data files from UCD; internal algorithms for Hangul decomposition and CCC ordering.
- **Integration role:** Codegen tool run at build/update time; output consumed by UTF-8 normalization implementation (`nls_utf8-norm.c` include contract).
- **Risks:** Large, stateful single-file generator with manual memory management; many implicit invariants (offset sizes, CCC ordering, correction-age tree chaining); malformed input files can hard-fail.
- **Study notes:** Strong self-checking exists (`verify`, normalization test pass, assertions), and trie compression is multi-pass (`prune`, `mark_nodes`, `index_nodes`, `size_nodes` loop).

### `sources/base-system/e2fsprogs/util/subst.c`
- **Purpose:** Text substitution utility for `@VAR@` and `${VAR}` expansions from config mappings.
- **Important symbols/config:** substitution table (`subst_entry`), `parse_config_file`, `substitute_line`, `-f`, `-t`, `-v` options.
- **Dependencies:** Config mapping file format (like `subst.conf.in` output), POSIX file/time APIs (`utime/utimes/futimes` variants).
- **Integration role:** Build-time templating helper used in e2fsprogs script/header generation.
- **Risks:** Fixed line buffers (2048), silent skip on missing `${...}` entries, simple parser (whitespace/comment handling only).
- **Study notes:** Writes `.new`, compares old/new content, preserves atime/modtime behavior when unchanged and `-t` is requested.

### `sources/base-system/e2fsprogs/util/subst.conf.in`
- **Purpose:** Template mapping file defining substitution variables consumed by `subst`.
- **Important symbols/config:** tool vars (`AWK`, `SED`), version/date vars, install path vars, `$`-prefixed aliases for `${...}` substitution form.
- **Dependencies:** Autoconf substitution values.
- **Integration role:** Canonical key/value source for templating scripts/docs.
- **Risks:** Empty values (e.g., `JDEV`) intentionally meaningful; parser in `subst.c` has minimal syntax tolerance.
- **Study notes:** Includes doc feature toggles like `TDB_MAN_COMMENT`.

### `sources/base-system/e2fsprogs/util/symlinks.c`
- **Purpose:** Scan and optionally rewrite symlinks (absolute->relative, tidy/shorten paths, delete dangling links).
- **Important symbols/config:** flags `-c -d -o -r -s -t -v`; core funcs `tidy_path`, `shorten_path`, `fix_symlink`, `dirwalk`.
- **Dependencies:** POSIX filesystem APIs (`lstat`, `readlink`, `symlink`, `opendir`); Windows build path is stubbed unsupported.
- **Integration role:** Maintenance tool used directly and by `install-symlink` wrapper for post-processing links.
- **Risks:** In-place path surgery with fixed buffers (`PATH_MAX`), behavior-sensitive to complex path shapes and cross-filesystem checks.
- **Study notes:** `-t` enables dry-run; default `single_fs=1` suppresses cross-filesystem rewrites unless `-o` is given.

