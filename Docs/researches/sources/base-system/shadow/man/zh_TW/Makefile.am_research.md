# Research: sources/base-system/shadow/man/zh_TW/Makefile.am

Source group: `group-004510-60ae0adda280`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/zh_TW/Makefile.am`

**Purpose**
Defines Automake install/distribution rules for Traditional Chinese (`zh_TW`) man pages in the `shadow` source tree, with a note that content is Big5-encoded.

**Important symbols/configuration**
- `mandir = @mandir@/zh_TW`
  - Overrides install destination for this subdir to a locale-specific manpath under the configured `@mandir@`.
- `man_MANS = ...`
  - Declares the man pages to install (sections 1, 5, 8) for user/group/account commands and `passwd(5)`.
- `EXTRA_DIST = $(man_MANS)`
  - Ensures these files are included in release tarballs even if not built/generated.

**Dependencies**
- GNU Autotools/Automake conventions (`Makefile.am`, `man_MANS`, `EXTRA_DIST`, `@...@` substitution).
- Presence of listed files under `man1/`, `man5/`, `man8/`.
- Build/install flow that processes locale man subdirectories.

**Integration role**
- Acts as locale packaging glue for `shadow` documentation.
- Connects translated man sources to both `make install` and `make dist` pipelines.
- Keeps `zh_TW` docs aligned with core command set (`useradd`, `usermod`, `groupadd`, etc.).

**Risks**
- Encoding mismatch risk (Big5 note vs toolchain/editor/default UTF-8 assumptions) can cause garbled output.
- Missing or renamed man files will break distribution/install targets.
- Translation drift: localized man pages may lag behind upstream English man content.
- Locale path assumptions (`.../zh_TW`) may differ across distro man-db/localization expectations.

**Study notes**
- Cross-check parent `man/Makefile.am` to confirm how this locale subdir is included.
- Verify whether build/install scripts preserve Big5 bytes unchanged.
- Compare listed pages with other locale directories to spot omissions/inconsistencies.
- Confirm if downstream packaging converts/re-encodes man pages or leaves Big5 intact.

