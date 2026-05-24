# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/patches/freetype-zlib.diff

Source group: `group-013930-364685930809`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/patches/freetype-zlib.diff`

- **Purpose:** Carries FreeType-specific downstream edits to bundled zlib sources so they compile cleanly inside FreeType’s gzip module (`src/gzip/ftgzip.c`) without symbol/header conflicts or unused-code warnings.
- **Patch strategy:** Uses `#ifndef Z_FREETYPE` gates to remove declarations/definitions not needed by FreeType’s embedded inflate-only usage, and tightens internal linkage (`static`) to avoid cross-unit collisions.
- **Important symbols/configuration:** `Z_FREETYPE` is the central feature switch; `COPY` is renamed to `COPY__`; `inflate_fast`, `inflate_table`, and `inflate_copyright` are made internal/static; `zlib.h` includes `ftzconf.h` instead of `zconf.h`.
- **API-surface changes:** Many public/utility declarations in `zlib.h` are hidden under `!Z_FREETYPE`; explicit `inflateInit2_` declaration/macro path is preserved for FreeType build mode.
- **Memory/runtime adaptation:** `zutil.h` remaps `zmemcpy/zmemcmp/zmemzero` to `ft_memcpy/ft_memcmp/ft_memset`, coupling zlib internals to FreeType memory wrappers.
- **Header hygiene:** Adds include guards to internal headers (`inflate.h`, `inftrees.h`) to prevent duplicate-definition compile failures in this embedding scenario.
- **Dependencies affected:** FreeType gzip integration (`ftgzip.c`), bundled zlib internals (`inflate*`, `zutil*`, checksum files), and FreeType config header plumbing via `ftzconf.h`.
- **Integration role:** Acts as a vendor patch layer in Qt’s third-party FreeType copy, aligning upstream zlib code with FreeType’s build model rather than generic standalone zlib consumption.
- **Primary risks:** Divergence from upstream zlib makes future rebases harder; incorrect `Z_FREETYPE` define usage can hide required APIs; `static`/macro remaps may mask link issues until integration-time.
- **Behavioral risk focus:** checksum combine helpers and ancillary APIs are conditionally removed; safe only if FreeType path never relies on those entry points.
- **Study notes:** Treat this as a compile/link compatibility patch, not a functional decompression redesign; when updating zlib/FreeType versions, re-validate each gated symbol against actual `ftgzip` call graph and header include order.

