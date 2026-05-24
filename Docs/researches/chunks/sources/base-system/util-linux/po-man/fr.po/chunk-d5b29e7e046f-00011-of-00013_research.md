## `sources/base-system/util-linux/po-man/fr.po` (chunk `00011/00013`)

### Purpose
This chunk is a French localization catalog for util-linux manpages, mostly covering command documentation text (not executable code).  
In this slice, content is heavily focused on `hwclock` and then many other tools (`ionice`, `ipcrm/ipcs`, `isosize`, `kill`, `ldattach`, `libblkid`, `logger`, `losetup`, `lsblk`, `lscpu`, `lslocks`, `mcookie`, `mesg`, `mkfs*`, `mkswap`, `more`, `mount`).

### Important symbols / configuration patterns
- `msgid` / `msgstr`: source string and French translation.
- `#~`: obsolete entries (kept for history; no longer active in current catalog state).
- `#, fuzzy`: translation needs review (likely partially outdated after upstream string change).
- Formatting-heavy manpage tokens are preserved in strings:
  - roff markup like `B<...>`, `I<...>`
  - escaped quoting changes such as `\(aq`, `\(cq`
  - literal paths and env vars (`/etc/adjtime`, `/usr/share/zoneinfo`, `BLKID_CONF`, etc.).

### Dependencies
- Depends on gettext/PO-style localization workflow and manpage generation tooling conventions (roff markup embedded in translatable strings).
- Semantically depends on upstream util-linux/procps manpage source text stability; many fuzzy/obsolete entries indicate upstream wording or escaping changes.

### Integration role
- Acts as translation data for French manpage output in the util-linux docs pipeline.
- This chunk looks like maintenance churn from upstream doc edits (quote escaping, wording normalization), with old translations retained as obsolete references for translators.

### Risks
- High documentation drift risk: many `fuzzy` and obsolete segments can leave translated manpages inconsistent with current English semantics.
- Technical accuracy risk for sensitive operational topics (`hwclock`, `mount`, `mkswap`, `losetup`) if outdated translations are re-used without review.
- Noise/bloat risk: large volumes of obsolete entries make review harder and can hide genuinely missing translation updates.

### Study notes
- Prioritize review of active (non-`#~`) entries adjacent to these obsolete/fuzzy blocks.
- Pay special attention to punctuation/escaping migrations (`'` vs `\(aq`) because they often trigger fuzzy states without real semantic changes.
- For research continuity, map this chunk by command family:
  1. timekeeping (`hwclock`)
  2. scheduling/IPC (`ionice`, `ipcrm`, `ipcs`)
  3. storage/filesystems (`losetup`, `lsblk`, `mkfs*`, `mkswap`, `mount`)
  4. process/logging (`kill`, `logger`, `mesg`, `more`)
  5. system info/libs (`lscpu`, `lslocks`, `libblkid`).
