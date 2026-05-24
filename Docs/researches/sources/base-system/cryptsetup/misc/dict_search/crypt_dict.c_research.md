# Research: sources/base-system/cryptsetup/misc/dict_search/crypt_dict.c

Source group: `group-001266-031721eaf9db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/misc/dict_search/Makefile`

- **Purpose**: Builds a small example binary `crypt_dict` from all `*.c` files in this directory, linking against `libcryptsetup`.
- **Important symbols/config**:
  - `TARGET=crypt_dict`
  - `CFLAGS=-O2 -g -Wall -D_GNU_SOURCE` (optimized debug build with GNU extensions)
  - `LDLIBS=-lcryptsetup`
  - `SOURCES=$(wildcard *.c)`, `OBJECTS=$(SOURCES:.c=.o)` for automatic source discovery
- **Dependencies**:
  - Toolchain: `gcc`, `make`
  - Runtime/build library: `libcryptsetup` (and its transitive system deps)
- **Integration role**: Local example build script under `misc/`; not core library build logic, but useful for demonstrating API usage.
- **Risks/limitations**:
  - `wildcard *.c` can accidentally include extra test/helper files if added later.
  - No install target; only ad-hoc local build/clean.
- **Study notes**:
  - Good minimal example of linking external C library with `LDLIBS`.
  - `.PHONY: clean` correctly avoids file-name collision with `clean`.

## FILE: `sources/base-system/cryptsetup/misc/dict_search/README`

- **Purpose**: Documents CLI usage for dictionary-based passphrase search on LUKS/TrueCrypt containers.
- **Important symbols/config**:
  - Command shape: `crypt_dict luks|tcrypt <device|image> <dictionary> [cpus]`
  - Dictionary format: one password per line; comments described as lines starting with `#`
- **Dependencies**:
  - Requires built `crypt_dict` binary and suitable encrypted target.
  - Privilege note: says LUKS requires root; TrueCrypt does not.
- **Integration role**: User-facing operational notes for the sample tool.
- **Risks/limitations**:
  - README comment rule (`#`) does not fully match code behavior (`#!comment` prefix check).
  - Contains minor typos (“nrmal”), and privilege statement is broader than code (code enforces root unconditionally).
- **Study notes**:
  - Treat README as intent, but verify behavior against `crypt_dict.c` for exact semantics.

## FILE: `sources/base-system/cryptsetup/misc/dict_search/crypt_dict.c`

- **Purpose**: Demonstrates parallel dictionary attack workflow using `libcryptsetup` for LUKS or TCRYPT containers.
- **Important symbols/configuration**:
  - `MAX_LEN 512`: max read length per candidate line.
  - `static enum { LUKS, TCRYPT } device_type;`
  - `check(...)`: forks worker, each worker tests `line % max_id == my_id`.
  - LUKS path: `crypt_activate_by_passphrase(..., CRYPT_ANY_SLOT, ...)`
  - TCRYPT path: `crypt_load(cd, CRYPT_TCRYPT, &params)` with `CRYPT_TCRYPT_LEGACY_MODES`
  - Parent waits; on non-success child exit, sends `kill(0, SIGHUP)` to process group.
- **Dependencies**:
  - POSIX process APIs: `fork`, `wait`, `kill`, `prctl`, `setpriority`
  - `libcryptsetup` APIs: `crypt_init`, `crypt_load`, `crypt_activate_by_passphrase`, `crypt_free`
- **Integration role**:
  - Example utility under `misc/` showing how to combine cryptsetup APIs with multi-process brute-force scanning.
  - Educational reference rather than production-safe cracking tool.
- **Risks/limitations**:
  - **Privilege handling mismatch**: code requires root for all modes (`getuid()!=0`), conflicting with README TrueCrypt note.
  - **Comment parsing mismatch**: code skips only lines starting `#!comment`, not generic `#`.
  - **Signal scope risk**: `kill(0, SIGHUP)` targets full process group; may affect unintended sibling processes depending on launch context.
  - **Resource pattern**: children inherit `crypt_device *cd` from parent after `fork`; workable via copy-on-write, but easy to misread and risky if API internals weren’t fork-safe.
  - **Format support narrowness**: LUKS load uses `CRYPT_LUKS1` only; no LUKS2 in this sample.
- **Study notes**:
  - Good case study of coarse-grained parallelization by line-striping across workers.
  - Exit code `2` is a sentinel for “found key”; parent treats any non-zero as stop condition.
  - Uses tty-like newline stripping before API call, which is important for dictionary correctness.

