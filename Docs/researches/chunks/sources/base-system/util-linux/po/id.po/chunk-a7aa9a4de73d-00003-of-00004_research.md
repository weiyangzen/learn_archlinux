## `sources/base-system/util-linux/po/id.po` (chunk `00003/00004`)

**Purpose**
- Indonesian (`id`) gettext catalog for `util-linux` CLI tools.
- This chunk localizes user-facing strings for many binaries, notably `ipcs`, `lsipc`, `irqtop/lsirq`, `losetup`, `lscpu`, `lsmem`, `lsns`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `wdctl`, `zramctl`, `agetty`, `script*`, `setterm`, `more/pg`, and others.

**Important symbols/configuration in this chunk**
- `#: path:line` references map each message to C source locations (traceability for maintainers).
- Flags affecting translation workflow:
  - `#, fuzzy` indicates potentially outdated/unverified translations.
  - `#, c-format` / `#, no-c-format` require strict placeholder compatibility (`%d`, `%u`, `%<PRIu64>`, etc.).
  - `msgid_plural` + `msgstr[0]/msgstr[1]` plural forms are present.
- Many operational/help strings (`--options`, mutually exclusive constraints, error paths) are localized here, so this file directly affects CLI UX and diagnostics.

**Dependencies**
- GNU gettext toolchain (`xgettext`/`msgmerge`/`msgfmt`) and runtime locale loading (`.po` → `.mo`).
- Strong coupling to upstream source strings in `sys-utils/*`, `term-utils/*`, `text-utils/*`; source message changes can invalidate translations.

**Integration role**
- Acts as the Indonesian language layer across util-linux command outputs.
- Supports both human-readable output and script-sensitive output text (some comments explicitly note backward compatibility constraints, e.g., `ipcs` formatting).

**Risks observed in this chunk**
- High `fuzzy` density suggests translation drift after upstream string changes.
- Placeholder/type mismatches are plausible in some entries (e.g., `%d` vs `%u`, width/type macro variants); can cause `msgfmt --check-format` failures or runtime formatting issues.
- Untranslated `msgstr ""` entries remain for some messages.
- Terminology/typo inconsistencies (example patterns in chunk: misspellings, mixed English/Indonesian labels) may reduce clarity.
- Script-parsed outputs could be destabilized if translated format deviates from expected structure.

**Study notes**
- Prioritize verification of all `c-format` + `fuzzy` entries with automated checks (`msgfmt -c --check-format`).
- Review untranslated/empty `msgstr` and script-sensitive blocks first (`ipcs`, table headers, machine-readable/help options).
- Keep source-reference-driven review: start from dense areas (`ipcs.c`, `lsipc.c`, `mount.c`, `unshare.c`, `setpriv.c`, `script*.c`) where operational correctness matters most.
