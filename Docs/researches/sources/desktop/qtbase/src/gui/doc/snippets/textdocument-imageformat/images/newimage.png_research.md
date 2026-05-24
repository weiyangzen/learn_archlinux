# Research: sources/desktop/qtbase/src/gui/doc/snippets/textdocument-imageformat/images/newimage.png

Source group: `group-014330-e44357477e70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/gui/doc/snippets/textdocument-imageformat/images/advert.png`

- **Purpose**: Base demo image inserted into a `QTextDocument` via `QTextImageFormat` in Qt doc snippets.
- **Important symbols/configuration**:
  - Resource key: `:/images/advert.png` (set in [`main.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/doc/snippets/textdocument-imageformat/main.cpp:21), also used in [`textdocument-images/main.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/doc/snippets/textdocument-images/main.cpp:23)).
  - Registered in RCC at [`textdocument-imageformat/images.qrc`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/doc/snippets/textdocument-imageformat/images.qrc:3) and [`textdocument-images/images.qrc`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/doc/snippets/textdocument-images/images.qrc:3).
  - Asset properties (from `file`): PNG, `106x69`, `8-bit RGB`, non-interlaced.
- **Dependencies**: Qt Resource System (`.qrc`), `QTextImageFormat::setName`, `QTextCursor::insertImage`.
- **Integration role**: Serves as the initial embedded image in both snippet examples; in `textdocument-imageformat` it is later targeted for format replacement.
- **Risks**:
  - Resource-path drift (`:/images/advert.png` mismatch with `.qrc`) silently breaks rendering intent.
  - Replacing/renaming file without updating both snippet directories can create inconsistent doc examples.
  - Visual-size changes can alter snippet output/layout unexpectedly.
- **Study notes**:
  - This file is binary-only; behavior is defined by callsites, not internal metadata.
  - Useful anchor for understanding “insert image” vs “replace image format” flow in snippets.

### FILE: `sources/desktop/qtbase/src/gui/doc/snippets/textdocument-imageformat/images/newimage.png`

- **Purpose**: Alternate image used to demonstrate updating an existing image fragment’s format/name.
- **Important symbols/configuration**:
  - Resource key: `:/images/newimage.png` assigned during fragment update in [`main.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/doc/snippets/textdocument-imageformat/main.cpp:40).
  - Registered in RCC at [`images.qrc`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/doc/snippets/textdocument-imageformat/images.qrc:4).
  - Asset properties (from `file`): PNG, `106x69`, `8-bit grayscale`, non-interlaced.
- **Dependencies**: `QTextFragment` discovery, `fragment.charFormat().toImageFormat()`, `QTextCursor::setCharFormat`, plus RCC packaging.
- **Integration role**: Secondary asset in the same snippet pipeline; demonstrates mutation of image content by swapping the `name` in `QTextImageFormat` for the selected fragment.
- **Risks**:
  - If omitted from `.qrc`, replacement logic still runs but target image cannot resolve.
  - Format-mode difference (grayscale vs RGB `advert.png`) can be mistaken for rendering bug unless expected.
  - Any path/name edits require synchronized update in snippet code and qrc.
- **Study notes**:
  - This is a doc-teaching asset, not app logic; correctness is about demonstrative contrast and reliable resource resolution.


