# Research: sources/base-system/gzip/sample/zread.c

Source group: `group-003301-4c394f90b4f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gzip/sample/add.c`
- **Purpose**: Reverse filter for `sub`; reconstructs original byte stream from delta-encoded data.
- **Important symbols/config**:
  - `MAGIC1='S'`, `MAGIC2=26`: stream signature written by `sub`.
  - `MAX_DIST=16384`: max interleave distance (`n`).
  - `a[MAX_DIST]`: ring buffer of prior bytes per interleave lane.
  - Header format: 2-byte magic + 2-byte little-endian `n`.
- **Dependencies**: `stdio.h`/`stdlib.h` for stream I/O and exit; expects `config.h` from gzip build environment.
- **Integration role**: Used after decompression (`gunzip | add`) to invert preprocessing done before compression (`sub | gzip`).
- **Risks/limitations**:
  - No write-error checks on `putchar` (silent failure on broken pipe/full disk).
  - Trusts stream header; rejects invalid `n` but does not protect against all malformed-stream behaviors.
  - Uses stdio byte I/O only; performance is simple but not optimized.
- **Study notes**:
  - Core inverse operation: `c = (a[i++] += delta) & 0xff`.
  - Ring index wraps at `n`; this is what supports interleaved data channels.

## `sources/base-system/gzip/sample/sub.c`
- **Purpose**: Precompression delta filter; outputs per-lane byte differences to improve gzip ratio on correlated data.
- **Important symbols/config**:
  - Same `MAGIC1/MAGIC2/MAX_DIST` contract as `add.c`.
  - CLI arg `n` = number of interleaved byte lanes; default `1`.
  - Writes little-endian `n` into output header so `add` is self-configuring.
  - Transform: output `(c - a[i]) & 0xff`, then store `a[i]=c`.
- **Dependencies**: `stdio.h`, `stdlib.h`, `config.h`; runtime use in shell pipelines with gzip.
- **Integration role**: Front-end transform in flow like `sub [n] | gzip`; paired strictly with `add` on decode path.
- **Risks/limitations**:
  - No error handling for `putchar` failures.
  - Legacy style (`int atoi();` declaration despite including `stdlib.h`) reflects old portability patterns.
  - `n` hard-capped to `16384`; unsuitable for wider record strides without code change.
- **Study notes**:
  - This is byte-wise predictive coding, not entropy coding.
  - Interleave mode approximates per-component differencing for multi-byte sample formats without endianness coupling.

## `sources/base-system/gzip/sample/zfile`
- **Purpose**: Wrapper around `file(1)` that detects gzexe-wrapped executables and inspects their decompressed first block.
- **Important symbols/config**:
  - `LC_ALL=C` forces predictable tool output/parsing.
  - Default `skip=18`; optionally overridden by second line in script (`skip=<num>`).
  - Uses `tail +$skip | gzip ...` to test/decompress embedded payload.
- **Dependencies**: POSIX shell + external tools: `sed`, `grep`, `tail`, `gzip`, `dd`, `file`, `basename`, `rm`.
- **Integration role**: Diagnostic helper in gzip sample utilities; identifies actual type of possibly gzexe-compressed program files.
- **Risks/limitations**:
  - Temporary file `/tmp/gz$$` is predictable (symlink/race risk).
  - Uses obsolete `tail +N` syntax on modern systems (`tail -n +N` is portable now).
  - `eval` on parsed file line is constrained by regex, but still a shell-eval surface.
- **Study notes**:
  - Clever heuristic: try decompression from computed offset; fallback to normal `file` if not gzip payload.
  - `dd count=1` limits bytes sent to `file`, reducing work.

## `sources/base-system/gzip/sample/zread.c`
- **Purpose**: Minimal example for reading gzip data via standard stdio by piping through external `gzip -dc`.
- **Important symbols/config**:
  - Builds shell command in `cmd[256]` starting with `"gzip -dc "`.
  - Reads first byte with `getc`, remainder with `fread`/`fwrite`.
  - Uses `popen(...,"r")`/`pclose` instead of zlib API.
- **Dependencies**: C stdio/stdlib + system `gzip` in `PATH`; also relies on shell semantics in `popen`.
- **Integration role**: Educational sample showing a quick compatibility approach when code expects `FILE*` APIs.
- **Risks/limitations**:
  - Command injection risk: raw filename appended into shell command.
  - Buffer handling bug risk: `strncat` length should reserve one byte (`-1`) for terminator.
  - Missing explicit `<string.h>` include in snippet for `strcpy/strncat/strlen`.
  - No random access (`fseek`) support, as noted in comment.
- **Study notes**:
  - Useful as a portability pattern, but production code should prefer direct zlib (`gzopen/gzread`) or safe exec without shell.

## `sources/base-system/gzip/sample/ztouch`
- **Purpose**: Restore file timestamps from gzip header mtime into filesystem metadata.
- **Important symbols/config**:
  - Reads first 8 bytes, unpacks as `("A2C2V")` → magic, method, flags, mtime.
  - Checks gzip magic `\037\213`; then `utime($time, $time, $file)`.
- **Dependencies**: Perl interpreter (`/usr/local/bin/perl`), filesystem `utime`.
- **Integration role**: Small maintenance utility for `.gz` artifacts whose meaningful timestamp is stored in header.
- **Risks/limitations**:
  - Legacy Perl style: 2-arg `open`, no error checks on `open`/`read`.
  - Only validates magic bytes; doesn’t validate full gzip header structure.
  - Reads only header prefix; assumes mtime is present/meaningful.
- **Study notes**:
  - Demonstrates gzip header layout use (`mtime` little-endian 32-bit).
  - Good candidate for modernization (`use strict`, 3-arg `open`, robust checks).

