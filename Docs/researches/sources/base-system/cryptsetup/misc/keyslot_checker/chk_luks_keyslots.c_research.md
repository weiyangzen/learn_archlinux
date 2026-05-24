# Research: sources/base-system/cryptsetup/misc/keyslot_checker/chk_luks_keyslots.c

Source group: `group-001268-397a13213ea2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/cryptsetup/misc/keyslot_checker/Makefile`
- **Purpose:** Builds a standalone diagnostic binary `chk_luks_keyslots` for the `misc/keyslot_checker` tool.
- **Important symbols/configuration:**
  - `TARGETS=chk_luks_keyslots`
  - `CFLAGS=-O0 -g -Wall -D_GNU_SOURCE` (debug-friendly, no optimization)
  - `LDLIBS=-lcryptsetup -lm` (links cryptsetup + math)
  - `CC=gcc`
  - `clean` removes objects, backup files, core dumps, and target.
- **Dependencies:** GNU make + `gcc`; runtime link requirements from `libcryptsetup` and `libm`.
- **Integration role:** Local utility build script under `misc`; not showing install/packaging steps here.
- **Risks/notes:**
  - Hardcoded compiler/toolchain (`gcc`) reduces portability/flexibility.
  - Manual link order in README differs from best-practice object-then-libs ordering; this Makefile uses proper target rule order.

### `sources/base-system/cryptsetup/misc/keyslot_checker/README`
- **Purpose:** User-facing docs for detecting suspicious low-entropy regions in LUKS keyslot areas (possible overwrite damage such as RAID metadata/partition tables).
- **Important symbols/configuration:**
  - Tool name: `chk_luks_keyslots`
  - Demonstrates default behavior and `-v` verbose mode output with hexdump.
  - Shows practical interpretation: “good” vs “faulty” keyslot entropy findings.
- **Dependencies:** Expects corresponding cryptsetup version and local compile via `make` (or manual `gcc` line).
- **Integration role:** Operational guide for a support/forensics-style utility, including expected output patterns.
- **Risks/notes:**
  - Manual compile line puts libraries before source (`gcc -lm -lcryptsetup chk_luks_keyslots.c ...`), which can fail on some linkers/settings.
  - Documentation emphasizes probabilistic detection; low entropy flags are indicators, not proof.
  - Explicitly free documentation license block included.

### `sources/base-system/cryptsetup/misc/keyslot_checker/chk_luks_keyslots.c`
- **Purpose:** Scans active **LUKS1** keyslots sector-by-sector, computes normalized byte-level sample entropy, and reports sectors below a threshold as potential overwrite damage.
- **Important symbols/configuration:**
  - Global defaults: `sector_size=512`, `threshold=0.90`, `print_decimal=0`, `verbose=0`.
  - CLI options:
    - `-t` entropy threshold (`0.0..1.0`)
    - `-s` sector size (`>=1`; practical guidance in help text)
    - `-v` verbose hexdump for flagged sectors
    - `-d` decimal address output
  - Core functions:
    - `ent_samp()` computes normalized Shannon entropy (`/8.0`)
    - `check_keyslots()` enumerates keyslots via libcryptsetup, reads raw device sectors, flags low-entropy sectors
    - `hexdump_*()` outputs suspicious sector bytes
- **Dependencies:**
  - POSIX I/O (`open`, `lseek`, `read`, `close`)
  - `libcryptsetup` APIs: `crypt_init`, `crypt_load`, `crypt_get_type`, `crypt_keyslot_max`, `crypt_keyslot_status`, `crypt_keyslot_area`, `crypt_free`
  - `libm` (`log2`)
- **Integration role:** Bridge between cryptsetup metadata (where keyslots are) and direct raw-device reads (what bytes are actually there), intended for diagnostics/recovery workflows.
- **Risks/notes:**
  - Declared as LUKS1-focused (`crypt_load(..., CRYPT_LUKS, ...)` and header comment).
  - `sector_size` is user-controlled and used for stack buffer sizing (`unsigned char buffer[sector_size]`): very large `-s` can stress stack.
  - No upper bound on `-s`; only lower bound validated.
  - Entropy-based detection has inherent false positive/false negative tradeoff; overwritten high-entropy data may evade detection.
  - Uses `off_t` iteration with `uint64_t` boundaries; very large-offset behavior depends on platform `off_t` width.

