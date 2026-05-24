# Research: sources/base-system/libarchive/build/bump-version.sh

Source group: `group-003596-5ac269148085`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/build/README.txt`
**Purpose**
- Release-process checklist for libarchive maintainers.

**Important symbols/configuration**
- `build/version` is the source-of-truth version input.
- ABI changes require soname major bump in both `configure.ac` (`ARCHIVE_INTERFACE`) and `CMakeLists.txt` (`INTERFACE_VERSION`).
- Release tag format: `v<version>` with message `Libarchive <version>`.

**Dependencies**
- `build/makerelease.sh` orchestrates most build/test/package steps.
- `NEWS`, wiki repo (`libarchive.wiki`), website, mailing list flow are part of release completion.

**Integration role**
- Human-facing control document tying together versioning, build-system regeneration, package creation, docs/wiki/site updates, and announcement.

**Risks**
- Missing ABI metadata updates can cause soname/runtime compatibility issues.
- Checklist is procedural; skipping manual items (wiki/site/announce) can leave release incomplete.

**Study notes**
- Treat this as policy; scripts automate mechanics but not all publication steps.

---

## `sources/base-system/libarchive/build/autogen.sh`
**Purpose**
- Regenerates autotools build artifacts and synchronizes version metadata into headers and `configure.ac`.

**Important symbols/configuration**
- Reads `build/version`, derives:
- `VN`: numeric packed version.
- `VS`: dotted string via `major = VN/1000000`, `minor = (VN/1000)%1000`, `patch = VN%1000`, plus marker suffix.
- Updates:
- `libarchive/archive.h` and `libarchive/archive_entry.h` (`ARCHIVE_VERSION_NUMBER`, `ARCHIVE_VERSION_ONLY_STRING`).
- `configure.ac` macros `LIBARCHIVE_VERSION_S` and `LIBARCHIVE_VERSION_N`.
- `MAKE_LIBARCHIVE_RELEASE` toggles release behavior:
- comments `DEV_CFLAGS` in `Makefile.am`.
- forces `CMAKE_BUILD_TYPE "Release"` in `CMakeLists.txt`.

**Dependencies**
- Shell tools: `sed`, `perl`, `uname`.
- Autotools chain: `aclocal`, `libtoolize`/`glibtoolize`, `autoconf`, `autoheader`, `automake`.
- Calls `build/clean.sh` first.

**Integration role**
- Bridge between version file and generated build system for release/dev workflows.

**Risks**
- In-place regex edits are brittle if file formatting changes.
- PATH prepends `/usr/local/gnu-autotools/bin`, which may vary by environment.
- Hardcoded `MAKEOBJDIRPREFIX=/junk` is environment-specific workaround.

**Study notes**
- This script is the key version-propagation point before `configure`/dist builds.

---

## `sources/base-system/libarchive/build/bump-version.sh`
**Purpose**
- Increments packed version and prepends a dated release line to `NEWS`.

**Important symbols/configuration**
- Reads `build/version`; extracts marker suffix and numeric part.
- Increments `VN` by 1, writes back `version`, keeps backup `version.old`.
- Builds `VS` using same packed→dotted conversion as `autogen.sh`.
- Announcement format: `"<Mon DD, YYYY>: libarchive <VS> released"`.

**Dependencies**
- `sed`, `date`, standard file ops (`mv`, `chmod`, `cat`, `echo`).

**Integration role**
- Lightweight pre-release helper to bump version state and seed changelog header.

**Risks**
- Always increments by one packed unit; assumes current packed format discipline.
- Rewrites `NEWS` wholesale; concurrent edits could be clobbered if unmanaged.

**Study notes**
- Good indicator that versioning scheme is numeric-packed with optional alpha/beta marker suffix.

---

## `sources/base-system/libarchive/build/clean.sh`
**Purpose**
- Aggressively removes generated/build artifacts to approximate a pristine tree.

**Important symbols/configuration**
- Guard requires running from repo root (`build/version` must exist).
- Deletes BSD object dir path `/usr/obj$(pwd)`.
- Extensive `find ... | xargs rm` for object/libs/temp files and explicit `rm -f/-rf` list for autotools/cmake outputs, binaries, docs, tests, caches.

**Dependencies**
- `find`, `xargs`, `rm`, POSIX shell.
- Implicitly depends on path conventions of libarchive tree.

**Integration role**
- Baseline cleanup step used by `autogen.sh` and `makerelease.sh` to reduce build contamination.

**Risks**
- Very destructive by design; can remove broad artifacts beyond one build flavor.
- `find ... | xargs` without null delimiters can mis-handle unusual filenames.
- Hardcoded paths may age as tree layout evolves.

**Study notes**
- Central hygiene script; release reproducibility assumes this runs cleanly.

---

## `sources/base-system/libarchive/build/makerelease.sh`
**Purpose**
- End-to-end scripted release build verification and distribution package generation.

**Important symbols/configuration**
- Sets `MAKEOBJDIRPREFIX=/junk` (BSD make workaround).
- Pipeline:
- `build/clean.sh`.
- CMake validation in `_cmtest`: `cmake ..`, `make`, `make test`.
- Autotools release mode via `MAKE_LIBARCHIVE_RELEASE=1` and `build/autogen.sh`.
- Refreshes `build/autoconf/config.guess` and `config.sub` via `curl` from Savannah.
- Runs `./configure`, `make distcheck`, `make dist-zip`.

**Dependencies**
- Build tools: `cmake`, `make`, autotools stack.
- Network access for `curl` downloads of config scripts.

**Integration role**
- Main scripted executor referenced by README release process; validates both build systems and creates release archives.

**Risks**
- Uses `http://` URLs for `curl` fetches (integrity/security risk).
- Assumes network/toolchain availability and compatible local environment.
- CMake distribution build marked TODO; packaging completeness leans on autotools path.

**Study notes**
- This is the operational core of release automation; cross-check failures here first.

---

## `sources/base-system/libarchive/build/version`
**Purpose**
- Single-file canonical packed version value for build/release scripts.

**Important symbols/configuration**
- Current value: `3009000`.
- Script logic implies dotted interpretation `3.9.0` (derived from million/thousand decomposition).

**Dependencies**
- Consumed by `autogen.sh`, `bump-version.sh`, and release workflow docs/scripts.

**Integration role**
- Drives header macros, `configure.ac` version macros, and announcement/version strings.

**Risks**
- Manual edit errors propagate into generated headers/configure metadata and release artifacts.

**Study notes**
- Keep format consistent with parser assumptions: numeric core plus optional non-numeric marker suffix.

