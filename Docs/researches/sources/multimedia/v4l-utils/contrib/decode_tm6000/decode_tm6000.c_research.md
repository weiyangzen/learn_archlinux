# Research: sources/multimedia/v4l-utils/contrib/decode_tm6000/decode_tm6000.c

Source group: `group-026246-1fed9dd90176`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/contrib/decode_tm6000/decode_tm6000.c`

**Purpose**
- Standalone contrib utility to read TM5600/TM6000 proprietary V4L2 stream format and either:
  - dump raw transport-like data to a file (`--output`), or
  - parse headers/payloads and optionally emit audio blocks to `stdout` (`--audio`).

**Important symbols / configuration**
- CLI parsing via `argp`:
  - `-d` device (default `/dev/video0`)
  - `-i` input file parse mode
  - `-o` raw output dump mode
  - `-f` tuner freq MHz (default `193.25`)
  - `-n` mmap buffer count (min forced to `2`, default `4`)
  - `-a` emit audio payloads
  - `-r` disable mmap path, use `read()`
  - `-v` debug logs
- Stream constants:
  - `TM6000_URB_MSG_LEN = 180`
  - message types `VIDEO/AUDIO/VBI/PTS/ERR`
- Core flow:
  - `prepare_read()` configures format `V4L2_PIX_FMT_TM6000`, optional tuner frequency, mmap buffers, streaming start.
  - `read_stream()` uses `select()+v4l2_rcvbuf()` for mmap or plain `read()`.
  - `read_char()` provides byte-by-byte parser input from `outbuf`.
  - main parser seeks sync byte pattern (`0x47` in high byte), extracts bitfields (`cmd/line/field/block/size`), reads 180-byte payload.

**Dependencies**
- Internal v4l-utils helper API: `../utils/libv4l2util/v4l2_driver.h` (`v4l2_open`, `v4l2_gettryset_fmt_cap`, `v4l2_getset_freq`, `v4l2_mmap_bufs`, `v4l2_start_streaming`, `v4l2_rcvbuf`).
- POSIX I/O + `argp` + libc.

**Integration role**
- Diagnostic/reverse-engineering style contrib tool for legacy TM6000-class USB capture devices.
- Bridges raw device transport to offline analysis (`-o`) and basic payload interpretation (`-i` parse path).

**Risks / correctness concerns**
- Likely copy-direction bug in video case:
  - `memcpy(buf, &img[pos], sizeof(buf));` contradicts comment “Fills video buffer”; expected direction is probably into `img`.
- Intentional/accidental fallthrough from `VIDEO` to `AUDIO` (no `break` after video case) may mix behaviors.
- `recebe_buffer()` copies `buf->length` into fixed `outbuf[692224]` without explicit bounds check.
- Timeout path returns `-errno` even when `select()` returns 0 (timeout) where `errno` may be stale.
- Parsed `size` from header is logged but not used to validate payload length.
- Infinite loops in output/parse modes; no graceful stop or cleanup path except read failure.

**Study notes**
- Header bit layout is inferred by shifts/masks:
  - sync byte in bits 31..24 (`0x47`)
  - `cmd` bits 23..21, `line` 20..12, `field` 11, `block` 10..7.
- Frame assembly assumes interlaced composition (`pos=((line<<1)+field)*linesize + block*180`) and hardcodes `720x480x2`; comment already flags this as incomplete for non-interlaced handling.

---

## `sources/multimedia/v4l-utils/contrib/decode_tm6000/meson.build`

**Purpose**
- Meson target definition for building/installing the `decode_tm6000` contrib executable.

**Important symbols / configuration**
- Sources: `decode_tm6000.c`
- Dependencies: `dep_argp`, `dep_libv4l2util`
- Include path: `v4l2_utils_incdir`
- Installs binary: `executable('decode_tm6000', ..., install: true)`

**Dependencies**
- Build-time linkage explicitly requires argp and v4l2-utils internal helper library.

**Integration role**
- Hooks tool into v4l-utils Meson build so it is compiled with shared project dependency wiring rather than ad-hoc local build flags.

**Risks / study notes**
- Minimal, straightforward build rule; main maintenance risk is upstream dependency name changes (`dep_libv4l2util`, include dir symbol).

