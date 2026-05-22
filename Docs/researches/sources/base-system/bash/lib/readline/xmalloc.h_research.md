# Research: sources/base-system/bash/lib/readline/xmalloc.h

## Purpose
Declares memory wrapper APIs used across Readline and defines the common pointer typedef used by those wrappers.

## Important symbols and config
- Header guard: `_XMALLOC_H_`.
- Typedef macro: `PTR_T` defaults to `void *` if not already defined.
- Declarations: `xmalloc`, `xrealloc`, `xfree`.
- Includes `rlstdc.h` from either internal or installed include path depending on `READLINE_LIBRARY`.

## Dependencies
- Depends on `size_t` availability from included headers chain.
- Shared by multiple Readline C files.

## Integration role
Provides a stable allocator interface for internal source files and external builds that compile Readline as library vs in-tree source.

## Risks
- Type compatibility relies on consistent `PTR_T` expectation across compilation units.

## Study notes
- Small interface-only header; mainly important for build/include-path portability.
