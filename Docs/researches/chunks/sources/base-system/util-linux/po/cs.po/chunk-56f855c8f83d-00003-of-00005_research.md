### `sources/base-system/util-linux/po/cs.po` (chunk 3/5)

- **Purpose**
  - Czech gettext catalog entries (`msgid` → `msgstr`) for many `util-linux` tools, mainly `sys-utils/*` and some `term-utils/*`, covering help text, diagnostics, option descriptions, and runtime status lines.

- **Important symbols / configuration patterns**
  - PO metadata patterns visible: `#, c-format`, `#, fuzzy`, `msgid_plural`/`msgstr[0..2]`.
  - High-volume command coverage in this chunk: `dmesg`, `eject`, `fallocate`, `flock`, `fstrim`, `hwclock` (+ `hwclock-rtc/cmos`), `ipc*` family (`ipcmk/ipcrm/ipcs/lsipc/ipcutils`), `irqtop/lsirq`, `lscpu/lsmem/lsns`, `mount/umount/mountpoint`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `zramctl`, `rtcwake`, `wdctl`, etc.
  - Format placeholders are critical (`%s`, `%d`, `%ju`, `%<PRId64>`, etc.) and must remain semantically aligned with source strings.

- **Dependencies**
  - Depends on gettext/libintl workflow for extraction/merge/compile (`.po` → `.mo`) and runtime locale selection.
  - String references tie directly to source files under `sys-utils/` and `term-utils/`; translation correctness depends on upstream CLI/help behavior.

- **Integration role**
  - Central localization surface for Czech CLI UX across core admin tools.
  - Affects user comprehension of dangerous operations (mount/unmount, namespace operations, privilege changes, swap, RTC/time tools) and parsing of error states during troubleshooting.

- **Risks observed in this chunk**
  - Several `fuzzy` entries and some empty `msgstr` indicate incomplete/outdated translations.
  - Potential formatting-risk areas: `c-format` strings with complex specifiers and plural forms.
  - Option/help drift risk: new options appear (e.g., newer flags in `mount`, `nsenter`, `irqtop`, `lscpu`, `zramctl`) and may be partially translated or inconsistent.
  - Minor wording/typo inconsistencies are present; these can mislead users on operational semantics.
  - Chunk ends mid-entry (`agetty`), so this is an incomplete view.

- **Study notes**
  - Useful map of util-linux feature surface by reading only localization references.
  - Good targets for QA: all `#, fuzzy` entries, blank `msgstr`, and `c-format` lines in high-impact commands (`mount`, `umount`, `setpriv`, `nsenter`, `hwclock`, `swapon`).
