# Scope and evidence

[Procedure catalog](CATALOG.md) · [Section map](SECTIONS.md)

## Source screen

The supplied edition has 256 PDF pages. The screen used embedded text across the file and rendered-page checks where layout mattered. Nine pages were uniformly white (5, 21, 23, 83, 85, 171, 207, 209, 249). The ten chapters begin on PDF pages 24 through 226. The appendix begins on 246 and the index runs from 250 to 255. Front matter, dividers and end matter were screened for context.

Local Unlimited OCR supplemented embedded text on 20 selected pages (1, 2, 44, 51, 80, 92, 129, 139, 158, 159, 162, 165, 168, 185, 191, 196, 213, 232, 233, 250).

- The overview on page 2 returned only a heading on the first pass. Three of four crops returned useful labels. The remaining group was checked visually against embedded text after blank retries.
- The full diagram page at 139 reached both 4,096 and 8,192 token limits. The cropped diagram recovered the subject and observer operations. The rendered page confirmed the relationship.
- A follow-up compared the concepts on pages 51, 80, 165 and 233 against the guides. It added five exercises on unsized inputs, discarded errors, unequal sequence lengths, dependent lookups and fallback evaluation. These extend the concepts with fresh edge cases. Further crops of the overview still lacked reliable labels.
- Acronyms and code punctuation were unreliable in OCR. The examples were written separately and compiled locally. No OCR transcript ships with the guides.

## Mapping

All 126 numbered sections and subsections in the PDF outline have at least one related guide. There are 118 chapter entries and eight appendix entries. Multiple decisions can share an anchor, and a single guide can use several. The [map](SECTIONS.md) counts each anchor once. Printed pages in the body are PDF page numbers minus 21.

The 141 procedures are organized around observable decisions. For instance, representing deferred work and rejecting stale work require different checks. Some guides extend concepts into DJ software and other original scenarios. Coverage measures mapped headings. It cannot certify every possible application of a concept.

## Reproduce the checks

- `python3 scripts/check.py` checks links between procedures, workflows, lab IDs and anchors, regenerated indexes, representative searches, invalid inputs, and a temporary installation including collision handling and removal.
- Add `--rust` to compile the supplied examples with warnings denied, compare test names against the advertised list and run all registered cases.
- Add `--pdf PATH` in a PyMuPDF environment to verify the outline against all mapped positions and follow two sample index references. A confirmed start link applies to the first page of a range only. Other index entries may wrap across columns or omit a link.

The remaining guide checks describe what to exercise in a target project. The examples provide bounded evidence for the cases they run. They leave the target application's behavior, performance, platform support and hardware untested.
