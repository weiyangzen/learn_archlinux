## CHUNK Research Notes: `sources/base-system/util-linux/po-man/ar.po` (bytes 524288–786432)

- **Purpose**
  - This chunk is Arabic gettext content (`msgid`/`msgstr`) for util-linux manpages (localized docs, not executable code).
  - It translates user/admin documentation for many tools in one stream: `su`, `sulogin`, `utmpdump`, `vipw`, `lsfd`, `blkid`, `cal`, `copyfilerange`, `enosys`, `exch`, `fadvise`, `fincore`, `findfs`, `findmnt`, `getino`, `getopt`, and `hardlink` (chunk ends mid-entry).

- **Important symbols/config**
  - Preserved placeholders and tokens are critical: `{asterisk}`, `{colon}`, `{plus}`, `{underscore}`, `_NAME_`, option spellings like `--summary`, `-Q`, `--probe`, etc.
  - Contains many env/config references that must stay exact: `EDITOR`, `BLKID_CONF`, `BLKID_FILE`, `LIBBLKID_DEBUG`, `LIBMOUNT_FSTAB`, `LIBMOUNT_MTAB`, `LIBMOUNT_DEBUG`, `POSIXLY_CORRECT`, `GETOPT_COMPATIBLE`.
  - Includes security-sensitive behavioral text (e.g., `su` TIOCSTI/TIOCLINUX notes, `sulogin --force`, blkid ambiguity handling).

- **Dependencies**
  - Upstream source linkage is explicit via comments like `../lsfd-cmd/lsfd.1.adoc`, `../misc-utils/blkid.8.adoc`, etc.; this PO content depends on those English AsciiDoc man sources.
  - Functional dependencies are documentary references to kernel syscalls/interfaces (`copy_file_range(2)`, `cachestat(2)`, `mincore(2)`, `renameat2(2)`, `posix_fadvise(2)`, `listmount(2)`, `/proc/*`).

- **Integration role**
  - Serves localization for `po-man` pipeline: translated manpages for Arabic output.
  - High-volume option/column catalogs here (notably `lsfd`) are key for users scripting around command output and filters.

- **Risks**
  - **Placeholder breakage risk:** any mistranslation of symbolic placeholders or option literals can break rendered docs or mislead users.
  - **Semantic drift risk:** security/exit-status wording must match upstream exactly; wrong wording can cause unsafe admin actions.
  - **Stability warnings are easy to lose:** docs repeatedly note unstable default output (`lsfd`, `findmnt`); mistranslation could cause scripting regressions.
  - Chunk is **partial** (starts/ends mid-text), so full section integrity cannot be validated from this slice alone.

- **Study notes**
  - Prioritize QA on:
    - Placeholder preservation and punctuation around format tokens.
    - CLI options and environment variable names copied exactly.
    - Warning/caution blocks and exit-code sections.
  - For future edits, prefer changing canonical `.adoc` source first, then refresh/update PO translations to avoid divergence.
