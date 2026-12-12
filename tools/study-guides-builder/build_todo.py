"""MDD/TODO.pdf: the one-page study list (what, which PDF and pages, how many marks)."""
import os

from pypdf import PdfReader

from guide_lib import *  # noqa: F401,F403
from guide_lib import OUT_DIR

_texts = {}


def page(fname, needle, after=None):
    """1-based PDF page of the first page containing `needle` (optionally after the page containing `after`)."""
    if fname not in _texts:
        _texts[fname] = [p.extract_text() or "" for p in PdfReader(os.path.join(OUT_DIR, fname)).pages]
    pages = _texts[fname]
    start = 0
    if after:
        start = next(i for i, t in enumerate(pages) if after in t)
    for i in range(start, len(pages)):
        if needle in pages[i]:
            return i + 1
    raise ValueError(f"{needle!r} not found in {fname}")


def npages(fname):
    page(fname, "")
    return len(_texts[fname])


PP, GP, DM, OC, AT = ("1-Profiles-Powertypes.pdf", "2-General-Principles.pdf", "3-Deep-Modeling.pdf", "4-OCL.pdf",
                      "5-ATL.pdf")
A, B, C = "OCL, part a", "OCL, part b", "OCL, part c"
BOX = "[&nbsp;&nbsp;&nbsp;]"


def f(name):
    return f"<b>{name}</b>"


ROWS = [
    ["1", "<b>Profiles</b> (stereotypes, extensions, tagged values) and <b>Powertypes</b>", "<b>29</b><br/>(17 + 12)",
     f(PP) + f"<br/>section B p.{page(PP, 'B. Profiles, extensions and stereotypes')}, "
     f"C p.{page(PP, 'C. Generalization and generalization sets')}, D p.{page(PP, 'D. Powertypes')}, "
     f"<b>Sheet 7</b> p.{page(PP, 'E. Tutorial: Exercise Sheet 7')}; section A (p.{page(PP, 'A. Platforms in MDA')}) is "
     "short, do it last. Skip F (slide typos).", "2.5 h"],
    ["2", "<b>General Principles</b>: MDA process, model definition, benefits of models, CIM/PIM/PSM, language "
          "definition", "<b>13</b>",
     f(GP) + f"<br/>the whole file ({npages(GP)} pages)", "1 h"],
    ["3", "<b>Deep Modelling</b>: potency, durability, mutability", "<b>12</b>",
     f(DM) + f"<br/>the whole file ({npages(DM)} pages), incl. <b>Sheet 8</b> "
     f"p.{page(DM, 'B. Tutorial: Exercise Sheet 8')}", "1 h"],
    ["4a", "<b>Design by Contract</b>: rights/obligations, pre/post/invariant, pre/post from a state diagram "
           "(oclInState, @pre)", "<b>14</b>",
     f(OC) + f"<br/>part a section B p.{page(OC, 'B. Design by Contract', after=A)}; "
     f"part c section B p.{page(OC, 'B. State diagrams and pre/postconditions', after=C)} and "
     f"C p.{page(OC, 'C. Constraints and inheritance (Liskov)', after=C)}", "1 h"],
    ["4b", "<b>Writing OCL</b> for a class diagram: inv, init, derive, def, pre/post, forAll, select, size, sum",
     "<b>11</b>",
     f(OC) + f"<br/>part b cheat sheets p.{page(OC, 'Cheat sheet 1', after=B)}-{page(OC, 'Cheat sheet 3', after=B)}, "
     f"then <b>section K</b> p.{page(OC, 'K. Tutorial exercises', after=B)} (Sheets 1-3 and 9). Stuck on syntax? "
     f"part a section D p.{page(OC, 'D. Writing OCL: rules', after=A)}", "2.5 h"],
    ["5", "<b>ATL</b>: header, helpers, matched rules", "<b>11</b>",
     f(AT) + f"<br/>cheat sheet p.{page(AT, 'Cheat sheet 1')} (write Families2Persons from memory), sections "
     f"C-E p.{page(AT, 'C. Source and target models, rules')}, <b>Sheets 5-6</b> "
     f"p.{page(AT, 'G. Tutorial: Exercise Sheet 5')}", "1.5 h"],
    ["6", "<b>Test yourself</b> with the professor's past exam, then learn its 21 hidden marks", "all",
     "<b>6-Past-Exam.pdf</b>: 70 min, closed book.<br/>Then <b>6-Past-Exam-SOLUTIONS.pdf</b>: mark it, and learn Part 2 "
     "(predicted hidden questions)", "2 h"],
]

g = Guide("../TODO.pdf", "MDD - TODO: what to study", "MDD TODO")
g.p("MDD: what to study", "title")
g.p("Exam <b>Wed 16 Dec, 08:30</b>, 90 minutes, 90 points. <b>You need 45 points (50%) to pass.</b> All files are in "
    "<b>MDD/study-guides/</b>; nothing else is needed.", "sub")
g.add(Spacer(1, 8))
rows = [["", "#", "What", "Marks*", "Open this, go to these pages", "Time"]] + [[BOX] + r for r in ROWS]
g.add(grid(rows, [12 * mm, 9 * mm, 46 * mm, 16 * mm, 72 * mm, 15 * mm]))
g.add(Spacer(1, 4))
g.p("* Marks in the professor's past exam (90 points in total). Steps 1-4a alone cover <b>68</b> of them: learn those "
    "well and 45 is within reach. Time adds up to about 11.5 hours.", "small")

g.p("How to do every step", "h1")
g.p("<b>1.</b> Read the 60-second summary at the start of the file (5 min).<br/>"
    "<b>2.</b> For each question: <b>cover the answer box</b>, write your answer on paper, then check.<br/>"
    "<b>3.</b> Wrong? Write one line on a separate \"mistakes\" sheet. Redo that sheet before the exam.<br/>"
    "<b>Short on time?</b> Do only the blue <b>[TUTORIAL]</b> boxes and the <b>[HIGH]</b> questions. Skip [LOW].")

g.p("Tonight", "h1")
g.p("Work through steps 1 to 5 in order. 50 minutes on, 10 minutes off; drink water. If a question takes more than 5 "
    "minutes, read the answer, note it on the mistakes sheet and move on. Do step 6 <b>after you have slept</b>, not at "
    "the end of the night: a tired score tells you nothing.")

g.p("After tonight, before 16 Dec", "h1")
g.p("<b>1.</b> Step 6 (past exam), if not done yet.<br/>"
    "<b>2.</b> On two other days: <b>7-Mock-Exam-1.pdf</b> and <b>8-Mock-Exam-2.pdf</b>, 90 minutes each, then mark them "
    "with their SOLUTIONS files.<br/>"
    "<b>3.</b> Every day: redo your mistakes sheet, closed book.<br/>"
    "<b>4.</b> Day before the exam: only the mistakes sheet and the cheat sheets. Sleep early.")

g.p("In the exam (the professor's hints)", "h1")
g.p("Key points only, no essays. Don't get stuck: about 15 minutes per question. Write something for every question. "
    "OCL: always write the <b>context</b> line (it alone earns points). Diagrams: label everything.")
g.build()
