# Research: sources/base-system/bash/lib/intl/tsearch.h

## Purpose
Compatibility header that either imports native `<search.h>` APIs or declares fallback tree-search interfaces.

## Important Symbols / Config
- Feature gate: `HAVE_TSEARCH`.
- Fallback declarations: `tsearch`, `tfind`, `tdelete`, `twalk`.
- Visit enum for traversals: `VISIT { preorder, postorder, endorder, leaf }`.

## Dependencies
- Native mode depends on system `<search.h>`.
- Fallback mode pairs with local `tsearch.c` implementation.

## Integration Role
Ensures consistent API surface regardless of platform libc capabilities.

## Risks / Edge Cases
- ABI mismatches can occur if native and fallback assumptions diverge.
- Consumers must honor callback contracts exactly (key comparison and traversal callback signatures).

## Study Notes
- Small but important portability shim for search-tree functionality.
