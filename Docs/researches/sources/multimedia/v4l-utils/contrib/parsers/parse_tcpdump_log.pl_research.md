# Research: sources/multimedia/v4l-utils/contrib/parsers/parse_tcpdump_log.pl

Source group: `group-026252-f1412ff9b67a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/v4l-utils/contrib/parsers/parse-sniffusb2.pl`

- **Purpose**: Parses SniffUSB 2.0 text logs, pairs `URB ... going down` with `URB ... coming back`, and emits compact lines: `SetupPacket Direction TransferBufferMDL`.
- **Important symbols/config**:
  - Global `$urbhash` keyed by URB id with fields like `Function`, `Direction`, `SetupPacket`, `TransferBufferMDL`.
  - State vars: `$s1`/`$t1` (capture mode), `$tmp1` (hex accumulator), `$cururb`, `$printurb`.
  - Direction mapping: `USBD_TRANSFER_DIRECTION_IN` -> `<<<`, `..._OUT` -> `>>>`.
  - Only first CLI file is processed (`exit` after first `parsefile()`).
- **Dependencies**: Perl core (`strict`, `warnings`); `Data::Dumper` only for optional debug.
- **Integration role**: Normalizes SniffUSB capture format into the same “setup + direction + payload” style used by other parser helpers in `contrib/parsers`.
- **Risks**:
  - Single-file behavior may surprise batch workflows.
  - Regexes are tightly coupled to SniffUSB line formatting.
  - Unmatched URBs are only weakly handled (`warn` on missing match); partial state can linger until cleanup points.
- **Study notes**:
  - Good candidate for fixture-based tests with malformed URB ordering.
  - Compare emitted format with `parse-usbsnoop.php`/`parse_tcpdump_log.pl` for downstream compatibility.

### FILE: `sources/multimedia/v4l-utils/contrib/parsers/parse-usbsnoop.php`

- **Purpose**: “Quick hack” PHP CLI parser for usbsnoop logs; prints timing + control setup bytes + direction + transfer bytes.
- **Important symbols/config**:
  - Helpers: `removeNL()` and `removeZeros()` strip offsets/newlines from hex dump lines.
  - Main state: `$oldTime`, `$direction`, `$cmdV`/`$cmdVD`, `$URB`.
  - Handles `URB_FUNCTION_CONTROL_TRANSFER` and `URB_FUNCTION_VENDOR_DEVICE`.
  - Output format via `printf("%06d: %06d ms %06d ms ...")`.
- **Dependencies**: PHP CLI runtime; script uses short open tag `<?` (environment-dependent).
- **Integration role**: Converts verbose usbsnoop traces into compact transaction lines likely intended for manual analysis or replay preparation.
- **Risks**:
  - Loads full file into memory (`$arrayFile`) before parsing.
  - Parsing is position/index fragile (`explode(" ", ...)`, manual `$j` stepping, many implicit assumptions).
  - Uses many conditionally initialized vars; behavior depends on input ordering.
- **Study notes**:
  - Refactor target: stream parser with explicit state machine and strict tokenization.
  - Verify behavior on large logs and whitespace-variant dumps.

### FILE: `sources/multimedia/v4l-utils/contrib/parsers/parse_tcpdump_log.pl`

- **Purpose**: Main usbmon/tcpdump parser for USB traffic; supports offline pcap file/stdin and live capture (`--pcap`) and prints decoded URB transactions.
- **Important symbols/config**:
  - CLI options: `--pcap`, `--device`, `--usbdev`, `--list-devices`, `--frame_processor`, `--debug`, `--help`, `--man`.
  - Pcap reader core: `new`, `get_header`, `get_packet`, `packet`, `linktype` (adapted from `TcpDumpLog.pm`).
  - USB decoding path: `decode_frame()` unpacks `usb_header_mmapped`; `process_frame()` pairs request/response via `%pending`.
  - Request detection uses `Status == -115` (pending URB); matched response triggers `print_frame()` or external `frame_processor()`.
  - Enforces datalink `220` (`LINKTYPE_USB_LINUX_MMAPPED`).
- **Dependencies**:
  - Required: `Net::Pcap`.
  - Core Perl modules: `Getopt::Long`, `Pod::Usage`; `File::Find` imported but not used in shown code.
  - Runtime environment for live mode: kernel usbmon support and accessible device (`usbmon1` by default).
- **Integration role**: Most feature-complete parser in this directory; acts as canonical bridge from usbmon/libpcap captures to structured transaction output and optional programmable hooks.
- **Risks**:
  - Pending-match search is linear; heavy traffic can degrade performance.
  - Strictly tied to pcap (not pcapng) and linktype 220.
  - Assumes specific usbmon mmap header layout; format drift could break unpack logic.
  - Some error prints use `print` with printf-style placeholders, reducing diagnostic clarity.
- **Study notes**:
  - `--frame_processor` is key extension seam for custom analytics without reparsing text output.
  - Good candidate for tests around unmatched URBs, endian variants, and malformed frame headers.

### FILE: `sources/multimedia/v4l-utils/contrib/parsers/usbmon2usbsnoop.pl`

- **Purpose**: Converts text `usbmon` output into a usbsnoop-like format compatible with `usbreplay`.
- **Important symbols/config**:
  - `print_bytes($str)`: rewrites tokens by width (`8`, `4`, `2` hex chars), effectively byte-splitting/reordering fields.
  - Main loop reads `STDIN`, increments synthetic counter `$i`, pattern-matches 3 usbmon line shapes, prints formatted lines with fixed `OUT:` prefix and `<<<`/`>>>`.
  - In one branch it consumes an additional next line to fetch response data.
- **Dependencies**: Perl runtime only (no strict/warnings, no external modules).
- **Integration role**: Format adapter for replay workflows; bridges Linux usbmon textual dumps to usbsnoop-style logs expected by older tooling.
- **Risks**:
  - Regexes are brittle against usbmon format variations.
  - Synthetic timings (`1 ms`, counter-based total) are not real capture timings.
  - Extra-line consumption can desynchronize parsing on unexpected input.
  - Global vars and no strict mode increase maintenance/debug cost.
- **Study notes**:
  - Verify endian assumptions in `print_bytes()` against target replay consumer.
  - Add sample-based regression tests for each regex branch and malformed input handling.

