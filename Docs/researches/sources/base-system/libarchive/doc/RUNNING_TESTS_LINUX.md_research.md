# Research: sources/base-system/libarchive/doc/RUNNING_TESTS_LINUX.md

Source group: `group-003616-e86e537070ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/doc/RUNNING_TESTS_LINUX.md`

- **Purpose:** Quick-start instructions for building and running libarchive test executables on Linux, with CMake/Ninja as preferred path.
- **Important symbols/configuration:**
  - Build config: `cmake -G Ninja -B _build -S .`
  - Build step: `cmake --build _build`
  - Component test binaries: `libarchive_test`, `bsdcat_test`, `bsdcpio_test`, `bsdtar_test`, `bsdunzip_test`
  - Single-test selection by name or numeric IDs/ranges.
  - `-r` option for reference-file root when not run from source root.
- **Dependencies:** Assumes CMake (and optionally Ninja), plus built test binaries and reference files in expected layout.
- **Integration role:** Companion to `BUILDING_LINUX.md`; serves contributor workflow for validating component-level behavior and regressions.
- **Risks/gaps:**
  - Explicitly marked WIP; likely incomplete and potentially stale.
  - Mentions hardcoded reference path behavior that can cause false failures if launched from wrong cwd.
- **Study notes:** Useful operational doc for day-to-day test execution, but should be cross-checked with build docs and test harness help output (`-h`, `-v`) for edge flags.

## `sources/base-system/libarchive/doc/WRITING_TESTS.md`

- **Purpose:** Contributor guide for authoring/maintaining libarchive unit tests and integrating them into both build systems.
- **Important symbols/configuration:**
  - Core test declaration: `DEFINE_TEST(test_name)`.
  - Typical API flow: `archive_read_new` → support setup → open/read loop → close/free.
  - Reference-archive handling via `extract_reference_file(...)` and `.uu` samples.
  - Registration points: root `Makefile.am` and per-component `CMakeLists.txt`.
  - Assertion families from `test_utils/test_common.h` (`assertEqualIntA`, `failure(...)`, file helpers, capability checks like `canSymlink()`).
- **Dependencies:** Tied to libarchive test harness macros/utilities and repository conventions (naming, formatting, uuencoded fixtures).
- **Integration role:** Defines testing contract for incoming patches; links coding changes to regression coverage and cross-platform behavior.
- **Risks/gaps:**
  - Minor doc quality issues (e.g., “searches uses of `DEFINE_TEST`”, typo “asertions”) may confuse newcomers.
  - Some examples are simplified and may hide nuanced error-path cleanup needs.
- **Study notes:** High-value doc for understanding project expectations; especially important for patch acceptance and avoiding portability regressions.

## `sources/base-system/libarchive/doc/mdoc2man.awk`

- **Purpose:** AWK translator from mdoc macros to man-style roff-ish output, used to regenerate docs from source manpages.
- **Important symbols/configuration:**
  - Formatting state vars: `out`, `sep`, `nextsep`, `trailer`, `displaylines`.
  - Core emit helpers: `add`, `addopen`, `addclose`, `addpunct`, `endline`.
  - Parsing helpers: `splitwords`, `wtail`.
  - Macro handlers for sections/options/lists/functions (`Sh`, `Nm`, `Fn`, `Bl`/`It`/`El`, etc.).
- **Dependencies:** Requires awk runtime; depends on mdoc macro patterns in upstream manpage sources.
- **Integration role:** One stage in `doc/update.sh` pipeline to produce `doc/man/*` outputs from `libarchive/`, `tar/`, `cpio/` manpage files.
- **Risks/gaps:**
  - Comment states known incompleteness (“Still a lot of problems…”).
  - Large chain of pattern matches is fragile; unknown macros silently degrade output quality.
  - `splitwords` quote handling is basic and acknowledged by TODO.
- **Study notes:** Legacy conversion logic with stateful text assembly; valuable to map unsupported macros before modifying manpage authoring style.

## `sources/base-system/libarchive/doc/mdoc2wiki.awk`

- **Purpose:** AWK translator from mdoc macros to wiki-oriented markup (with MediaWiki-like constructs and fenced code blocks).
- **Important symbols/configuration:**
  - State machine: `NORMAL_STATE`, `PRETAG_STATE`, `STATE`.
  - List stack management: `listdepth`, `optlist[]`, `listnext[]`, `listclose[]`.
  - Cross-reference resolver: `crossref(name, sect, other)` special-cases archive/tar/cpio pages.
  - Similar token/emit helpers as `mdoc2man.awk`.
- **Dependencies:** awk runtime plus expected mdoc macro inputs; wiki naming conventions embedded in `crossref`.
- **Integration role:** Feeds `doc/wiki/*.wiki` generation in `update.sh`, enabling documentation publication outside roff/man toolchains.
- **Risks/gaps:**
  - Also marked “still a lot of problems”; partial macro support and TODOs (`Xo`/`Xc`) can misrender complex docs.
  - Hardcoded crossref mapping may drift as page naming or hosting conventions change.
  - Mixed HTML/nowiki/wiki syntax increases maintenance complexity.
- **Study notes:** Structurally similar to `mdoc2man.awk` but with additional list/state complexity; good candidate for shared parser refactor if modernization is planned.

## `sources/base-system/libarchive/doc/update.sh`

- **Purpose:** Regenerates documentation artifacts (`man`, `text`, `pdf`, `html`, `wiki`) from project manpage sources.
- **Important symbols/configuration:**
  - Shell safety flags: `set -eu`.
  - Manpage discovery: `for d in libarchive tar cpio; do ls ../../$d/*.[135]; done | grep -v '\.so\.'`
  - Per-format Makefile synthesis and batch `make` execution.
  - Uses `mdoc2man.awk` and `mdoc2wiki.awk` for transformed outputs.
- **Dependencies:**
  - Toolchain: `awk`, `make`, `nroff`, `col`, `groff`, `ps2pdf`, `chmod`, `rm`, `ls`, `grep`.
  - Source layout assumptions for `libarchive`, `tar`, `cpio` directories and section suffixes `[135]`.
- **Integration role:** Central doc build orchestrator for maintainers; turns source manpages into distributable/readable formats.
- **Risks/gaps:**
  - Uses `ls` in command substitution; brittle with unusual filenames/spaces.
  - Unconditional deletion (`rm -f`) and write-permission changes are coarse-grained.
  - No dependency checks for external formatters; failures surface late during `make`.
- **Study notes:** Practical legacy build script; stable for conventional trees, but modernization could replace generated Makefiles with direct looped commands and stronger file-safe iteration.

