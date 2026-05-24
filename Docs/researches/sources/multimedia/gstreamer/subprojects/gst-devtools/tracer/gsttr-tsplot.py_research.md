# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/tracer/gsttr-tsplot.py

Source group: `group-023752-9c2e5eaf3766`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/tracer/Makefile`
- **Purpose**: Minimal automation for tracer test data generation and Python test execution.
- **Important symbols/config**:
  - `TEST_DATA = logs/trace.latency.log`
  - `logs/trace.latency.log` target runs `gst-launch-1.0` with `GST_TRACERS=latency` and `GST_DEBUG="GST_TRACER:7"`, writing tracer output to `GST_DEBUG_FILE`.
  - `check` depends on test data, then runs `python3 -m unittest discover tracer "*_test.py"`.
- **Dependencies**: `gst-launch-1.0`, GStreamer tracer plugins, Python 3 unittest, writable `logs/`.
- **Integration role**: Provides repeatable fixture log and a test entrypoint for tracer parsing/analyzer code under `tracer/`.
- **Risks**:
  - Uses `autoaudiosink`; audio backend/device issues can make CI/non-desktop runs flaky.
  - Hardcoded runtime behavior (`num-buffers=10`) may under-cover timing edge cases.
- **Study notes**: For headless reliability, consider a sink less dependent on system audio output.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/tracer/README`
- **Purpose**: Design notes and roadmap for Python-based tracer log analysis framework.
- **Important symbols/config**:
  - Analyzer extension points: `handle_tracer_class(self, entry)` and `handle_tracer_entry(self, entry)`.
  - `AnalysisRunner` composes analyzers and iterates logs; supports replay/non-streaming workflows.
  - Proposed future model: `apply_tracer_entry()` / `revert_tracer_entry()` with snapshots for time navigation.
- **Dependencies**: Assumes parsed tracer records from internal `Parser`/`Structure` components and GStreamer tracer log format.
- **Integration role**: Architectural guidance for tools like latency stats, CPU load stats, sequence chart generation, and a “top”-style combined view.
- **Risks**:
  - Object identity ambiguity (name/address reuse) is explicitly unresolved.
  - Log tracer format consistency and pre/post matching are called out as problematic.
  - Several TODO/FIXME items indicate evolving semantics and possible downstream analyzer fragility.
- **Study notes**: Treat README as intent + open issues, not stable contract; verify behaviors against current parser/analyzer code.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/tracer/gsttr-stats.py`
- **Purpose**: CLI analyzer that aggregates numeric tracer fields by scope and prints min/avg/max-like statistics.
- **Important symbols/config**:
  - `Stats(Analyzer)` parses `.class` records in `handle_tracer_class` to discover scope/value fields.
  - `_SCOPE_RELATED_TO` maps old/new enum serializations to normalized scope labels (`Pad`, `Element`, `Thread`, `Process`).
  - `_NUMERIC_TYPES` gates aggregation to integer-like types with declared `min`/`max`.
  - `handle_tracer_entry` ignores function-style events (`Parser.F_FUNCTION`) and filters by `-c/--class` glob.
  - Aggregation key pattern: `<ScopeType>:<scope-id>` + `<entry>/<field>`.
  - `_FLAGS_AGGREGATED` fields are treated specially (no averaging; first/last semantics).
  - `ListClasses(Analyzer)` supports `-l/--list-classes`.
  - Time-like fields are formatted via `format_ts`; detected by suffix heuristics in `is_time_field`.
- **Dependencies**: `tracer.analysis_runner.AnalysisRunner`, `tracer.analyzer.Analyzer`, `tracer.parser.Parser`, `tracer.structure.Structure`, plus stdlib (`argparse`, `fnmatch`, `logging`).
- **Integration role**: Main textual stats reporting tool over generated tracer logs; likely used both interactively and in troubleshooting/perf workflows.
- **Risks**:
  - Scope mapping uses direct dict lookup; unknown `related-to` values can raise `KeyError`.
  - Time-field detection is heuristic and may misclassify units/fields.
  - Parsing failures are warning-only and skipped, potentially hiding data quality issues.
  - Mixed old/new tracer schema changes can affect field presence and `have-<field>` optionality logic.
- **Study notes**: Good reference for class-schema-driven aggregation pattern in this tracer framework.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/tracer/gsttr-tsplot.py`
- **Purpose**: CLI analyzer that emits per-pad timing/event plots as PNG via gnuplot.
- **Important symbols/config**:
  - `TsPlot(Analyzer)` handles classes in `_HANDLED_CLASSES = ('buffer', 'event', 'new-pad', 'new-element')`.
  - Tracks element/pad metadata from `new-element` and `new-pad`; logs per-pad `.dat` series for buffers/events.
  - Buffer stream includes clock ts, PTS, inter-buffer delta (`dcts`), duration; inserts blank lines on DISCONT flag (`_GST_BUFFER_FLAG_DISCONT`).
  - Event stream aggregates consecutive identical event names into vector/label entries to reduce plot clutter.
  - Plot rendering uses `_PLOT_SCRIPT_HEAD` + `_PLOT_SCRIPT_BODY` templates piped to `gnuplot`.
  - CLI flags: `-g/--ghost-pads`, `-s/--size WxH`, input log, output dir.
- **Dependencies**: Same tracer framework modules as above; external `gnuplot`; stdlib `os`, `subprocess`, `string.Template`.
- **Integration role**: Visual diagnostic tool complementary to numeric stats; helps detect stalls/gaps/timing anomalies on pad-level flows.
- **Risks**:
  - Relies on `gnuplot` availability and successful subprocess execution; return code is not checked.
  - File names include pad/element names directly; unusual characters could break path/script handling.
  - Assumes presence of `self.ev_ypos[ix]` for each buffered pad when generating plots; pads with buffers but no events may cause lookup issues.
  - Temporary data cleanup assumes files exist and are unlinkable.
- **Study notes**: Event compaction and per-pad decomposition are the key implementation ideas; TODO notes acknowledge plotting limitations for dense event types.

