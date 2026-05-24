## `sources/base-system/util-linux/po-man/cs.po` (chunk `c0685d2b55f3-00003-of-00006`)

- **Purpose:** Czech gettext catalog for util-linux manpages. This chunk is mostly `msgid` manpage text with many empty `msgstr`, so it acts as translation work-in-progress for documentation, not executable logic.
- **Scope in this chunk:** Entries for many manuals/options, including `getopt`, `hardlink`, `kill`, `lastlog2`, `logger`, `look`, `lsblk`, `lsclocks`, `lslocks`, `mcookie`, `namei`, `pipesz`, `rename`, `uuidd/uuidgen/uuidparse`, `waitpid`, `whereis`, `wipefs`, `chrt`, `coresched`, `ionice`, `taskset`, `uclampset`, `adjtime_config`, `blkdiscard`, `blkzone`, `blkpr`, `chcpu`, `chmem`, `choom`, `ctrlaltdel`, `dmesg`, `eject`, `fallocate`.
- **Important symbols/configuration:**  
  - PO control markers: `#, fuzzy`, `#, no-wrap`, source refs (`#:`), translator notes (`TRANSLATORS: Keep {plus}/{colon} untranslated`).  
  - Placeholder-like tokens must be preserved literally: `{plus}`, `{colon}`, `{command}`, `_path_`, `*bold*`, etc.  
  - Many env vars and config keys appear in text and must stay exact (e.g., `POSIXLY_CORRECT`, `GETOPT_COMPATIBLE`, `LSBLK_DEBUG`, `LSLOCKS_COLUMNS`, `ULFILEEQ_DEBUG`, `WHEREIS_DEBUG`).
- **Dependencies:** gettext/po tooling; upstream AsciiDoc man sources referenced by `#:` paths (e.g., `../misc-utils/*.adoc`, `../schedutils/*.adoc`, `../sys-utils/*.adoc`); manpage rendering pipeline consuming translated strings.
- **Integration role:** Localization layer for packaged docs. Accurate translations here directly affect CLI help/man usability in Czech and must track upstream option semantics and kernel-version notes.
- **Risks:**  
  - High untranslated volume (`msgstr ""`) means partial Czech coverage.  
  - `fuzzy` entries may carry stale or wrong translations after upstream changes.  
  - Breaking markup/placeholders can corrupt rendered manpages.  
  - Fast-evolving options (e.g., scheduler policies, pidfd/time-v7 features) risk semantic drift if not revalidated.
- **Study notes:**  
  - Treat this file as documentation localization, not behavior spec.  
  - Prioritize reviewing `fuzzy` entries and placeholders first.  
  - Validate option names, exit codes, kernel/version constraints verbatim against `msgid` before translating.  
  - Chunk ends mid-entry (`fallocate` section), so completeness checks must be done across neighboring chunks.
