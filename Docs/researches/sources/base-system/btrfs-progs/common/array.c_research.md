# Research: sources/base-system/btrfs-progs/common/array.c

- Purpose: Implements a small extensible array of `void *` with fixed growth increments (`alloc_increment=32`) for generic pointer storage.
- Important symbols/config: `struct array` lifecycle via `array_init`, `array_append`, `array_free`, `array_free_elements`, `array_clear`, `array_use_capacity`; append does `realloc` + zero-init of new slots.
- Dependencies: libc allocation/string APIs (`calloc`, `realloc`, `free`, `memset`) and public type/prototypes from `common/array.h`.
- Integration role: Shared low-level container helper used by higher-level btrfs-progs modules that need lightweight pointer vectors without external container deps.
- Risks: No overflow guard on `(capacity + alloc_increment) * sizeof(void *)`; element ownership is caller-defined, so double-free/leak risk if `array_free_elements` usage is inconsistent.
- Study notes: Data pointers may become invalid after `array_append` because of relocation; callers must not keep stable references into `arr->data` across appends.
