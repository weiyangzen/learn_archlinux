# Research: sources/gaming/wine/dlls/cards/Makefile.in

Source group: `group-018508-d1027d1a304e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/cards/Makefile.in`
- **Purpose/role:** Builds `cards.dll` and import library `cards`; compiles `cards.c` + `cards.rc`.
- **Key config/deps:** `IMPORTS = user32 gdi32`; version metadata set (`VER_FILEDESCRIPTION_STR`, `VER_PRODUCTVERSION`).
- **Risks/study notes:** Build/runtime API surface is tightly tied to Win32 GDI/User APIs; resource compilation correctness is critical because runtime loads bitmaps by numeric IDs.

### `sources/gaming/wine/dlls/cards/b1fv.bmp`
- **Purpose/role:** Card-back bitmap asset used by multiple back IDs via `cards.rc`.
- **Deps/integration:** Loaded as Win32 `BITMAP` resource and consumed by `cdtInit`/`cdtDrawExt`.
- **Risks/study notes:** Shared asset reuse means one edit affects several card-back themes; binary/palette format is opaque in diff review.

### `sources/gaming/wine/dlls/cards/b2fv.bmp`
- **Purpose/role:** Alternate card-back bitmap asset reused for several back IDs.
- **Deps/integration:** Referenced by named resource aliases in `cards.rc`, then loaded by ID in `cards.c`.
- **Risks/study notes:** Same reuse coupling risk as `b1fv.bmp`; any conversion/recompression can break visual parity.

### `sources/gaming/wine/dlls/cards/c1.bmp`
- **Purpose/role:** Club Ace face bitmap (`c1`).
- **Deps/integration:** Resource ID `0` in `cards.rc`; used when `card == 0`.
- **Risks/study notes:** ID ordering must remain stable with card encoding (`face*4+suit`).

### `sources/gaming/wine/dlls/cards/c10.bmp`
- **Purpose/role:** Club 10 face bitmap.
- **Deps/integration:** Resource ID `36` in `cards.rc`.
- **Risks/study notes:** Card filename and numeric ID mapping must stay aligned with encoding logic.

### `sources/gaming/wine/dlls/cards/c2.bmp`
- **Purpose/role:** Club 2 face bitmap.
- **Deps/integration:** Resource ID `4`.
- **Risks/study notes:** Binary asset; regression detection needs visual or checksum-based validation.

### `sources/gaming/wine/dlls/cards/c3.bmp`
- **Purpose/role:** Club 3 face bitmap.
- **Deps/integration:** Resource ID `8`.
- **Risks/study notes:** Same ID/index coupling with `cards.h`/`cards.c`.

### `sources/gaming/wine/dlls/cards/c4.bmp`
- **Purpose/role:** Club 4 face bitmap.
- **Deps/integration:** Resource ID `12`.
- **Risks/study notes:** Palette/bit-depth changes may produce rendering artifacts in GDI blits.

### `sources/gaming/wine/dlls/cards/c5.bmp`
- **Purpose/role:** Club 5 face bitmap.
- **Deps/integration:** Resource ID `16`.
- **Risks/study notes:** Keep source asset dimensions consistent with deck set.

### `sources/gaming/wine/dlls/cards/c6.bmp`
- **Purpose/role:** Club 6 face bitmap.
- **Deps/integration:** Resource ID `20`.
- **Risks/study notes:** Any mismatch in resource compile can cause `cdtInit` failure (hard fail).

### `sources/gaming/wine/dlls/cards/c7.bmp`
- **Purpose/role:** Club 7 face bitmap.
- **Deps/integration:** Resource ID `24`.
- **Risks/study notes:** Not self-describing at runtime; correctness depends on rc numbering.

### `sources/gaming/wine/dlls/cards/c8.bmp`
- **Purpose/role:** Club 8 face bitmap.
- **Deps/integration:** Resource ID `28`.
- **Risks/study notes:** Asset updates should be validated for border/transparent-pixel behavior.

### `sources/gaming/wine/dlls/cards/c9.bmp`
- **Purpose/role:** Club 9 face bitmap.
- **Deps/integration:** Resource ID `32`.
- **Risks/study notes:** No metadata checks in code beyond load success.

### `sources/gaming/wine/dlls/cards/cards.c`
- **Purpose/role:** Core DLL implementation for init/load, draw, and teardown of card graphics.
- **Important symbols/config:** `cdtInit`, `cdtDrawExt`, `cdtDraw`, `cdtAnimate` (stub), `cdtTerm`, `DllMain`; globals `hInst`, `cardWidth`, `cardHeight`, `cardBitmaps[CARD_MAX+1]`; mode handling via `MODE_*`.
- **Deps/integration:** Uses Win32 GDI/User (`LoadBitmapA`, `BitBlt/StretchBlt`, regions/clipping, brushes, DC management); consumes IDs from `cards.rc`/constants from `cards.h`.
- **Risks/study notes:** `cdtAnimate` unimplemented; GDI leak risk (`CreateSolidBrush` not deleted); early `return FALSE` paths can leak `hMemoryDC`; erase rect in `cdtDrawExt` uses `cardWidth/cardHeight` instead of `dx/dy`; no thread-safety around globals.

### `sources/gaming/wine/dlls/cards/cards.h`
- **Purpose/role:** Public constants/macros for card IDs, backs, modes, and card decoding.
- **Important symbols/config:** `CARD_*`, `CARD_BACK_*`, `CARD_MAX=68`, `MODE_*`, `MODEFLAG_DONT_ROUND_CORNERS`, `SUIT_FROM_CARD`, `FACE_FROM_CARD`.
- **Deps/integration:** Contract used by callers and by `cards.c`; must stay synchronized with `cards.rc` numbering.
- **Risks/study notes:** Any renumbering breaks ABI/behavior; macro decoding assumes exact encoding (`face*4+suit`).

### `sources/gaming/wine/dlls/cards/cards.rc`
- **Purpose/role:** Resource manifest mapping numeric IDs `0..68` to bitmap files.
- **Important symbols/config:** Ordered IDs for 52 faces + free mask + backs + `thex/theo`; named aliases (`weave1`, `robot`, etc.) still map to numeric IDs.
- **Deps/integration:** `cdtInit` loads by `MAKEINTRESOURCEA(i)` loop; `cards.h` constants assume this exact map.
- **Risks/study notes:** Multiple back IDs intentionally reuse `b1fv.bmp`/`b2fv.bmp`; editing those files has broad visual impact.

### `sources/gaming/wine/dlls/cards/cards.spec`
- **Purpose/role:** Wine export spec for DLL entry points.
- **Important symbols/config:** Exports `cdtAnimate`, `cdtDraw`, `cdtDrawExt`, `cdtInit`, `cdtTerm` as `stdcall`.
- **Deps/integration:** Defines ABI boundary consumed by Windows apps/games.
- **Risks/study notes:** Signature/order changes are breaking ABI changes.

### `sources/gaming/wine/dlls/cards/cj.bmp`
- **Purpose/role:** Club Jack face bitmap.
- **Deps/integration:** Resource ID `40`.
- **Risks/study notes:** Face-card assets are more detailed; conversion artifacts are easier to notice.

### `sources/gaming/wine/dlls/cards/ck.bmp`
- **Purpose/role:** Club King face bitmap.
- **Deps/integration:** Resource ID `48`.
- **Risks/study notes:** Ensure palette preservation; lossy transforms are likely unacceptable.

### `sources/gaming/wine/dlls/cards/cq.bmp`
- **Purpose/role:** Club Queen face bitmap.
- **Deps/integration:** Resource ID `44`.
- **Risks/study notes:** Same visual-regression concerns as other face cards.

### `sources/gaming/wine/dlls/cards/d1.bmp`
- **Purpose/role:** Diamond Ace face bitmap.
- **Deps/integration:** Resource ID `1`.
- **Risks/study notes:** Suit-color semantics are encoded visually only (no runtime color logic).

### `sources/gaming/wine/dlls/cards/d10.bmp`
- **Purpose/role:** Diamond 10 face bitmap.
- **Deps/integration:** Resource ID `37`.
- **Risks/study notes:** ID grid (`rank*4+suit`) must remain intact.

### `sources/gaming/wine/dlls/cards/d2.bmp`
- **Purpose/role:** Diamond 2 face bitmap.
- **Deps/integration:** Resource ID `5`.
- **Risks/study notes:** Same binary-asset maintenance concerns.

### `sources/gaming/wine/dlls/cards/d3.bmp`
- **Purpose/role:** Diamond 3 face bitmap.
- **Deps/integration:** Resource ID `9`.
- **Risks/study notes:** Loading failures here fail entire init loop.

### `sources/gaming/wine/dlls/cards/d4.bmp`
- **Purpose/role:** Diamond 4 face bitmap.
- **Deps/integration:** Resource ID `13`.
- **Risks/study notes:** Keep dimensions/palette aligned with the deck set.

### `sources/gaming/wine/dlls/cards/d5.bmp`
- **Purpose/role:** Diamond 5 face bitmap.
- **Deps/integration:** Resource ID `17`.
- **Risks/study notes:** Non-text binary diff review is difficult; rely on render checks.

### `sources/gaming/wine/dlls/cards/d6.bmp`
- **Purpose/role:** Diamond 6 face bitmap.
- **Deps/integration:** Resource ID `21`.
- **Risks/study notes:** Same deck-index coupling.

### `sources/gaming/wine/dlls/cards/d7.bmp`
- **Purpose/role:** Diamond 7 face bitmap.
- **Deps/integration:** Resource ID `25`.
- **Risks/study notes:** Same resource integrity concerns.

### `sources/gaming/wine/dlls/cards/d8.bmp`
- **Purpose/role:** Diamond 8 face bitmap.
- **Deps/integration:** Resource ID `29`.
- **Risks/study notes:** Visual QA needed after any tooling rewrite.

### `sources/gaming/wine/dlls/cards/d9.bmp`
- **Purpose/role:** Diamond 9 face bitmap.
- **Deps/integration:** Resource ID `33`.
- **Risks/study notes:** Same numbering and format stability requirements.

### `sources/gaming/wine/dlls/cards/dj.bmp`
- **Purpose/role:** Diamond Jack face bitmap.
- **Deps/integration:** Resource ID `41`.
- **Risks/study notes:** Higher-detail face card; aliasing/compression changes highly visible.

### `sources/gaming/wine/dlls/cards/dk.bmp`
- **Purpose/role:** Diamond King face bitmap.
- **Deps/integration:** Resource ID `49`.
- **Risks/study notes:** Maintain exact bitmap compatibility for classic card appearance.

### `sources/gaming/wine/dlls/cards/dq.bmp`
- **Purpose/role:** Diamond Queen face bitmap.
- **Deps/integration:** Resource ID `45`.
- **Risks/study notes:** Same as other royal card assets.

### `sources/gaming/wine/dlls/cards/free.bmp`
- **Purpose/role:** `CARD_FREE_MASK` ghost-mask bitmap used in ghost/invisible modes.
- **Deps/integration:** Resource ID `52`; selected in `cdtDrawExt` for `MODE_GHOST`/`MODE_INVISIBLEGHOST`.
- **Risks/study notes:** Rendering semantics depend on raster op (`SRCAND`) and background color handling.

### `sources/gaming/wine/dlls/cards/h1.bmp`
- **Purpose/role:** Heart Ace face bitmap.
- **Deps/integration:** Resource ID `2`.
- **Risks/study notes:** Suit mapping consistency with `SUIT_FROM_CARD`.

### `sources/gaming/wine/dlls/cards/h10.bmp`
- **Purpose/role:** Heart 10 face bitmap.
- **Deps/integration:** Resource ID `38`.
- **Risks/study notes:** Keep ID/rank alignment.

### `sources/gaming/wine/dlls/cards/h2.bmp`
- **Purpose/role:** Heart 2 face bitmap.
- **Deps/integration:** Resource ID `6`.
- **Risks/study notes:** Same binary resource constraints.

### `sources/gaming/wine/dlls/cards/h3.bmp`
- **Purpose/role:** Heart 3 face bitmap.
- **Deps/integration:** Resource ID `10`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/h4.bmp`
- **Purpose/role:** Heart 4 face bitmap.
- **Deps/integration:** Resource ID `14`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/h5.bmp`
- **Purpose/role:** Heart 5 face bitmap.
- **Deps/integration:** Resource ID `18`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/h6.bmp`
- **Purpose/role:** Heart 6 face bitmap.
- **Deps/integration:** Resource ID `22`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/h7.bmp`
- **Purpose/role:** Heart 7 face bitmap.
- **Deps/integration:** Resource ID `26`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/h8.bmp`
- **Purpose/role:** Heart 8 face bitmap.
- **Deps/integration:** Resource ID `30`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/h9.bmp`
- **Purpose/role:** Heart 9 face bitmap.
- **Deps/integration:** Resource ID `34`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/hj.bmp`
- **Purpose/role:** Heart Jack face bitmap.
- **Deps/integration:** Resource ID `42`.
- **Risks/study notes:** Face-card fidelity is sensitive to palette edits.

### `sources/gaming/wine/dlls/cards/hk.bmp`
- **Purpose/role:** Heart King face bitmap.
- **Deps/integration:** Resource ID `50`.
- **Risks/study notes:** Same royal-card visual stability concerns.

### `sources/gaming/wine/dlls/cards/hq.bmp`
- **Purpose/role:** Heart Queen face bitmap.
- **Deps/integration:** Resource ID `46`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/s1.bmp`
- **Purpose/role:** Spade Ace face bitmap.
- **Deps/integration:** Resource ID `3`.
- **Risks/study notes:** Card encoding relies on suit order clubs/diamonds/hearts/spades.

### `sources/gaming/wine/dlls/cards/s10.bmp`
- **Purpose/role:** Spade 10 face bitmap.
- **Deps/integration:** Resource ID `39`.
- **Risks/study notes:** Same rank mapping constraints.

### `sources/gaming/wine/dlls/cards/s2.bmp`
- **Purpose/role:** Spade 2 face bitmap.
- **Deps/integration:** Resource ID `7`.
- **Risks/study notes:** Same resource consistency requirements.

### `sources/gaming/wine/dlls/cards/s3.bmp`
- **Purpose/role:** Spade 3 face bitmap.
- **Deps/integration:** Resource ID `11`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/s4.bmp`
- **Purpose/role:** Spade 4 face bitmap.
- **Deps/integration:** Resource ID `15`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/s5.bmp`
- **Purpose/role:** Spade 5 face bitmap.
- **Deps/integration:** Resource ID `19`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/s6.bmp`
- **Purpose/role:** Spade 6 face bitmap.
- **Deps/integration:** Resource ID `23`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/s7.bmp`
- **Purpose/role:** Spade 7 face bitmap.
- **Deps/integration:** Resource ID `27`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/s8.bmp`
- **Purpose/role:** Spade 8 face bitmap.
- **Deps/integration:** Resource ID `31`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/s9.bmp`
- **Purpose/role:** Spade 9 face bitmap.
- **Deps/integration:** Resource ID `35`.
- **Risks/study notes:** Same.

### `sources/gaming/wine/dlls/cards/sj.bmp`
- **Purpose/role:** Spade Jack face bitmap.
- **Deps/integration:** Resource ID `43`.
- **Risks/study notes:** Detailed face art; visual deltas should be manually inspected.

### `sources/gaming/wine/dlls/cards/sk.bmp`
- **Purpose/role:** Spade King face bitmap.
- **Deps/integration:** Resource ID `51`.
- **Risks/study notes:** Asset compatibility and historical look are both important.

### `sources/gaming/wine/dlls/cards/sq.bmp`
- **Purpose/role:** Spade Queen face bitmap.
- **Deps/integration:** Resource ID `47`.
- **Risks/study notes:** Same face-card maintenance considerations.

### `sources/gaming/wine/dlls/cards/theo.bmp`
- **Purpose/role:** Special deck-back graphic “The O”.
- **Deps/integration:** Resource ID `68`; mapped by `CARD_BACK_THE_O` and used in `MODE_DECKO`.
- **Risks/study notes:** Gameplay/UI may depend on this distinct symbol for deck marker modes.

### `sources/gaming/wine/dlls/cards/thex.bmp`
- **Purpose/role:** Special deck-back graphic “The X”.
- **Deps/integration:** Resource ID `67`; mapped by `CARD_BACK_THE_X` and used in `MODE_DECKX`.
- **Risks/study notes:** Must remain visually distinct from normal backs and from `theo.bmp` for mode clarity.

