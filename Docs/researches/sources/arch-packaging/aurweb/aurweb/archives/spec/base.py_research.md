# Research: sources/arch-packaging/aurweb/aurweb/archives/spec/base.py

## Purpose
Defines foundational types for archive spec modules: repository metadata (`GitInfo`), output payload container (`SpecOutput`), and abstract spec behavior (`SpecBase`).

## Important Symbols / Config
- `class GitInfo`
- Fields: `path`, `config`
- Constructor normalizes `path` through `Path(path)` and stores optional repo config.
- `class SpecOutput`
- Fields: `filename`, `git_info`, `data` (bytes)
- Represents one file to be written into a target git repo.
- `class SpecBase`
- Class attributes: `outputs: List[SpecOutput] = []`, `repos: Set[str] = set()`
- `generate()` is abstract (`NotImplementedError`)
- `add_output(filename, git_info, data)` tracks touched repo and appends `SpecOutput`.

## Dependencies
- Stdlib: `pathlib.Path`, typing (`Any`, `Dict`, `Iterable`, `List`, `Set`).
- Used by concrete spec modules (`metadata.py`, `pkgbases.py`, `pkgnames.py`, `users.py`).

## Integration Role
- Central contract for `--spec` modules referenced in comments for `git_archive.py` integration.
- Concrete `Spec` classes call `add_output(...)` and return `self.outputs` for downstream archive/commit pipeline processing.

## Risks
- Mutable class-level defaults (`outputs`, `repos`) can leak state across `SpecBase` instances if not reset per run.
- `GitInfo.__init__(config: Dict[str, Any] = {})` uses a mutable default argument; unexpected shared mutation is possible.
- Typing annotation for `GitInfo.path` is `str` but assigned a `Path`, creating type mismatch noise for static analysis.

## Study Notes
- `add_output` de-duplicates repositories via `self.repos` but does not de-duplicate output filenames.
- Design suggests spec generation may target multiple repositories in one run.
