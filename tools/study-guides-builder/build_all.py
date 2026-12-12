"""Rebuild everything:  python build_all.py   (needs reportlab, pypdf, pillow)

MDD/study-guides (numbered in study order):
  1-Profiles-Powertypes  2-General-Principles (L1 + L6)  3-Deep-Modeling  4-OCL (L2-L4)  5-ATL
  6-Past-Exam (+ SOLUTIONS)  7-Mock-Exam-1 (+ SOLUTIONS)  8-Mock-Exam-2 (+ SOLUTIONS)
MDD/TODO.pdf  (the study list, built by build_todo.py)
"""
import os
import runpy

from pypdf import PdfReader, PdfWriter

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)


def run(name):
    runpy.run_path(os.path.join(here, name), run_name="__main__")


for n in range(1, 9):
    run(f"build_l{n}.py")
run("build_mock1.py")
run("build_mock2.py")
run("build_pastexam.py")

from guide_lib import OUT_DIR, Guide, grid, mm, Spacer  # noqa: E402


def merge(out_name, title, cover, parts):
    """cover: Guide or None; parts: list of (temporary file, bookmark title)."""
    w = PdfWriter()
    page = 0
    if cover is not None:
        cover.build()
        w.append(cover.out)
        page = len(PdfReader(cover.out).pages)
    for path, label in parts:
        path = os.path.join(OUT_DIR, path)
        w.append(path)
        w.add_outline_item(title=label, page_number=page)
        page += len(PdfReader(path).pages)
    w.add_metadata({"/Title": title})
    with open(os.path.join(OUT_DIR, out_name), "wb") as fh:
        w.write(fh)
    for path, _ in parts:
        os.remove(os.path.join(OUT_DIR, path))
    if cover is not None:
        os.remove(cover.out)
    print("wrote", out_name, f"({page} pages)")


# ---- 2-General-Principles.pdf = L1 (part a) + L6 (part b)
merge("2-General-Principles.pdf", "MDD General Principles", None,
      [("_gp-part-a.pdf", "Part a: Introduction (L1 slides 8-10)"),
       ("_gp-part-b.pdf", "Part b: MDA infrastructure and languages (L6 slides 3-5)")])

# ---- 4-OCL.pdf = cover + L2, L3, L4
PARTS = [("a", "OCL Overview (L2)", "what OCL is, <b>Design by Contract</b> (section B), basic syntax, Set vs Bag"),
         ("b", "OCL Features (L3)", "all expression kinds, collections, iterators; <b>section K = Sheets 1 (Q3), 2, 3, 9</b>: "
                                    "writing OCL for a class diagram, the most exam-like part"),
         ("c", "Modeling with OCL (L4)", "<b>state diagrams to pre/post</b> (section B), Liskov rules, simplifying models; "
                                         "Sheet 4")]
lengths = [len(PdfReader(os.path.join(OUT_DIR, f"_ocl-part-{p}.pdf")).pages) for p, _, _ in PARTS]
cover = Guide("_ocl-cover.pdf", "MDD - OCL", "MDD OCL")
cover.p("OCL (L2, L3, L4)", "title")
cover.p("Model-Driven Development, University of Mannheim, Fall 2026. All of OCL in one file, in three parts. In the "
        "past exam OCL was worth about 25 of 90 points (Design by Contract 14 + OCL constraints 11).", "sub")
cover.add(Spacer(1, 10))
start, rows = 2, [["Part", "Topic", "Starts on PDF page", "What is in it"]]
for (p, t, what), n in zip(PARTS, lengths):
    rows.append([f"<b>{p}</b>", t, str(start), what])
    start += n
cover.add(grid(rows, [14 * mm, 40 * mm, 30 * mm, 86 * mm]), Spacer(1, 8))
cover.p("Page numbers in the footer restart in each part; use the PDF page numbers above or the bookmarks.", "small")
merge("4-OCL.pdf", "MDD OCL", cover, [(f"_ocl-part-{p}.pdf", f"Part {p}: {t}") for p, t, _ in PARTS])

run("build_todo.py")
