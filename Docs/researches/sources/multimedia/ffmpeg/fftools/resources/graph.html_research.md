# Research: sources/multimedia/ffmpeg/fftools/resources/graph.html

Source group: `group-023295-26eee4e9a44f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/fftools/resources/.gitignore`
- **Purpose**: Ignores generated resource artifacts for the `fftools/resources` pipeline.
- **Important patterns**: `*.html.c`, `*.css.c`, `*.html.gz`, `*.css.min`, `*.css.min.gz`.
- **Dependencies/Build coupling**: Matches outputs implied by the resources `Makefile` secondary targets (minified/compressed/generated C blobs).
- **Integration role**: Keeps generated embed/compression intermediates out of VCS while allowing source `graph.html`/`graph.css` to remain tracked.
- **Risks**: Broad globbing could hide accidental hand-edits if someone creates similarly named files manually.
- **Study notes**: Confirms resource embedding is file-transform based (HTML/CSS -> compressed/minified -> C object path).

### `sources/multimedia/ffmpeg/fftools/resources/Makefile`
- **Purpose**: Registers resource-related objects and cleanup behavior in FFmpeg’s build graph.
- **Important symbols/config**:
  - `OBJS-resman += fftools/resources/resman.o`
  - `RESOBJS += fftools/resources/graph.html.o fftools/resources/graph.css.o`
  - `$(RESOBJS): CCDEP =` and `CC_DEPFLAGS =` disable normal C dependency flags for generated resource objects.
  - `.SECONDARY` retains intermediates (`.gz`, `.c`, `.css.min`, etc.) from deletion by make.
  - `clean::` removes files via `$(CLEANSUFFIXES)` under `fftools/resources/`.
  - `vpath` enables locating `.html`/`.css` via `$(SRC_PATH)`.
- **Dependencies**: Relies on FFmpeg’s top-level make variables/rules (`RM`, `CLEANSUFFIXES`, object-generation macros).
- **Integration role**: Connects static web assets into compiled objects used by `resman.c`.
- **Risks**: Dependency tracking suppression can hide stale-generation problems if rules or inputs change unexpectedly.
- **Study notes**: This file is mostly registration glue; real transformation rules likely live in shared FFmpeg build logic.

### `sources/multimedia/ffmpeg/fftools/resources/graph.css`
- **Purpose**: Styles rendered FFmpeg execution graphs (Mermaid-generated SVG/HTML labels) for readability and semantic coloring.
- **Important symbols/config**:
  - CSS variables: `--ff-colvideo`, `--ff-colaudio`, `--ff-colsubtitle`, `--ff-coltext`.
  - Semantic classes for node types: `.ff-inputfile`, `.ff-outputfile`, `.ff-inputstream`, `.ff-outputstream`, `.ff-filter`, `.ff-decoder`, `.ff-encoder`, `.ff-filters`.
  - Type icon pseudo-elements via Unicode in `::before` (video/audio/subtitle/attachment/data).
  - Link coloring via `path.flowchart-link[id|='video'|'audio'|'subtitle']`.
- **Dependencies**: Assumes specific Mermaid DOM/class structure (`.cluster`, `.nodeLabel`, `foreignObject`, `path.flowchart-link`, etc.).
- **Integration role**: Provides domain-specific visual language for graph output embedded/served by resource manager.
- **Risks**:
  - Tight coupling to Mermaid-generated markup; upstream Mermaid DOM changes can break styling.
  - Uses `overflow: overlay`/heavy `!important`; cross-browser behavior may vary.
  - Unicode glyph rendering depends on font support.
- **Study notes**: Encodes many UI semantics in class names; useful map of expected graph node taxonomy.

### `sources/multimedia/ffmpeg/fftools/resources/graph.html`
- **Purpose**: HTML template for rendering an FFmpeg execution graph from Mermaid markup placeholder `__###__`.
- **Important symbols/config**:
  - Placeholder: `__###__` inside `<pre class="mermaid">` for later substitution.
  - JS imports from jsDelivr:
    - `vanilla-js-wheel-zoom@9.0.4`
    - `mermaid@11`
  - `mermaid.initialize({ startOnLoad: false })` and `mermaid.run(...postRenderCallback: initViewer)`.
  - `document.fonts.ready` gates rendering after fonts are ready.
- **Dependencies**: Runtime network access to CDN modules; Mermaid and wheel-zoom APIs.
- **Integration role**: Frontend shell for graph visualization; likely emitted/served by ffmpeg tooling using `resman` resources.
- **Risks**:
  - External CDN dependency (offline/failure/supply-chain constraints).
  - Potential CSP restrictions in locked-down environments.
  - Hardcoded logo URL to FFmpeg trac domain.
- **Study notes**: Template is self-contained except resource injection and remote JS; no local bundling.

### `sources/multimedia/ffmpeg/fftools/resources/resman.c`
- **Purpose**: Runtime resource manager returning embedded resource strings (CSS/HTML), with optional gzip decompression.
- **Important symbols/config**:
  - External embedded blobs: `ff_graph_html_data/len`, `ff_graph_css_data/len`.
  - `resource_definitions[]` maps `FFResourceId -> name + data + length`.
  - Global context: `ResourceManagerContext` with `AVDictionary *resource_dic`.
  - Thread safety: static `AVMutex mutex`; lock around dictionary access.
  - `ff_resman_get_string()` lazy-loads/caches resource by name.
  - `CONFIG_RESOURCE_COMPRESSION` branch: `decompress_gzip()` using zlib `inflateInit2(15+16)`.
  - `ff_resman_uninit()` frees cached dictionary.
- **Dependencies**:
  - FFmpeg libavutil APIs (`av_dict_*`, `av_mallocz`, `av_log`, `av_assert1`, mutex helpers).
  - Optional `zlib` when compression is enabled.
- **Integration role**: Bridge between build-time embedded artifacts and runtime consumers that need textual HTML/CSS.
- **Risks**:
  - `decompress_gzip()` uses single fixed-size chunk (`65534`) and warns if full; no loop growth, so larger resources may truncate.
  - Return codes in error path are zlib-flavored, mixed with FFmpeg-style errors; caller expectations must match.
  - `ff_resman_get_string()` returns internal dictionary pointer; lifetime tied to global context/uninit.
- **Study notes**: Caching is name-keyed and process-global; resource count currently small and fixed.

### `sources/multimedia/ffmpeg/fftools/resources/resman.h`
- **Purpose**: Public interface/types for resource lookup in `fftools/resources`.
- **Important symbols/config**:
  - `FFResourceId` enum: `FF_RESOURCE_GRAPH_CSS`, `FF_RESOURCE_GRAPH_HTML`.
  - `FFResourceDefinition` struct: id, name, `data`, `data_len`.
  - APIs: `ff_resman_get_string(FFResourceId)`, `ff_resman_uninit(void)`.
- **Dependencies**: Pulls in FFmpeg headers (`config.h`, `fftools/ffmpeg.h`, `libavutil/*`, `fftools/textformat/avtextformat.h`), though not all appear directly needed by declarations here.
- **Integration role**: Contract consumed by other `fftools` modules to fetch embedded resource text by ID.
- **Risks**:
  - `char *` return type implies mutability, but data should be treated read-only by callers.
  - Header include breadth may increase compile coupling.
- **Study notes**: Enum-backed lookup keeps callsites stable even if filenames/packing implementation change later.

