## `sources/base-system/util-linux/po-man/ar.po` (chunk `00006/00010`)

**Purpose**
- GNU gettext PO catalog segment for Arabic man-page translations in util-linux.
- Maps English `msgid` strings from AsciiDoc man sources to Arabic `msgstr` for runtime/install-time localized docs.

**Important symbols / configuration surfaced in this chunk**
- Translation placeholders and tokens that must remain semantically aligned: `{ADJTIME_PATH}`, `{plus}`, `{asterisk}`.
- Environment/config paths heavily referenced in docs: `TZ`, `TZDIR`, `/etc/localtime`, `/usr/share/zoneinfo`, `/proc`, `/sys`, `/etc/fstab`, `/etc/mtab`.
- Device/interface paths and kernel interfaces: `/dev/rtc*`, `/dev/loop*`, `/dev/loop-control`, `ioctl` names (`LOOP_CTL_ADD`, `LOOP_CLR_FD`, `LOOP_CTL_REMOVE`, `LOOP_CONFIGURE`), mount namespace references.

**Dependencies**
- Upstream AsciiDoc man sources under `../sys-utils/*.adoc` (via `#:` references).
- gettext toolchain behavior (`msgid`/`msgstr`, no-wrap blocks, placeholders).
- util-linux manpage generation/localization pipeline (po4a/gettext-style extraction + install of localized man pages).

**Integration role**
- This chunk localizes major sys-utils manuals, including: `hwclock`, `ipcmk`, `ipcrm`, `ipcs`, `irqtop`, `ldattach`, `losetup`, `lscpu`, `lsipc`, `lsirq`, `lsmem`, `lsns`, and start of `mount`.
- Provides end-user Arabic documentation for operational flags, defaults, compatibility notes, and kernel-behavior caveats.

**Risks / quality concerns in this partial**
- Placeholder integrity is critical; any accidental translation/mutation of tokens (e.g., `{ADJTIME_PATH}`) breaks rendered docs.
- Option-heavy sections are error-prone: mistranslating negations/defaults (`--nooverlap`, `--onlyonce`, `--exclusive`, `--options-mode`) can mislead operations.
- Chunk is boundary-truncated (starts/ends mid-entry), so consistency checks require adjacent chunks for full sentence/quote continuity.

**Study notes**
- Focus review on semantic fidelity for safety-sensitive docs: timekeeping (`hwclock` drift/11-minute mode), loop-device lifecycle (`losetup`), and mount behavior/policy (`mount`).
- Verify translated units/suffixes and machine-readable format guidance (`--json`, `--raw`, column lists), since users script against these tools.
- Confirm path/env var literals and command examples remain untouched and copy-paste safe.
