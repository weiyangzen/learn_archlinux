# Group Research Trace: group-000647-f29ef8a5f30a

## Scope summary
This group covers Bash documentation/license artifacts under `sources/base-system/bash/doc`, including:
- GFDL canonical/source forms (`fdl.texi`, `fdl.txt`)
- Restricted shell manpage source and renderings (`rbash.1`, `rbash.0`, `rbash.pdf`)
- HTML post-processing helper (`htmlpost.sh`)
- Builtins reference PDF (`builtins.pdf`)

## Cross-file integration notes
- Documentation is multi-format by design: editable source (Texinfo/roff), plain-text/preformatted outputs, and PDF artifacts.
- `rbash.1` delegates content through `.so bash.1`; `rbash.0` and `rbash.pdf` are downstream renderings.
- `fdl.texi` appears to be canonical for license text; `fdl.txt` is distribution-friendly output.
- `htmlpost.sh` is a legacy/targeted post-filter for HTML manpage conversion.

## Group-level risks
- Source/generated artifact drift (especially binary PDFs and preformatted man output).
- Legacy URI/browser assumptions in `htmlpost.sh`.
- Operational misinterpretation of `rbash` as strong isolation.

## Per-file research docs written
- `Docs/researches/sources/base-system/bash/doc/builtins.pdf_research.md`
- `Docs/researches/sources/base-system/bash/doc/fdl.texi_research.md`
- `Docs/researches/sources/base-system/bash/doc/fdl.txt_research.md`
- `Docs/researches/sources/base-system/bash/doc/htmlpost.sh_research.md`
- `Docs/researches/sources/base-system/bash/doc/rbash.0_research.md`
- `Docs/researches/sources/base-system/bash/doc/rbash.1_research.md`
- `Docs/researches/sources/base-system/bash/doc/rbash.pdf_research.md`
