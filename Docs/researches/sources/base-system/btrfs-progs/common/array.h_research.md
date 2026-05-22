# Research: sources/base-system/btrfs-progs/common/array.h

- Purpose: Public interface for the generic pointer array utility.
- Important symbols/config: `struct array { void **data; unsigned int length; unsigned int capacity; }` and API declarations for init/free/append/clear operations.
- Dependencies: Header-only dependency boundary; consumers include this and link with `array.c`.
- Integration role: Defines shared container contract for modules that exchange arrays without exposing implementation internals.
- Risks: API is intentionally minimal (no bounds-checked getter/setter, no shrink op), so callers must enforce indexing and ownership policy.
- Study notes: The zero-initialized struct is a valid pre-init state in practice due to `array.c` behavior.
