# Report template execution contract

## Reference and fidelity

- Reference DOCX: `C:\Users\merde\Downloads\proje-sablonu (3).docx`
- SHA-256: `9d0153f7121508f585eff77c6fc112234a9d289c0390bf54a5296d15d01b04d3`
- Package: 18 OOXML parts; Strict Open XML variant.
- Word reports 3 pages. A full template render through `render_docx.py` is unsupported for this Strict OOXML file and LibreOffice is unavailable. Page 1 was visually inspected in Word; its title and six-author layout use the IEEE conference style.
- The retained reference is read-only. `Rapor-WebTasarimi.docx` is the Save As copy created in the workspace.

## Page system

- A4 portrait: 595.30 × 841.90 pt.
- Body margins are approximately 54 pt top, 44.65 pt left/right, and 72 pt bottom; the first title section uses a 27 pt top margin.
- Header/footer distances: 36 pt. A first-page footer is linked in the opening section.
- Opening title/author material is full width; the report body uses the template's two-column conference layout (18 pt spacing). Preserve all existing section boundaries and page geometry.
- The author area has a section-specific column definition. Adapt that author section to one author as the template itself directs; keep the following section's original columns so the abstract and body retain the source pagination.

## Typography and structure

- Reuse the source's `papertitle`, `Author`, `Abstract`, `Keywords`, `Heading1` through `Heading5`, `BodyText`, `references`, and other existing styles.
- Preserve Times New Roman and template-defined sizing, spacing, numbering, column layout, header/footer, and section properties.
- Remove the template's instructional prose, sample equation, sample table, figure caption, sample references, and six-author placeholder text.
- Intended content order: project title; single-author identity and affiliation; abstract; keywords; introduction; requirements and design; implementation; evaluation; limitations; conclusion; references.
- Do not add new logos, page furniture, colors, or a different design system.

## Package preservation

- Patch `word/document.xml` to replace the sample paper, `word/footer1.xml` to remove its IEEE copyright placeholder, and `docProps/core.xml` to replace IEEE sample metadata with the project title and author. Preserve every other package part, including styles, numbering, theme, settings, custom XML, and relationships.
- Preserve the original source file byte-for-byte.

## QA gates

- Compare source and output package inventories and hashes for every untouched part.
- Open the final file in Word and inspect each rendered page for overflow, clipped text, empty columns, and retained template filler.
- Confirm title, author block, abstract, headings, and references use the source styles.
