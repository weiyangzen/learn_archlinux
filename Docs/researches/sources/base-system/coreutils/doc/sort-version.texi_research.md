# Research: sources/base-system/coreutils/doc/sort-version.texi

Source group: `group-001143-d011970117bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/doc/.gitignore`
- **Purpose:** Keeps generated Texinfo/doc build artifacts out of version control in `doc/`.
- **Important symbols/config:** Ignore list covers generated outputs (`coreutils.info`, `.html`, `.pdf`, `.ps`, `.dvi`, aux/index files), generated includes (`constants.texi`, `parse-datetime.texi`, `version.texi`), and stamp/helper outputs (`.dirstamp`, `stamp-vti`, `gendocs_template*`).
- **Dependencies:** Mirrors outputs produced by `makeinfo`, TeX/Texinfo toolchain, and doc-generation helpers in the build system.
- **Integration role:** Supports clean source tree hygiene for documentation builds and maintainer workflows.
- **Risks:** If build outputs change names and `.gitignore` is not updated, noise/untracked files appear; if over-broad, could hide unintentionally created source files.
- **Study notes:** Cross-check with `doc/local.mk` generated targets (`constants.texi`) and top-level doc build rules.

### `sources/base-system/coreutils/doc/fdl.texi`
- **Purpose:** Canonical GNU Free Documentation License v1.3 text included into manuals.
- **Important symbols/config:** Texinfo content block defining legal terms (Invariant Sections, Cover Texts, Transparent/Opaque copy, modification/combine/translation/relicensing clauses) plus addendum template for applying the license.
- **Dependencies:** Consumed as an included `.texi` component by the main manual build (`coreutils.texi` via `doc_coreutils_TEXINFOS`).
- **Integration role:** Provides legal licensing section required for distributing and modifying GNU documentation.
- **Risks:** Any local edits can create legal inconsistency with FSF standard wording; translation/adaptation mistakes can affect license clarity.
- **Study notes:** Treat as normative legal text; changes should be rare and coordinated with upstream licensing policy.

### `sources/base-system/coreutils/doc/local.mk`
- **Purpose:** Documentation-focused Automake fragment for building and validating Coreutils Texinfo docs.
- **Important symbols/config:** `info_TEXINFOS`, `doc_coreutils_TEXINFOS`, `MAKEINFO` wrapper, `AM_MAKEINFOFLAGS` (`CHECK_NORMAL_MENU_STRUCTURE=1`, `--no-split`), `MAINTAINERCLEANFILES`, `check-texinfo` and `sc-*` style/lint targets.
- **Dependencies:** Uses shell tools (`sed`, `cmp`, `grep`, `egrep`), Perl for `@var{}` case lint, source files `src/tail.c` and `src/shred.c` to generate `doc/constants.texi`.
- **Integration role:** Bridges code and docs by extracting constants into documentation and enforcing doc style/consistency in `check-local`.
- **Risks:** Regex-based extraction from C files is brittle to source formatting/name changes; lint rules can create false positives/maintenance friction; wrapper/tool version behavior (e.g., makeinfo >= 6.8) is explicitly managed.
- **Study notes:** Key coupling point is generated `doc/constants.texi`; verify when changing constants or refactoring `tail.c`/`shred.c`.

### `sources/base-system/coreutils/doc/perm.texi`
- **Purpose:** Reference chapter explaining Unix file mode bits and permission notation used by commands like `chmod`, `mkdir`, `chown`, `chgrp`.
- **Important symbols/config:** Defines symbolic mode grammar (`[ugoa]*[-+=][perms]*`), numeric/octal mode mapping, operator numeric modes (`+/-/=`), special bits (`setuid`, `setgid`, sticky), and GNU-specific directory-bit behavior.
- **Dependencies:** Conceptually tied to Coreutils command semantics; included into main Texinfo manual (`doc_coreutils_TEXINFOS`).
- **Integration role:** User-facing semantics documentation that must track actual behavior of permission-manipulating utilities.
- **Risks:** Behavioral drift risk if command implementations change but documentation examples/rules are not updated; portability caveats (GNU extensions vs POSIX) are critical and easy to misread.
- **Study notes:** Pay attention to distinctions between plain numeric vs operator numeric modes on directories and the five-digit clearing behavior.

### `sources/base-system/coreutils/doc/sort-version.texi`
- **Purpose:** Detailed spec-and-tutorial chapter for GNU Coreutils version sort behavior (`ls -v`, `sort -V`).
- **Important symbols/config:** Formal rule sequence (non-digit chunks, digit chunks, letter/tilde precedence), differences from Debian algorithm, special priorities (`""`, `.`, `..`, dotfiles), and file-extension suffix handling regex-like rule.
- **Dependencies:** Documents behavior implemented in shared comparison code (notably gnulib `filevercmp`), and references Debian `dpkg` comparison for contrast.
- **Integration role:** Acts as authoritative user/developer explanation for version-sort outputs across `ls` and `sort`.
- **Risks:** Complexity can cause mismatch between docs and implementation; shared sorter behavior may look surprising in `sort -V` because it inherits `ls`-oriented priorities.
- **Study notes:** For debugging/report triage, follow chapter flow: core rules first, then Debian deltas, then edge cases (punctuation, tilde, locale/UTF-8 bytewise comparison, suffix removal).

