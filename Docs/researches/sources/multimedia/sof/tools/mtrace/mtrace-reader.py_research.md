# Research: sources/multimedia/sof/tools/mtrace/mtrace-reader.py

Source group: `group-026149-88222e52318d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/mtrace/mtrace-reader.c`

### Purpose
Small C utility to stream SOF `mtrace` debugfs output to stdout, stripping the 4-byte per-read header used by the kernel interface.

### Important symbols / configuration
- `READ_BUFFER` (`16384`): max bytes read per syscall.
- `MTRACE_FILE` (`/sys/kernel/debug/sof/mtrace/core0`): hardcoded source path.
- `buffer[READ_BUFFER]`: global read buffer.
- Parse logic:
  - First 4 bytes cast to `uint32_t` as `header`.
  - `data_len = header`.
  - Payload emitted from `buffer + 4` with length `data_len`.
- Main loop is infinite (`while (1)`), treating `read()==0` as a non-terminal condition.

### Dependencies
- POSIX syscalls/APIs: `open`, `read`, `write`, `close`, `perror`.
- Headers: stdio/stdlib/fcntl/unistd/types/stat/stdint.
- Runtime dependency on SOF debugfs node being present and readable.

### Integration role
Acts as a low-level pipe adapter so downstream tools (shell pipelines, log processors) can consume plain trace payload bytes instead of the raw debugfs framing.

### Risks / caveats
- **Strict aliasing / alignment risk**: `header = *(uint32_t *)buffer;` may be unsafe on some architectures; `memcpy` would be safer.
- **Endianness assumption**: interprets header in host byte order; no explicit little-endian conversion.
- **No recovery on write failure**: exits immediately.
- **EOF busy-loop**: `read()==0` causes continuous loop; may spin if producer is inactive.
- `close(fd)` is unreachable in normal execution.

### Study notes
- This mirrors debugfs protocol expectations: each non-empty read returns `{u32 length, payload}`.
- Useful reference for minimal syscall-level interaction with SOF mtrace; good baseline for comparing behavior with the Python reader.

---

## FILE: `sources/multimedia/sof/tools/mtrace/mtrace-reader.py`

### Purpose
Python equivalent of the mtrace stream reader; removes 4-byte header from each debugfs read and writes payload to stdout, with optional chunk markers for debugging.

### Important symbols / configuration
- `READ_BUFFER = 16384`
- `MTRACE_FILE = "/sys/kernel/debug/sof/mtrace/core0"`
- CLI flag: `-m` / `--mark-chunks` to print per-chunk boundaries and sizes.
- Core flow:
  - `os.open(..., os.O_RDONLY)` and loop while `fd >= 0`.
  - `os.read(fd, READ_BUFFER)` unbuffered read.
  - Skip zero-length or too-short chunks (`<=4`).
  - `struct.unpack('I', read_bytes[0:4])` for payload length.
  - Write payload via `sys.stdout.buffer.write(data)` and flush.

### Dependencies
- Python stdlib only: `os`, `sys`, `struct`, `argparse`.
- Requires Linux debugfs SOF mtrace path.

### Integration role
Higher-level/portable scripting tool for the same stream adaptation job; `--mark-chunks` helps correlate consumer behavior with kernel read chunking during analysis.

### Risks / caveats
- **No length guard**: unlike C version, does not verify `data_len <= len(read_bytes)-4`; truncated payloads are silently sliced by Python.
- **Endianness / native-size assumption**: `struct.unpack('I', ...)` uses native byte order/alignment; explicit format (e.g., `<I`) would be clearer for protocol stability.
- **EOF busy-loop** on zero-length reads.
- No exception handling around open/read/write failures.

### Study notes
- Comment explicitly documents why buffered file APIs are avoided: protocol semantics depend on syscall-level reads.
- `--mark-chunks` is useful for debugging packetization effects in pipelines and for validating header/payload interpretation.

