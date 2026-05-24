# Research: sources/multimedia/libcamera/src/apps/common/stream_options.cpp

Source group: `group-025383-68c380f56b28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/apps/common/dng_writer.cpp`
- **Purpose**: Implements `DNGWriter::write()` to export captured RAW buffers as DNG/TIFF with three directories: thumbnail IFD0, RAW SubIFD, and EXIF IFD.
- **Important symbols/config**:
  - `FormatInfo` + `formatInfo` map: central per-`PixelFormat` registry (`bitsPerSample`, CFA pattern, RAW packer, thumbnail generator).
  - Multiple packers (`packScanlineRaw10`, `...CSI2P`, `...IPU3`) normalize sensor/transport packing into DNG scanlines.
  - `Matrix3d`: local 3x3 math helper for WB/CCM color metadata (`COLORMATRIX1`, `ASSHOTNEUTRAL`).
  - TIFF tags set include DNG versioning, CFA tags, black/white levels, EXIF timestamp/ISO/exposure.
- **Dependencies**:
  - External: `libtiff` APIs (`TIFFSetField`, `TIFFWriteScanline`, directory APIs), endian helpers (`le16toh`).
  - Internal/libcamera: `formats::*`, `controls::*` metadata (`ColourGains`, `ColourCorrectionMatrix`, `SensorBlackLevels`, `AnalogueGain`, `ExposureTime`), camera properties (`properties::Model`).
- **Integration role**: RAW output backend used by app tooling (`qcam` software tag) when TIFF is available; bridges libcamera frame/metadata to broadly consumable DNG.
- **Risks / edge cases**:
  - No explicit guard for zero/near-zero determinant beyond threshold checks; bad metadata can still degrade color.
  - Uses `localtime()` without timezone EXIF offset tags (explicit TODO).
  - Thumbnail generation is simplistic grayscale averaging; color preview fidelity is intentionally low.
  - Error path returns `-EINVAL`/`-EIO`-style negatives but mostly collapses failures to generic codes.
  - Contains compatibility workaround for libtiff 4.5.1 CFA field regression; future API shifts may affect this.
- **Study notes**:
  - Read `formatInfo` first; it explains supported RAW layouts and conversion strategy.
  - Follow write order: IFD0 thumbnail -> RAW SubIFD -> EXIF -> backpatch offsets.
  - Black-level remap logic is key for CFA-order correctness.

### FILE: `sources/multimedia/libcamera/src/apps/common/dng_writer.h`
- **Purpose**: Declares `DNGWriter` interface (`static write(...)`) for DNG export.
- **Important symbols/config**:
  - Entire declaration gated by `#ifdef HAVE_TIFF`.
  - Write API takes `Camera`, `StreamConfiguration`, metadata `ControlList`, optional `FrameBuffer*`, and raw `data`.
- **Dependencies**: libcamera camera/controls/framebuffer/stream headers.
- **Integration role**: Optional compile-time feature endpoint consumed by apps that want DNG output.
- **Risks**: If callers don’t also gate usage on `HAVE_TIFF`, link/compile mismatches can occur.
- **Study notes**: Presence of unused `FrameBuffer *buffer` parameter in impl suggests API kept flexible for future metadata/plane needs.

### FILE: `sources/multimedia/libcamera/src/apps/common/event_loop.cpp`
- **Purpose**: Implements a thin libevent-based loop with deferred-call queue, fd watchers, and periodic timers.
- **Important symbols/config**:
  - Singleton-ish static `EventLoop::instance_`.
  - `callsTrigger_` persistent event drains `calls_` deque under mutex via `callLater()`.
  - `addFdEvent()` and `addTimerEvent()` create persistent `Event` objects storing callbacks.
- **Dependencies**: libevent2 (`event_base_*`, `event_new/add/free`, `evthread_use_pthreads`, global shutdown), STL threading primitives.
- **Integration role**: Shared async/event primitive for app components needing non-blocking callbacks.
- **Risks / edge cases**:
  - `addFdEvent`/`addTimerEvent` failure paths leak newly created `event_` if `event_add` fails (unique_ptr dropped without freeing `event_` unless destructor runs with initialized ownership; here it does run, so mostly safe, but flow should be reviewed).
  - Singleton is assert-enforced, not runtime-safe for multi-instance production use.
  - `Event` destructor unconditionally `event_del(event_)`; assumes non-null valid event.
- **Study notes**: Behavior is intentionally minimal; no API for removing a specific event, only lifetime cleanup at loop destruction.

### FILE: `sources/multimedia/libcamera/src/apps/common/event_loop.h`
- **Purpose**: Declares `EventLoop` API and nested `Event` holder.
- **Important symbols/config**:
  - `EventType { Read, Write }` bitmask.
  - `callLater`, `addFdEvent`, `addTimerEvent`, `exec`, `exit`.
  - `LIBCAMERA_DISABLE_COPY_AND_MOVE` used for loop and event objects.
- **Dependencies**: libevent forward types, `libcamera/base/class.h`, STL containers/mutex/function.
- **Integration role**: Public interface boundary for common app loop facilities.
- **Risks**: API does not expose cancellation/removal handles; users must design around whole-loop lifetime.
- **Study notes**: `callsTrigger_` being an event object rather than condition variable implies callbacks always run on event thread context.

### FILE: `sources/multimedia/libcamera/src/apps/common/image.cpp`
- **Purpose**: Maps `FrameBuffer` DMABUF planes into process memory and exposes per-plane spans.
- **Important symbols/config**:
  - `Image::fromFrameBuffer(buffer, MapMode)` builds map permissions (`PROT_READ/WRITE`) from flags.
  - Deduplicates mmap by fd (`mappedBuffers`) for multi-plane shared fd layouts.
  - Bounds checks each plane (`offset + length <= dmabufLength`) before mapping.
- **Dependencies**: POSIX APIs (`lseek`, `mmap`, `munmap`), libcamera `FrameBuffer`, `Span`.
- **Integration role**: Utility adapter used by app code that needs direct pixel access without handling mmap bookkeeping.
- **Risks / edge cases**:
  - `lseek(fd, 0, SEEK_END)` errors are not explicitly checked (negative cast to `size_t` risk).
  - Early return on mmap failure after previous mappings leaves cleanup to destructor only if object survives; here returning `nullptr` before handing ownership may leak mapped regions unless all maps already stored in `image->maps_` (they are).
- **Study notes**: Shared-fd mapping optimization is important for multi-planar formats where planes are slices of one dmabuf.

### FILE: `sources/multimedia/libcamera/src/apps/common/image.h`
- **Purpose**: Declares `Image` RAII wrapper for mapped multi-planar frame data.
- **Important symbols/config**:
  - `MapMode` flag enum (`ReadOnly`, `WriteOnly`, `ReadWrite`) with enabled bitwise operators.
  - Accessors: `numPlanes()`, mutable/const `data(plane)`.
- **Dependencies**: libcamera `Span`, `Flags`, `FrameBuffer`, copy-disable macro.
- **Integration role**: Common typed handle around raw mapped memory for other app utilities/writers.
- **Risks**: Bounds rely on `assert` in `data()`; release builds won’t guard invalid plane index.
- **Study notes**: Copy disabled to avoid double-unmap; ownership is strictly unique.

### FILE: `sources/multimedia/libcamera/src/apps/common/meson.build`
- **Purpose**: Build definition for `apps` static library in common app layer.
- **Important symbols/config**:
  - Base sources: `image.cpp`, `options.cpp`, `ppm_writer.cpp`, `stream_options.cpp`.
  - Conditional sources/features:
    - `event_loop.cpp` only if `libevent.found()`.
    - `dng_writer.cpp` + `-DHAVE_TIFF` only if `libtiff.found()`.
- **Dependencies**: `libcamera_public`; optional `libevent`, `libtiff`.
- **Integration role**: Central composition point controlling which common facilities are compiled.
- **Risks**: Feature-dependent APIs (`DNGWriter`) require downstream code to respect compile-time guards.
- **Study notes**: Good file to inspect first when tracing why symbols are/aren’t available in a given build.

### FILE: `sources/multimedia/libcamera/src/apps/common/options.cpp`
- **Purpose**: Implements reusable CLI parsing stack: generic typed value container, key-value parser, and getopt-based full option parser.
- **Important symbols/config**:
  - Internal `Option` struct defines schema (type, arg mode, help, array, parent-child relations).
  - `OptionsBase<T>` stores parsed values and type conversion pipeline (`parseValue`).
  - `KeyValueParser`: parses comma-separated `key=value` lists, with option schema validation.
  - `OptionValue`: tagged container (`None/Integer/String/KeyValue/Array`) plus child option tree.
  - `OptionsParser`: builds short/long option tables for `getopt_long`, supports contextual child options.
- **Dependencies**: libc `getopt_long`, STL maps/lists/vectors/tuples, console I/O.
- **Integration role**: Shared argument parsing foundation for libcamera app binaries; stream options build atop this.
- **Risks / edge cases**:
  - Heavy reliance on runtime assertions for type-safe reads (`toKeyValues`, `toArray`).
  - `strtoul` to unsigned int then stored as `int` in `OptionValue(int)` can truncate/overflow on large input.
  - Child-option context logic is nontrivial; errors are reported but callers must check `valid()`.
- **Study notes**:
  - Parent/child semantics are the distinctive feature; study `childOption()` recursion carefully.
  - Usage formatting logic auto-indents multiline help and nested contexts.

### FILE: `sources/multimedia/libcamera/src/apps/common/options.h`
- **Purpose**: Public declarations for the options framework implemented in `options.cpp`.
- **Important symbols/config**:
  - Enums: `OptionArgument`, `OptionType`.
  - Templates/classes: `OptionsBase<T>`, `KeyValueParser`, `OptionsParser`, `OptionValue`.
  - `OptionsParser::addOption` overload supports either primitive typed options or `KeyValueParser`-backed options.
- **Dependencies**: STL containers/tuple/string; forward-declared internal `Option`.
- **Integration role**: Core reusable API surface for all app-level option parsing.
- **Risks**: Forward declaration of `Option` with container members elsewhere means tight coupling to cpp internals; ABI changes need care.
- **Study notes**: `OptionsBase` validity contract (`valid_`) is central; consumers should always verify before using values.

### FILE: `sources/multimedia/libcamera/src/apps/common/ppm_writer.cpp`
- **Purpose**: Writes RGB-like frame data into binary PPM (`P6`) files.
- **Important symbols/config**:
  - `FormatTransformation` map translates supported `PixelFormat` layouts into RGB byte positions.
  - Supports grayscale `R8` and many packed RGB/BGR/ARGB/XRGB variants.
  - Converts per row using `config.stride`; bypasses transform when source is already `BGR888`.
- **Dependencies**: C++ file streams, libcamera formats/pixel format, errno-style return codes.
- **Integration role**: Lightweight debug/export path for non-RAW streams.
- **Risks / edge cases**:
  - No buffer-size validation against `config.size.height * stride`; assumes caller-provided `Span` is large enough.
  - `R8` becomes replicated single-channel RGB output (implicit grayscale semantics).
- **Study notes**: Mapping table is the extension point for additional packed RGB formats.

### FILE: `sources/multimedia/libcamera/src/apps/common/ppm_writer.h`
- **Purpose**: Declares `PPMWriter::write()` utility.
- **Important symbols/config**: Static method taking filename, `StreamConfiguration`, and byte `Span`.
- **Dependencies**: libcamera stream/span headers.
- **Integration role**: Public boundary for simple RGB dump functionality.
- **Risks**: API lacks explicit pixel data size parameter beyond span itself and doesn’t encode format constraints in signature.
- **Study notes**: Behavior details (supported formats, transform rules) are entirely in cpp.

### FILE: `sources/multimedia/libcamera/src/apps/common/stream_options.cpp`
- **Purpose**: Implements stream-specific key-value options parsing and application to camera stream configuration.
- **Important symbols/config**:
  - Constructor registers keys: `role`, `width`, `height`, `pixelformat`, `colorspace`.
  - `parse()` extends base parser with role validation.
  - `roles()` extracts ordered `StreamRole` list from array option values.
  - `updateConfiguration()` mutates each `StreamConfiguration` by parsed per-stream fields.
  - `parseRole()` maps text (`viewfinder|video|still|raw`) to enum.
- **Dependencies**: `KeyValueParser`/`OptionValue`, libcamera `CameraConfiguration`, `PixelFormat::fromString`, `ColorSpace::fromString`.
- **Integration role**: Bridge between CLI stream argument syntax and libcamera config objects.
- **Risks / edge cases**:
  - Unknown `pixelformat`/`colorspace` strings are passed to libcamera conversion helpers without local validation/error reporting.
  - Partial dimension specification ignored unless both width and height are present.
  - Invalid roles in `roles()` default to `Viewfinder` (lenient behavior may hide input mistakes).
- **Study notes**: `updateConfiguration` enforces stream count match strictly, tying CLI entries 1:1 with configuration entries.

### FILE: `sources/multimedia/libcamera/src/apps/common/stream_options.h`
- **Purpose**: Declares `StreamKeyValueParser` specialization for stream option grammar.
- **Important symbols/config**:
  - Overrides `parse()`.
  - Static helpers: `roles(...)`, `updateConfiguration(...)`.
  - Private role parser returning `std::optional<StreamRole>`.
- **Dependencies**: libcamera camera types, common `options.h`.
- **Integration role**: Small typed façade used by app CLIs to parse repeated `stream=key=value,...` style options.
- **Risks**: Public static helpers assume `OptionValue` type/layout validity (array of key-value entries).
- **Study notes**: Design keeps syntax parsing and configuration mutation in one utility, simplifying caller code but coupling it to option schema.

