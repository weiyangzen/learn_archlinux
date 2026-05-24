# Research: sources/multimedia/sof/tools/probes/probes_demux.h

Source group: `group-026156-c54d6549196b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/probes/CMakeLists.txt`
- **Purpose**: Builds and installs the `sof-probes` CLI tool from `probes_demux.c` and `probes_main.c`.
- **Important configuration**:
  - Requires CMake `3.13+`.
  - Adds strict compile flags: `-Wall -Werror`.
  - Includes SOF headers from `../../src/include` and RTOS headers from `../../xtos/include` (explicit TODO says this dependency should be removed).
  - Installs binary to `bin`.
- **Dependencies**: C toolchain, SOF internal headers (including probe IPC format definitions).
- **Integration role**: Entry point for packaging this utility into build/install flows.
- **Risks**:
  - `-Werror` can break builds on newer compilers due to warning drift.
  - RTOS include path coupling suggests layering leak.
- **Study notes**: Track which symbols from `xtos/include` are actually used and whether they can be replaced by host-side/public headers.

### `sources/multimedia/sof/tools/probes/probes_demux.c`
- **Purpose**: Core streaming parser/demultiplexer for SOF probe DMA frames; validates packets and writes per-buffer output (`.wav` for audio, `.bin` otherwise).
- **Important symbols/configuration**:
  - Limits: `PACKET_MAX_SIZE=4096`, `DATA_READ_LIMIT=4096`, `FILES_LIMIT=32`, `FILE_PATH_LIMIT=128`.
  - Parser state machine: `READY -> SYNC -> CHECK`.
  - `dma_frame_parser` holds staging buffer, packet buffer, copy cursor, and per-buffer file metadata.
  - `is_audio_format()` uses `PROBE_MASK_FMT_TYPE`/`PROBE_MASK_AUDIO_FMT` bit masks.
  - `sample_rate[]` table maps encoded rate index to Hz.
  - `validate_data_packet()` checksum is additive over packet header fields (32-bit sum compared to trailing 64-bit value).
  - `finalize_wave_files()` back-fills RIFF/data sizes after capture.
- **Dependencies**:
  - SOF IPC header: `<ipc/probe_dma_frame.h>` for packet layout and bit masks.
  - Local WAV struct definitions: `"wave.h"`.
  - C stdlib/stdio/string/unistd.
- **Integration role**: Implements all parsing logic used by `probes_main.c`; this is the functional heart of `sof-probes`.
- **Risks**:
  - `parser_init()` has a likely bug: after `p->packet = malloc(...)`, it checks `if (!p)` instead of `if (!p->packet)`.
  - Multiple fatal paths call `exit(0)` (success code on error).
  - `sprintf(path, ...)` has no bounds check.
  - Cast-based sync read `*((uint32_t *)&p->data[i])` may be unaligned on strict architectures.
  - `fwrite`/`fseek` return values are unchecked; potential silent data loss/corruption.
  - `finalize_wave_files()` only closes audio files; non-audio file descriptors may remain open.
- **Study notes**: Confirm exact probe packet wire format and endian expectations from `probe_dma_frame.h`; review whether checksum spec intentionally truncates to 32-bit before 64-bit compare.

### `sources/multimedia/sof/tools/probes/probes_demux.h`
- **Purpose**: Public interface for the demux/parser module.
- **Important symbols**:
  - Opaque `struct dma_frame_parser`.
  - Lifecycle: `parser_init()`, `parser_free()`.
  - Behavior controls: `parser_log_to_stdout()`.
  - Dataflow API: `parser_fetch_free_buffer()`, `parser_parse_data()`.
  - Finalization: `finalize_wave_files()`.
- **Dependencies**: Standard integer/boolean/size types.
- **Integration role**: Decouples CLI/input handling (`probes_main.c`) from parsing internals.
- **Risks**:
  - API requires caller discipline: finalize is separate and only needed in file-output mode.
  - No explicit error enum/doc for negative return codes.
- **Study notes**: Useful boundary for unit tests by feeding synthetic byte streams via `fetch_free_buffer` + `parse_data`.

### `sources/multimedia/sof/tools/probes/probes_main.c`
- **Purpose**: CLI front-end that reads probe data from file or stdin and drives parser.
- **Important symbols/configuration**:
  - Options: `-p <file>` input file, `-l` log non-audio to stdout, `-h` help.
  - `parse_data()` loop: fetch parser free buffer, `fread`, then `parser_parse_data`.
  - Calls `finalize_wave_files()` only when not logging to stdout.
- **Dependencies**: `probes_demux.h`, stdio/stdlib/unistd/getopt.
- **Integration role**: User-facing executable flow; orchestrates parser lifecycle and I/O.
- **Risks**:
  - Parser object is never freed (`parser_free()` not called), causing leak on normal exit.
  - Input file open failure exits with status `0` instead of non-zero.
  - Return code from `parser_parse_data()` is not surfaced to process exit code.
  - No explicit close of `fd_in` when reading regular file.
- **Study notes**: Good place to harden operational behavior (exit codes, cleanup, stderr diagnostics) without touching parser logic.

### `sources/multimedia/sof/tools/probes/wave.h`
- **Purpose**: Defines RIFF/WAV header constants and C structs used when emitting `.wav` files.
- **Important symbols/configuration**:
  - Magic constants: `HEADER_RIFF`, `HEADER_WAVE`, `HEADER_FMT`, `HEADER_DATA`.
  - Structs: `riff_chunk`, `fmt_subchunk`, `data_subchunk`, `wave`.
- **Dependencies**: Assumes fixed-width integer types are available where included.
- **Integration role**: Shared schema between WAV initialization and final header patching in `probes_demux.c`.
- **Risks**:
  - No explicit struct packing/endianness handling; relies on host ABI layout matching expected on-disk WAV header format.
  - Header lacks direct include of `<stdint.h>`; depends on transitive includes from includers.
- **Study notes**: Verify `sizeof(struct wave)` and field offsets across target compilers/architectures; consider static assertions for layout stability.

