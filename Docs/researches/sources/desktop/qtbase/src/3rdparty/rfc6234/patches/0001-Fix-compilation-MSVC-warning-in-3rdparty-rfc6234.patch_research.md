# Research: sources/desktop/qtbase/src/3rdparty/rfc6234/patches/0001-Fix-compilation-MSVC-warning-in-3rdparty-rfc6234.patch

Source group: `group-014038-120f767e2406`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/rfc6234/patches/0001-Fix-compilation-MSVC-warning-in-3rdparty-rfc6234.patch`

- **Purpose**
  - Local Qt patch against vendored `rfc6234` SHA-384/512 code to fix MSVC compilation warnings by changing 64-bit hex literal suffixes from `ll` to `ull`.

- **Important symbols / configuration**
  - Touches `src/3rdparty/rfc6234/sha384-512.c`.
  - Updated constant tables:
    - `SHA384_H0[]` (initial hash state for SHA-384)
    - `SHA512_H0[]` (initial hash state for SHA-512)
    - `K[80]` (round constants in compression function)
  - Applies in the `#else /* !USE_32BIT_ONLY */` path for the `K` table; `SHA*_H0` are also in the 64-bit constant area.
  - Type target is `uint64_t`; suffix now explicitly unsigned (`ull`).

- **Dependencies**
  - Depends on C compiler literal typing rules and `uint64_t` definitions.
  - Cryptographic constants are from FIPS 180-3 (as comments note); numeric values remain unchanged.

- **Integration role**
  - Acts as a maintenance patch in Qt’s 3rd-party patch stack, keeping vendored RFC6234 code warning-clean on MSVC without changing algorithm behavior.
  - Improves portability/clean CI for Windows toolchains (especially warning-as-error builds).

- **Risks**
  - **Low functional risk**: only literal suffix/type intent changed, not constant bit patterns.
  - Main risk is patch drift during 3rd-party code upgrades (hunk offsets/conflicts), not runtime behavior.
  - If upstream source later changes formatting/constants, this patch may need rebasing or dropping.

- **Study notes**
  - This is a type-correctness/compiler-hygiene patch, not a crypto logic patch.
  - `USE_32BIT_ONLY` split is important when auditing SHA paths; this change is specifically in 64-bit literal-heavy code.
  - Worth checking whether this exact fix is already upstream in newer RFC6234 snapshots to reduce local delta.

