## `sources/base-system/util-linux/po-man/uk.po` (chunk `00008/00010`)
- **Purpose**
  - Ukrainian gettext catalog for util-linux manpage content (`po-man`), mapping English `msgid` strings to Ukrainian `msgstr` for rendered localized man pages.

- **What this chunk covers**
  - Large mid/late section of `mount(8)` docs: filesystem-specific mount options (`overlayfs`, `reiserfs`, `ubifs`, `udf`, `ufs`, `vfat`, `usbfs`), `dm-verity`, loop-device behavior, exit codes, external helpers, env vars, and caveats.
  - Transition into other command manpages: `mountpoint(1)`, `nsenter(1)`, `pivot_root(8)`, `prlimit(1)`, `readprofile(8)`, `renice(1)`, `rfkill(8)`, `rtcwake(8)`, `setarch(8)`, `setpgid(1)`, `setpriv(1)`, `setsid(1)`, `swapon(8)`.

- **Important symbols / localization mechanics**
  - PO structure: `msgid`/`msgstr`, source refs (`#:` to `*.adoc`), flags like `#, fuzzy`, and formatting hints (`no-wrap`, `type: Labeled list`, `Title`).
  - Many semantic tokens must stay intact: option forms (`--foo`, `-x`), placeholders (`_PID_`, `_path_`, `__value__`), inline markup (`*bold*`, `_italic_`), literal paths (`/proc/...`), and code blocks.

- **Dependencies**
  - Depends on util-linux AsciiDoc manpage sources (`../sys-utils/*.adoc`) and gettext tooling/workflow for extracting/merging/updating catalogs.
  - Output quality depends on upstream string stability and PO merge quality (notably where `fuzzy` exists).

- **Integration role**
  - Feeds localized manpage build/package output for Ukrainian docs in the base-system util-linux distribution.
  - This chunk indicates broad command coverage; translation correctness here directly affects CLI help usability for system administration tasks.

- **Risks observed in this chunk**
  - Multiple `fuzzy` entries and some empty `msgstr` indicate potentially outdated or incomplete translations.
  - Terminology drift/inconsistency across closely related security/namespace features (`setns`, pidfs inode notation, capability wording).
  - High risk of formatting breakage if placeholders/markup are mistranslated (especially option grammars and brace/pipe forms).
  - Versioned behavior notes (kernel/util-linux version gates) are present; stale translation can mislead on feature availability.

- **Study notes**
  - Prioritize review of `fuzzy` + empty targets first; they are likely merge-conflict artifacts.
  - Validate option grammar strings exactly against `msgid` (especially bracket/brace/pipe syntax).
  - Spot-check recently added features in this chunk (`statmount`, `PID:inode`, `--ptracer`, Landlock/Seccomp options, new exit code notes) since these are common translation lag points.

