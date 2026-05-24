# Research: sources/desktop/qtbase/src/xml/doc/src/external-resources.qdoc

Source group: `group-014874-feb85bc8739c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/xml/doc/src/dontdocument.qdoc`
- **Purpose:** QDoc control file marking `QTypeInfo` with `\dontdocument`, i.e., suppresses generated API docs for that type in this module’s documentation pass.
- **Important symbols/config:** `\dontdocument (QTypeInfo)`.
- **Dependencies:** QDoc parser behavior; assumes `QTypeInfo` symbol exists in indexed sources.
- **Integration role:** Documentation hygiene gate; prevents undesired symbol exposure in published docs.
- **Risks:** If `QTypeInfo` docs are needed elsewhere, this suppression can hide useful reference material or confuse readers.
- **Study notes:** Check where `QTypeInfo` is documented (if anywhere) in other modules to avoid accidental total disappearance.

## `sources/desktop/qtbase/src/xml/doc/src/external-resources.qdoc`
- **Purpose:** Registers external reference pages for DOM specs.
- **Important symbols/config:** Two `\externalpage` entries with titles:
  - W3C DOM Level 2 (`http://www.w3.org/TR/DOM-Level-2-Core/`)
  - W3C DOM Level 1 (`http://www.w3.org/TR/REC-DOM-Level-1/`)
- **Dependencies:** QDoc external-link mapping; W3C URLs availability/redirects.
- **Integration role:** Centralized external citation targets reusable across XML docs.
- **Risks:** Legacy HTTP URLs and older spec versions may redirect or appear outdated.
- **Study notes:** Verify if docs should point to canonical HTTPS/current W3C locations.

## `sources/desktop/qtbase/src/xml/doc/src/qt6-changes.qdoc`
- **Purpose:** Migration guide for Qt XML changes in Qt 6, especially SAX removal and stricter XML 1.0 compliance.
- **Important symbols/config:**
  - `\page xml-changes-qt6.html`, `\ingroup changes-qt-5-to-6`
  - Porting guidance from `QXmlSimpleReader`/`QXmlInputSource` to `QXmlStreamReader`
  - Behavioral notes for `QDomDocument` under new implementation
  - Qt5Compat fallback (`QT += core5compat`, `Qt::Core5Compat`)
  - Parse option mention: `QDomDocument::ParseOption::PreserveSpacingOnlyNodes` (since Qt 6.5)
- **Dependencies:** Qt XML, QtCore stream APIs, Qt5Compat module, W3C XML spec links.
- **Integration role:** Primary upgrade reference linked from module index/TOC.
- **Risks:** Build-system snippet has likely typo (`CMakeList.txt` vs `CMakeLists.txt`); compatibility guidance can drift as Qt versions evolve.
- **Study notes:** Cross-check examples against current Qt headers and current Qt6 porting docs.

## `sources/desktop/qtbase/src/xml/doc/src/qtxml-index.qdoc`
- **Purpose:** Top-level module landing page (`qtxml-index.html`) for Qt XML.
- **Important symbols/config:**
  - `\page qtxml-index.html`
  - Includes shared module-use snippets (`module-use.qdocinc`) and CMake/qmake snippets
  - Explicit maintenance note: no new Qt XML features; prefer stream APIs
- **Dependencies:** Included snippet files, class/module pages, “Changes to Qt XML” page.
- **Integration role:** Entry point for users; routes to usage/setup and migration content.
- **Risks:** If included snippets change format/location, this page can break or show stale build instructions.
- **Study notes:** Validate links to build-system docs and migration page remain consistent after doc refactors.

## `sources/desktop/qtbase/src/xml/doc/src/qtxml-toc.qdoc`
- **Purpose:** Topic index page listing module-level documentation pages.
- **Important symbols/config:** `\page qtxml-toc.html` plus curated `\list` of topic links (processing, namespaces, streaming, DOM, classes, Qt 5→6 changes, bookmarks example).
- **Dependencies:** Target pages must exist with matching QDoc titles/targets.
- **Integration role:** Navigation hub for module docs.
- **Risks:** Broken navigation if page titles/targets are renamed without updating TOC entries.
- **Study notes:** Useful checklist file for validating doc IA completeness.

## `sources/desktop/qtbase/src/xml/doc/src/qtxml.qdoc`
- **Purpose:** Declares the `QtXml` module and module metadata for generated class documentation.
- **Important symbols/config:**
  - `\module QtXml`, `\qtcmakepackage Xml`, `\qtvariable xml`, `\ingroup modules`
  - Brief and forward link to `Qt XML` overview
  - Maintenance note steering users to `QXmlStreamReader`/`QXmlStreamWriter`
- **Dependencies:** QDoc module system; referenced overview page and stream classes.
- **Integration role:** Canonical module descriptor backing “Qt XML C++ Classes” output.
- **Risks:** Metadata drift (package/variable naming) can affect generated docs and integration snippets.
- **Study notes:** Confirm consistency with actual CMake target/package naming conventions in current Qt.

## `sources/desktop/qtbase/src/xml/doc/src/xml-processing.qdoc`
- **Purpose:** Multi-page conceptual documentation set:
  - XML overview (`xml-processing.html`)
  - Namespace primer (`xml-namespaces.html`)
  - Streaming guide (`xml-streaming.html`)
  - DOM guide (`xml-dom.html`)
  - Plus group definition `xml-tools`
- **Important symbols/config:**
  - `\group xml-tools` with `\generatelist{related}` and `\annotatedlist xml-tools`
  - Rich cross-link graph (`\previouspage`, `\nextpage`, `\target`, `\sa`, snippets)
  - References stream APIs (`QXmlStreamReader`, `QXmlStreamWriter`) and DOM node taxonomy (`QDom*`)
- **Dependencies:** Snippet source `code/doc_src_qtxml.qdoc`, example docs (XBEL bookmarks), Qt Serialization docs, W3C links.
- **Integration role:** Core narrative and conceptual backbone for Qt XML user education.
- **Risks:** High link/snippet fragility; at least one likely wording/API mismatch in streaming section (element-tag write calls appear to reference `writeStartDocument`/`writeEndDocument` where `writeStartElement`/`writeEndElement` would be expected).
- **Study notes:** Best file for understanding intended user journey from concepts to APIs; verify snippet IDs and method references during doc QA.

