## CHUNK Notes: `sources/base-system/util-linux/po/hu.po` (bytes 786432–935947)

### Purpose
This chunk is a Hungarian gettext catalog segment for `util-linux` user-facing strings (errors, usage, warnings, prompts).  
It is heavily dominated by **obsolete entries** (`#~`) and many **fuzzy** markers, indicating legacy or not-fully-reviewed translations.

### Important symbols / configuration
- `msgid` / `msgstr`: source English string and Hungarian translation.
- `#~`: obsolete/deactivated translation entries kept for history.
- `#, fuzzy`: translation needs review; may be inaccurate/outdated.
- C format tokens are frequent and critical: `%s`, `%d`, `%ld`, `%llu`, `%zu`, `%m`, positional `%1$s`.
- Contains many CLI usage/help blocks and operational warnings for tools like `mount`, `umount`, `fdisk`, `sfdisk`, `cfdisk`, `hwclock`, `login`, `shutdown`, `losetup`, etc.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale loading.
- Upstream util-linux binaries that emit these `msgid`s.
- Shell/OS command vocabulary embedded in messages (`partprobe`, `kpartx`, `dmesg`, `/etc/fstab`, `/dev/*`).

### Integration role
- Provides localized UX for Hungarian users across many util-linux utilities.
- This specific chunk appears to be mostly archival compatibility/history content due to many obsolete entries, rather than clearly active catalog surface.

### Risks
- **Placeholder mismatch risk** (format specifiers/ordering) can cause runtime formatting issues.
- **Fuzzy + obsolete density** suggests stale terminology and inconsistent quality.
- High-impact domains (partitioning/mount/login/shutdown) mean mistranslation can mislead operational decisions.
- Multi-line help text and command examples are fragile; accidental edits can break readability or correctness.

### Study notes
- Prioritize audit of non-obsolete, non-fuzzy entries first (outside/adjacent chunks if needed).
- Validate formatter safety (`msgfmt --check-format`) and placeholder parity.
- Review terminology consistency for storage/admin terms (partition, mount, bootable, geometry, sector/cylinder).
- Treat command names/paths/options as immutable tokens during translation review.
