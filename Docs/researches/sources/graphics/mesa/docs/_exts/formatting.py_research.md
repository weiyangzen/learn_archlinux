# Research: sources/graphics/mesa/docs/_exts/formatting.py

Source group: `group-020585-a3950fe457df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/docs/_exts/bootstrap.py`

- **Purpose**: Sphinx HTML translator customization for Mesa docs, aligned to Bootstrap-style output (admonitions, table classes, heading accessibility).
- **Important symbols/config**:
  - `BootstrapHTML5TranslatorMixin`: overrides rendering behavior.
  - `__init__`: forces `self.settings.table_style = "table"` (baseline CSS class).
  - `starttag(...)`: injects `ARIA-LEVEL="2"` for heading-role tags missing it.
  - `visit_admonition(...)` / `depart_admonition(...)`: maps admonition types to Bootstrap alert classes and emits heading label block.
  - `visit_table(...)`: composes table classes, handles autosummary tables, `width`, and `align`.
  - `setup_translators(app)`: on `builder-inited`, wraps builder translator(s) with this mixin via `types.new_class`.
  - `setup(app)`: registers the builder hook.
- **Dependencies**:
  - `sphinx.ext.autosummary.autosummary_table`
  - `sphinx.locale.admonitionlabels`
  - runtime translator classes from Sphinx app/builder
- **Integration role**: Presentation-layer extension; affects final HTML rendering only, not doc semantic content.
- **Risks**:
  - Admonition class lookup indexes by `name`; unknown admonition names can raise `KeyError`.
  - Translator wrapping logic depends on Sphinx internals (`app.registry.translators`, default translator class behavior).
  - Forces one `table_style`; may override user/theme expectations.
- **Study notes**:
  - This is mixin-based monkey-patching at init time; useful pattern for global HTML behavior changes without replacing full translator implementations.

---

### `sources/graphics/mesa/docs/_exts/depfile.py`

- **Purpose**: Emit a simple dependency file listing docs used in a Sphinx build.
- **Important symbols/config**:
  - `setup(app)`:
    - adds config value `depfile` (default `None`, scope `'env'`)
    - hooks `env-updated` → `create_depfile`
  - `create_depfile(app, env)`:
    - no-op unless `app.config.depfile` is set
    - writes lines: `"{app.outdir}: {source_doc_path}\n"` for each `env.found_docs`
- **Dependencies**:
  - Sphinx app config/event system
  - `env.found_docs` and `env.doc2path`
- **Integration role**: Build-system bridge; provides make-like dependency information external tooling can consume.
- **Risks**:
  - Overwrites target file unconditionally.
  - Output format is very minimal (repeated same target `app.outdir` for each source); may not match all build tool expectations.
- **Study notes**:
  - Extension is intentionally tiny and event-driven; good reference for adding build side-effects via Sphinx hooks.

---

### `sources/graphics/mesa/docs/_exts/formatting.py`

- **Purpose**: Adds Mesa/Gallium-specific doc formatting primitives (custom object type + external link roles).
- **Important symbols/config**:
  - `parse_opcode(env, sig, signode)`:
    - parses `"opcode - description"` signatures
    - renders uppercase opcode as `desc_name`, description as `desc_annotation`
    - returns opcode key
  - `ext_role(...)`:
    - parses role text with optional explicit title
    - builds URL for:
      - Vulkan refpages when prefix is `VK`
      - OpenGL extension text when prefix is `GL`
    - raises on unexpected API prefix
  - `vkfeat_role(...)`:
    - links feature names to Vulkan spec features anchor
  - `setup(app)`:
    - registers object type `"opcode"` and roles `'ext'`, `'vk-feat'`
- **Dependencies**:
  - `sphinx.addnodes`, `sphinx.util.nodes.split_explicit_title`
  - `docutils.nodes`, `docutils.utils`
- **Integration role**: Authoring ergonomics for docs writers; standardizes opcode entries and Khronos-related references.
- **Risks**:
  - `ext_role` assumes expected underscore-separated token shape for `GL_*`; malformed values can fail (index errors / generic exception).
  - Uses generic `Exception` for unexpected API instead of a docutils reporter path.
- **Study notes**:
  - Good example of lightweight custom roles that map domain-specific shorthand to canonical external URLs.

---

### `sources/graphics/mesa/docs/_exts/nir.py`

- **Purpose**: Defines a custom Sphinx domain (`nir`) and directive to auto-generate NIR ALU opcode documentation from compiler metadata.
- **Important symbols/config**:
  - Path setup:
    - computes `NIR_PATH = .../src/compiler/nir`
    - `sys.path.append(NIR_PATH)` then imports `nir_opcodes`
  - `OP_DESC_TEMPLATE` (Mako):
    - renders per-op properties, description, const-folding code block, builder function signature
  - `parse_rst(state, parent, rst)`: nested-parses generated RST into nodes.
  - `nir_alu_type_name(t, s)`: formats typed vector sizes (`type[size]` or `type[N]`).
  - `build_alu_op_desc(...)`:
    - creates `desc` node for each opcode
    - builds signature (name, parameters, return)
    - registers cross-ref id via domain `add_alu_op_ref`
    - injects rendered template content
  - `NIRALUOpcodesDirective.run()`: emits descriptions for all `nir_opcodes.opcodes.values()`.
  - `NIRDomain`:
    - `name='nir'`
    - role `'alu-op'` (xref)
    - directive `'alu-opcodes'`
    - `initial_data['alu-op-refs']`
    - `resolve_xref(...)` maps `:nir:alu-op:` targets to generated anchors
  - `setup(app)`: `app.add_domain(NIRDomain)`
- **Dependencies**:
  - Sphinx domain/directive/xref APIs
  - docutils node machinery
  - Mako template engine
  - Mesa compiler-side Python module `nir_opcodes`
- **Integration role**: Tight docs-code integration; keeps opcode docs synchronized with actual NIR opcode definitions and metadata.
- **Risks**:
  - Runtime dependency on local source layout and `sys.path` mutation; brittle if tree moves.
  - `zip(range(100), op.input_types, op.input_sizes)` silently truncates to shortest iterable and hardcodes max index source; unusual/implicit constraint.
  - Cross-ref storage is a list; duplicates are possible if rebuilt/merged in certain workflows.
  - Template assumes `op.const_expr` and other fields are present and renderable.
- **Study notes**:
  - This is a strong pattern for generated reference docs: extract structured compiler metadata, convert to Sphinx nodes, and provide first-class cross-references via a custom domain.

