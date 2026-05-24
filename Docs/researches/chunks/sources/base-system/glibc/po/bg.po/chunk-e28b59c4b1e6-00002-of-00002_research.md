### CHUNK Notes: [sources/base-system/glibc/po/bg.po](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/po/bg.po)

**Purpose**
- This chunk is a Bulgarian localization segment for `glibc` timezone compiler (`zic`) diagnostics.
- It maps English `msgid` strings from `timezone/zic.c` to Bulgarian `msgstr` messages, mainly for validation errors and compatibility warnings.

**Important symbols / configuration**
- `msgid` / `msgstr`: gettext key-value translation entries.
- `#, c-format`: marks strings with format placeholders (for example `%s`, `%d`) that must remain placeholder-compatible.
- Source references like `#: timezone/zic.c:2480` tie each message to exact `zic.c` call sites.
- Diagnostics here cover:
  - Transition-time limits (`too many transition times`, pre-2014/client limits).
  - Leap-second handling and `-r` option interactions.
  - TZ abbreviation constraints (length/POSIX conformity).
  - Parse/grammar errors (`Odd number of quotation marks`, `Too many input fields`).
  - Backward-compatibility warnings for old `zic`/client versions.

**Dependencies**
- GNU gettext PO workflow (`msgfmt`, runtime locale catalogs).
- `glibc` timezone tooling (`zic`) and tzdata processing pipeline.
- Downstream consumers of tzfiles (older clients explicitly referenced in warnings).

**Integration role**
- Provides localized operator/developer-facing output when building/validating timezone data with Bulgarian locale.
- Helps preserve compatibility messaging across historical tzfile/client behaviors.

**Risks**
- Placeholder mismatch risk in `c-format` entries can break runtime formatting.
- Terminology accuracy risk: timezone/leap-second language is highly technical and easy to mistranslate.
- Some strings suggest minor grammatical/word-choice issues; unclear phrasing can reduce diagnostic clarity.
- Any divergence from evolving upstream `msgid` text can cause untranslated fallbacks.

**Study notes**
- Treat this as diagnostics-focused i18n, not timezone logic itself.
- Cross-check `c-format` entries first in QA.
- For future review, compare with `timezone/zic.c` warnings around client-version compatibility and leap-second expiry/truncation to ensure semantic fidelity.
