# Research: sources/graphics/mesa/src/etnaviv/common/scripts/parse_huffman.py

Source group: `group-020901-21355afe51b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/etnaviv/common/scripts/parse_huffman.py`

**Purpose**
- Standalone analysis script to parse a hex-encoded coefficients blob from `stdin` and print a human-readable decode of headers, Huffman-like symbols, per-core kernel weights, biases, output offsets, and trailing 32-bit values.
- Intended for inspection/reverse-engineing workflows (prints extensively, no returned API).

**Important symbols / configuration**
- Global config/state:
- `VERSION = os.environ["VSIMULATOR_CONFIG"]` defaulting to `VIPPICO_V3_PID0X99`; toggles decode behavior.
- `weights_width = weights_height = 2`, `input_channels = 8`, `output_channels = 0`.
- `DEBUG` + `dbg()` for optional trace logging.
- `BitStream`:
- Bit-level reader over a mutable byte list (`read`, `read16`, `read32`, `read_bytes`, `reset`).
- `Code` + `ring_buffer` (`RING_BUFFER_SIZE = 6`):
- Sliding decode state for staged symbol/length/value extraction.
- Decode helpers:
- `get_symbol()`, `decode_one_char()`, `uint8()`, `align()`, `pop_int32()`.
- Main decode path:
- Parses header fields (`precode`, `bit16`, `fp16`, `version`, `run_length_table`, `symbol_map`, `avg_bias`, `stream_sizes`).
- For each nonzero `stream_size`, reads aligned core stream, repeatedly `read_pair()`, then interprets weights/bias/offset layout.
- Final loop prints extra 32-bit words for each accumulated output channel.

**Dependencies**
- Python stdlib only: `math`, `os`, `sys`.
- Input contract: `stdin` must be hex text (newlines allowed, stripped before parse).
- Behavior depends on external env var `VSIMULATOR_CONFIG`.

**Integration role**
- Lives under `common/scripts`, so it is tooling around etnaviv data formats rather than runtime driver logic.
- Useful for validating or inspecting encoded NN/weight blobs across hardware/version variants.

**Risks / caveats**
- Heavy mutable global state (`weights`, `total_read`, `output_channels`) makes reuse/testing fragile.
- Frequent `pop(0)` on Python lists (`BitStream`, `weights`) is O(n), potentially slow on large blobs.
- Minimal bounds/error handling: malformed/truncated data can raise exceptions/asserts.
- Name `bytes` shadows Python built-in.
- Decode logic is highly version- and magic-value-driven; easy to regress if formats evolve.
- `assertEqual()` exists but is unused in current flow.

**Study notes**
- Read `read_pair()` first: it encodes the 3-stage pipeline and run-length/symbol-map behavior.
- Track the three decode branches by `run_length_table_size` and `code.bit_len` (`0`, `7`, `8`, else).
- Version-specific semantic differences are concentrated in:
- zero-fill behavior for `bit_len == 0`,
- signed/unsigned remap for `VIP8000NANOSI_PLUS_PID0X9F`,
- bias/output-offset presence for `VIPPICO_V3_PID0X99`.

