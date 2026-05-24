# Research: sources/base-system/glibc/iconvdata/viscii.c

Source group: `group-002314-4cf954004833`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/utf-7.c`

**Purpose**
Implements a stateful `gconv` module for both `UTF-7//` and `UTF-7-IMAP//`, covering decode (UTF-7 -> UCS-4) and encode (UCS-4 -> UTF-7).

**Important symbols/configuration**
- `enum variant { UTF7, UTF_7_IMAP }` and `names[]`: variant order is coupled to lookup logic.
- `enum direction { illegal_dir, from_utf7, to_utf7 }` + `struct utf7_data`: per-step runtime mode.
- Character classification helpers:
  - `isdirect`, `isxdirect` (different rules per variant),
  - `needs_explicit_shift` (UTF-7 shift-back behavior),
  - `shift_character` (`+` vs `&`),
  - `base64` (`/` for UTF-7, `,` for IMAP variant).
- `gconv_init`/`gconv_end`: determine direction/variant, set min/max byte requirements, allocate/free step-private state.
- Two macro-driven loop bodies (`FROM_LOOP`, `TO_LOOP`) included through `iconv/loop.c`.
- `EMIT_SHIFT_TO_INIT`: flush logic for state reset, including trailing base64 bits and `-` emission in encode direction.

**Dependencies**
- glibc `gconv` framework (`<gconv.h>`, `iconv/loop.c`, `iconv/skeleton.c`).
- `mbstate_t` state fields (`__count`, `__value.__wch`) used as a custom bit-packed state machine.
- Internal glibc helpers/macros (`__glibc_likely`, `STANDARD_*_ERR_HANDLER`, `put32/get32`).

**Integration role**
Acts as the UTF-7/UTF-7-IMAP codec plugin within glibc iconv conversion pipelines, especially for streaming/incremental conversion where shift/base64 state must persist across buffer boundaries.

**Risks**
- High state-machine complexity (bit packing + surrogate handling) makes boundary bugs easy.
- Variant differences are subtle and easy to regress (`+`/`&`, `/`/`,`, IMAP termination rules).
- Multiple `abort()` paths assume impossible states; corrupted state could terminate process.
- Strict malformed-input checks can break compatibility if behavior diverges from external implementations.

**Study notes**
- Trace `__count` transitions for both directions; map each state to “base64 active/pending bits.”
- Build tests for:
  - shift enter/exit (`+-`, `&-`),
  - surrogate pair encode/decode boundaries,
  - IMAP-specific termination (`-` required),
  - incomplete input/output buffer edge cases.
- Keep `names[]` order synchronized with `enum variant`; init logic depends on it.

---

### `sources/base-system/glibc/iconvdata/viscii.c`

**Purpose**
Defines VISCII charset conversion via glibc’s generic 8-bit conversion template.

**Important symbols/configuration**
- `#define TABLES <viscii.h>`: mapping table source.
- `#define CHARSET_NAME "VISCII//"`: exposed encoding name.
- `#define HAS_HOLES 0`: all 256 byte values are defined.
- `#include <8bit-gap.c>`: generic implementation body is instantiated from these macros.

**Dependencies**
- `viscii.h` for forward/reverse mapping tables.
- `8bit-gap.c` shared template for 8-bit charset converters.

**Integration role**
Minimal “wiring” file that registers and configures VISCII support in glibc iconv without custom loop logic.

**Risks**
- Correctness depends almost entirely on `viscii.h` table quality.
- Legacy encoding: potential interoperability mismatches with nonstandard mappings in external tools.
- Even with `HAS_HOLES=0`, Unicode->VISCII reversibility may still require checking for mapping ambiguities at table level.

**Study notes**
- Review `viscii.h` to confirm round-trip behavior for Vietnamese-specific characters.
- Add exhaustive 0x00–0xFF round-trip tests and spot checks against known VISCII references.
- Since logic is template-based, debugging issues usually means inspecting data tables first, not this file.

