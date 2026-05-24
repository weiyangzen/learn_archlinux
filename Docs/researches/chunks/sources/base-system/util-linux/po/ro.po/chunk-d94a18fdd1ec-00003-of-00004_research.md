## CHUNK Notes — `sources/base-system/util-linux/po/ro.po` (chunk `d94a18fdd1ec-00003-of-00004`)

### Purpose
This chunk is a Romanian gettext catalog segment for `util-linux` `sys-utils` tools. It localizes CLI help, diagnostics, and status output for many commands (`blkzone`, `chcpu`, `chmem`, `dmesg`, `eject`, `fallocate`, `flock`, `fstrim`, `hwclock`, `ipc*`, `lscpu`, `lsipc`, `lsmem`, `lsns`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, etc.).

### Important Symbols / Structures
- `msgid` / `msgstr`: source English string and Romanian translation.
- `#:` source references (e.g., `sys-utils/dmesg.c:321`) map strings to code locations.
- Flags:
  - `#, c-format` indicates strict printf-format compatibility is required.
  - `msgid_plural` + indexed `msgstr[n]` handle plural forms.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
- Large amount of option/help text means this file directly affects CLI UX and script-facing output.

### Dependencies
- GNU gettext/libintl tooling (`xgettext`, `msgfmt`) and locale runtime.
- Tight dependency on util-linux source strings and format placeholders.
- Any upstream wording/option changes in C sources require PO sync.

### Integration Role
This PO chunk is an i18n interface layer between util-linux internals and Romanian-speaking users. It is used at runtime when locale is Romanian, covering both human help (`--help`) and operational errors/warnings.

### Risks / Quality Findings
- Placeholder/format drift risk is high due to many `%...` tokens.
- Concrete issues visible in this chunk:
  - `sys-utils/umount.c:107` has empty `msgstr` for `-g, --graceful...` (missing translation).
  - `sys-utils/blkzone.c:306` translation appears malformed (missing closing `]` in format text).
  - `sys-utils/prlimit.c:172` is marked `fuzzy`.
  - Some semantic drift/typos (e.g., `Sstabilește` in `chmem`; `irqtop --cpu-stat` translation changes `never|always` wording).
- Translator notes also indicate non-translatable tokens (`on|off`, command names), so accidental translation of literals can break argument parsing expectations.

### Study Notes
Focus review on:
1. `c-format` placeholder parity and ordering.
2. Empty/fuzzy entries.
3. Option literals and enum-like values that must remain exact.
4. Script-sensitive outputs (`ipcs`, `swapon`, `mount`, etc.) where wording stability matters.
