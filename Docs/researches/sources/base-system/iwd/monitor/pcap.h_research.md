# Research: sources/base-system/iwd/monitor/pcap.h

Source group: `group-003456-6049b653563f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/monitor/pcap.c`

**Purpose**
- Implements a minimal PCAP reader/writer used by iwd monitor code for packet capture persistence and replay.
- Handles global PCAP header parsing/creation, per-packet record I/O, and basic file size/accounting.

**Important Symbols / Behavior**
- `struct pcap_hdr` and `struct pcap_pkt` are packed on-disk layout structs matching classic PCAP format.
- `struct pcap` runtime state: `fd`, `closed`, `type` (link-layer/network field), `snaplen`, `size`.
- `pcap_open()`:
  - Opens read-only.
  - Validates exact header size, magic `0xa1b2c3d4`, version `2.4`.
  - Stores `snaplen` and `network` from file header.
- `pcap_create()`:
  - Opens/truncates writable file.
  - Emits header with magic/version, `snaplen=0xffff`, `network=0x71` (Linux cooked capture / SLL).
- `pcap_read()`:
  - Reads one packet record header then payload (possibly truncated to caller buffer).
  - Returns truncated read length via `len`, full captured length via `real_len`.
  - Seeks forward if caller buffer is smaller than `incl_len`.
- `pcap_write()`:
  - Builds packet header from optional `timeval`.
  - Writes `[pcap_pkt][phdr][data]` in one `writev`.
  - Tracks cumulative written bytes in `pcap->size`.

**Dependencies**
- POSIX I/O (`open/read/write/writev/lseek/close`), file flags/modes, `iovec`, `timeval`.
- ELL allocator helpers (`l_new`, `l_free`).
- Public API contract from `monitor/pcap.h`.

**Integration Role**
- Serves as low-level persistence layer beneath monitor/capture components that need to store or replay packet streams in PCAP-compatible files.
- Exposes opaque handle and C API for consumers without exposing on-disk layout details.

**Risks / Edge Cases**
- Endianness is fixed to one magic/version interpretation; no handling of swapped magic or nanosecond-PCAP variants.
- `pcap_read()` treats short payload reads as success and may return fewer bytes than `toread` without explicit failure.
- No bounds check for `plen + size` overflow when forming `incl_len/orig_len`.
- `closed` flips true on many I/O failures, but `pcap_close()` does not use it; purely operational guard for read/write paths.
- Error reporting mixes `perror`/`fprintf` to stderr (library-style callers may want structured error signaling).

**Study Notes**
- Good example of “small C serialization layer” with opaque handle pattern.
- Compare with pcap-ng support expectations if broader capture compatibility is needed.
- Track how monitor code composes `phdr` and `data` to understand packet framing expectations.

---

## FILE: `sources/base-system/iwd/monitor/pcap.h`

**Purpose**
- Declares the public interface for the local PCAP helper module and link-type constants used by callers.

**Important Symbols / Configuration**
- Type constants:
  - `PCAP_TYPE_INVALID = 0`
  - `PCAP_TYPE_LINUX_SLL = 113`
  - `PCAP_TYPE_NETLINK = 253`
- Opaque type: `struct pcap;`
- Lifecycle API: `pcap_open`, `pcap_create`, `pcap_close`.
- Metadata getters: `pcap_get_type`, `pcap_get_snaplen`, `pcap_get_size`.
- Record I/O API: `pcap_read`, `pcap_write`.

**Dependencies**
- Standard types: `<stdint.h>`, `<stdbool.h>`, `<sys/time.h>`.

**Integration Role**
- Provides monitor subsystem with a small, stable abstraction over PCAP file handling.
- Keeps implementation details private while exposing enough metadata for caller-side decode logic.

**Risks / Notes**
- API is intentionally minimal: no explicit error codes, no random access helpers, no format variant selection.
- Caller must manage buffer sizing and interpret possible truncation via `len` vs `real_len`.

**Study Notes**
- Review all callers of `pcap_read`/`pcap_write` to confirm they handle truncation and type checks correctly.
- Constants suggest module is primarily used for Linux SLL and netlink capture workflows.

