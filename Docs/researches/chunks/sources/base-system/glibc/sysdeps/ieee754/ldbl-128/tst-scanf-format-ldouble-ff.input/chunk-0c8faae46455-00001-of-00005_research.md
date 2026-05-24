## Chunk Notes: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input` (bytes 0–262144)

### Purpose
Data corpus for `scanf`-format tests targeting uppercase floating conversion forms for `long double` (`%LF`, plus width/suppression variants). This chunk stresses parser acceptance, token consumption, and exact value decoding for ldbl-128 builds.

### Important symbols/configuration in this chunk
- Record style is colon-separated test vectors beginning with format token, e.g.:
  - `%LF:...`
  - `%*LF:...` (assignment suppression)
  - `%1LF:...` / `%*1LF:...` (width-limited)
- Fields encode:
  - input lexeme
  - expected `scanf` return value
  - expected consumed character count (`%lln`-style count in harness)
  - expected normalized value (present when conversion is expected to assign)
- Value space covered here includes:
  - `INFINITY`/`-INFINITY`, signed zeros (`-0.0`, `-.0`, `+.0`)
  - `NAN(...)` payload spellings and sign variants
  - extremely large decimal literals mapping to max finite (`0x1.ffffffff...p16383`)
  - very small literals mapping near min normal/subnormal edge (`0x1p-16382`)
  - leading-zero decimal variants and explicit sign variants

### Dependencies
- Consumed by the generic scanf test harness (`tst-scanf-format-skeleton.c`) via long-double specialization (`tst-scanf-format-skeleton-ldouble.c`).
- Real-value parsing/comparison behavior comes from `tst-scanf-format-real.h`.
- Selected through sysdeps for the `ieee754/ldbl-128` long-double model.

### Integration role
Acts as architecture-specific golden input for the scanf-family long-double tests (`fscanf`/`vfscanf`/`sscanf` wrappers) to ensure ldbl-128 parsing behavior is correct and stable across case forms, width handling, and edge numeric values.

### Risks
- Very brittle maintenance surface: tiny lexer/count behavior changes can break many rows.
- Huge decimal constants are hard to audit manually; accidental edits are high risk.
- Tight coupling to ldbl-128 representation/normalization expectations.
- Potential drift versus sibling datasets (`...-f.input`, other ldbl formats) can hide case-specific regressions.

### Study notes
- Read this together with `stdio-common/tst-scanf-format-skeleton.c` to interpret `result/count/match` semantics.
- Compare against `tst-scanf-format-ldouble-f.input` to isolate uppercase/lowercase behavior differences.
- Width-1 rows (`%1LF`) are especially useful for understanding early-stop tokenization and partial-consumption rules.
