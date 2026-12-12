"""Past exam (uploaded by the professor, Dec 2026):
   study-guides/6-Past-Exam.pdf            questions only, for timed practice
   study-guides/6-Past-Exam-SOLUTIONS.pdf  what the exam tells us, predicted answers for the hidden sub-questions,
                                         notes, then the professor's own 16-page solution PDF appended.
"""
import os

from pypdf import PdfReader, PdfWriter
from reportlab.platypus import Image

from guide_lib import *  # noqa: F401,F403
from guide_lib import OUT_DIR, ANS_BG

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "past-exam-figs")
PROF_PDF = os.path.abspath(os.path.join(HERE, "..", "..", "course-material", "MDD_Past_Exam_with_Solutions.pdf"))


def fig(name, max_w=CW):
    path = os.path.join(FIG, name + ".png")
    from PIL import Image as PI
    w, h = PI.open(path).size
    width = min(max_w, w / 200 * 72)  # crops are 200 dpi
    return Image(path, width=width, height=width * h / w)


def task(title, pts):
    return Paragraph(f"{title} <font color='#0E6E9C'>({pts} points)</font>", S["h1"])


def sub(label, text, pts=None, hidden=False):
    p = f" <font color='#0E6E9C'><b>({pts} pt)</b></font>" if pts is not None else ""
    if hidden:
        text = ("<font color='#8C959F'><i>Hidden by the professor (\"obfuscated for possible reuse\"). "
                "See the predictions in 6-Past-Exam-SOLUTIONS.pdf.</i></font>")
    return Paragraph(f"<b>{label}</b>&nbsp; {text}{p}", S["body"])


def box(text, colour="#0E6E9C", bg="#EEF6FB"):
    t = Table([[Paragraph(text, S["a"])]], colWidths=[CW])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(bg)),
                           ("BOX", (0, 0), (-1, -1), 1.2, colors.HexColor(colour)),
                           ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                           ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    return t


STRUCT = [["Q", "Topic (official title)", "Pts", "Parts", "Hidden", "Taught in"],
          ["1", "General Principles", "13", "a, b, c, d", "a, b (6 pt)", "2-General-Principles"],
          ["2", "Profiles", "17", "a, b, c", "a (3 pt)", "1-Profiles-Powertypes"],
          ["3", "Powertypes", "12", "a, b, c, d", "a, d (4 pt)", "1-Profiles-Powertypes"],
          ["4", "Design by Contract", "14", "a, b, c", "b (3 pt)", "4-OCL (parts a and c)"],
          ["5", "OCL and ATL", "22", "a (11), b (11)", "none", "4-OCL, 5-ATL"],
          ["6", "Deep Modelling", "12", "a, b, c", "a, b (5 pt)", "3-Deep-Modeling"],
          ["", "<b>Total</b>", "<b>90</b>", "", "<b>21 pt</b>", ""]]
STRUCT_W = [8 * mm, 34 * mm, 14 * mm, 24 * mm, 22 * mm, 68 * mm]

# =================================================================== QUESTIONS
q = Guide("6-Past-Exam.pdf", "MDD - Past exam (practice version, questions only)", "MDD Past Exam")
q.p("MDD Past Exam: practice version", "title")
q.p("The professor's sample exam, rewritten <b>without the answers</b> so you can do it as a real exam. Questions, "
    "points and diagrams are copied unchanged. Solutions: <i>6-Past-Exam-SOLUTIONS.pdf</i>.", "sub")
q.add(Spacer(1, 8))
q.p("How to do it", "h1")
q.p("<b>1.</b> Closed book, paper, a timer. The visible questions are worth <b>69 of 90 points</b>, so give yourself "
    "<b>70 minutes</b> (one point per minute plus a little).<br/>"
    "<b>2.</b> Write the hidden sub-questions' numbers on your paper and skip them; you practise them afterwards.<br/>"
    "<b>3.</b> Mark it strictly with <i>6-Past-Exam-SOLUTIONS.pdf</i> (the professor's own marking scheme). Every lost "
    "point goes on your mistake list.<br/>"
    "<b>4.</b> Then learn the predicted hidden questions in the same file: they were hidden <b>\"for possible reuse\"</b>, "
    "so they are likely to come again.")
q.add(Spacer(1, 4), grid(STRUCT, STRUCT_W))
q.add(Spacer(1, 4))
q.p("Real exam rules (from the cover page): answer directly on the sheet, no materials, no pencil, no red pen. "
    "<b>Pass mark: 50% = 45 of 90 points.</b>", "small")

q.add(PageBreak(), task("Question 1: General Principles", 13))
q.add(sub("a)", "", 3, hidden=True), Spacer(1, 4), sub("b)", "", 3, hidden=True), Spacer(1, 4))
q.add(sub("c)", "Identify and briefly explain the four benefits of models explained in the lectures.", 4), Spacer(1, 4))
q.add(sub("d)", "Identify the two core ingredients of formal language as used in IT, and the two forms of each "
               "ingredient.", 3))

q.add(Spacer(1, 10), task("Question 2: Profiles", 17))
q.add(sub("a)", "", 3, hidden=True), Spacer(1, 4))
q.add(sub("b)", "A supermarket wants a new software system to keep track of its inventory. To model the system's "
               "properties, software engineers would like to represent classes which have special properties - namely "
               "classes that are products and have a price tag."))
q.add(sub("&nbsp;&nbsp;i)", "Using the appropriate features of the UML profile mechanism define (i.e. model) an "
               "appropriate extension to the UML meta-class <i>Class</i> that makes this possible.", 4))
q.add(sub("&nbsp;&nbsp;ii)", "Enhance the extension in (i) to indicate that instances of the metaclass class must be "
               "products (i.e. redraw the model with the appropriate enhancement).", 2), Spacer(1, 4))
q.add(KeepTogether([
    sub("c)", "Given the following profile"), Spacer(1, 4), fig("q2c_profile", 120 * mm), Spacer(1, 4),
    sub("", "identify whether each of the following classes or model fragments can appear in a UML class diagram to "
            "which this profile has been applied. Note the stereotype Product is abstract. Assume that all applied "
            "stereotypes are shown.", 8)]))
q.add(Spacer(1, 4), fig("q2c_abc", 150 * mm), Spacer(1, 4), fig("q2c_def", 150 * mm), Spacer(1, 4),
      fig("q2c_g", 120 * mm), Spacer(1, 4), fig("q2c_h", 120 * mm))

q.add(PageBreak(), task("Question 3: Powertypes", 12))
q.add(sub("a)", "", 2, hidden=True), Spacer(1, 4))
q.add(sub("b)", "Using the UML notation draw an example of the way the powertype pattern is usually represented in "
               "the UML using the concepts of Breed, Collie, Dog and Poodle.", 4), Spacer(1, 4))
q.add(sub("c)", "Draw an alternative diagram to (b) which, using the traditional colon notation for instantiation "
               "(e.g. Bob:Person), shows the classes in the example represented at the appropriate metalevels. "
               "Include in your new diagram examples of instances of Collie and Poodle, such as Lassie and Fido.", 4),
      Spacer(1, 4))
q.add(sub("d)", "", 2, hidden=True))

q.add(Spacer(1, 10), task("Question 4: Design by Contract", 14))
q.add(sub("a)", "Briefly explain the basic idea of Design by Contract and how it is supported in OCL.", 4),
      Spacer(1, 4), sub("b)", "", 3, hidden=True), Spacer(1, 4))
q.add(KeepTogether([
    sub("c)", "The class diagram below shows the attributes and operations of an AlarmClock class, and the statechart "
              "diagram below shows the states it can be in while executing."), Spacer(1, 4),
    fig("q4c_models", 150 * mm)]))
q.add(Spacer(1, 4), sub("", "The snooze operation can be activated in the AlarmRinging state and has the following "
    "behavior. If there have been less than three snoozes since the alarm was set, it increases alarmTime by 10 "
    "minutes, increments snoozes and returns the AlarmClock to the AlarmSet state, otherwise it does nothing. Complete "
    "the following OCL operation specification for the snooze operation by writing the precondition and postcondition "
    "(Hint: use oclInState()).", 7))
q.add(Spacer(1, 2), code_block("context AlarmClock::snooze()\npre :\npost:"))

q.add(PageBreak(), task("Question 5: OCL and ATL", 22))
q.add(sub("a)", "Answer the following questions in the context of the following class diagram.", 11), Spacer(1, 4),
      fig("q5a_class", 150 * mm), Spacer(1, 4))
for lab, txt, pts in [
        ("i)", "Write an invariant for <font face='Courier'>Employee</font> that ensures that the "
               "<font face='Courier'>age</font> of an Employee must be 16 or older.", 2),
        ("ii)", "Write an invariant for Employee that ensures that the <font face='Courier'>hireDate</font> of an "
                "Employee is higher/bigger than his/her <font face='Courier'>birthDate</font> (hint: you can compare the "
                "dates in this example in the same way as you would compare integers).", 1.5),
        ("iii)", "Write an invariant for Employee that ensures that a supervisor must be hired before the employees he "
                 "supervises, i.e. the hireDate of a supervisor must be lower than the hireDate of its subordinates "
                 "(hint: you can compare the dates in this example in the same way as you would compare integers).", 2.5),
        ("iv)", "Write a post condition for <font face='Courier'>close()</font> which specifies that after a Project has "
                "been closed no Department is allowed to work on it anymore, i.e. it is not connected to Departments "
                "anymore.", 2),
        ("v)", "Write an OCL expression that indicates that the <i>price</i> attribute of a DurationBasedProject is "
               "derived. Its value shall be calculated as follows: <i>number of hours spent on the project * price per "
               "hour * number of employees in the Departments working on the project</i>.", 3)]:
    q.add(sub("&nbsp;&nbsp;" + lab, txt, pts), Spacer(1, 3))
q.add(KeepTogether([
    Spacer(1, 6),
    sub("b)", "Write an ATL transformation to translate instances of the Persons metamodel on the left-hand side to "
              "instances of the Families metamodel on the right-hand side. Assume that every Group contains at least "
              "one Person and that every Person is an instance of exactly one of Male and Female.", 11),
    Spacer(1, 4), fig("q5b_metamodels", 140 * mm)]))
for lab, txt, pts in [
        ("i)", "Write the header of the ATL module. You can choose the name freely.", 2),
        ("ii)", "Write a rule to translate a <i>Group</i> to a <i>Family</i>. The <i>familyName</i> attribute of the "
                "latter should be set to the <i>familyName</i> of one of the <i>Persons</i> in the <i>Group</i>. (Hint: use "
                "the collect statement). The rule should also transform the association between <i>Group</i> and "
                "<i>Person</i>.", 4),
        ("iii)", "Write a rule to translate a <i>Male</i> to a <i>Member</i>.", 2.5),
        ("iv)", "Write a rule to translate a <i>Female</i> to a <i>Member</i>.", 2.5)]:
    q.add(sub("&nbsp;&nbsp;" + lab, txt, pts), Spacer(1, 3))

q.add(PageBreak(), task("Question 6: Deep Modelling", 12))
q.add(sub("a)", "", 3, hidden=True), Spacer(1, 4), sub("b)", "", 2, hidden=True), Spacer(1, 4))
q.add(sub("c)", "In the following deep model, some of the potencies, durabilities and mutabilities are not shown, and "
               "none of the O<sub>2</sub> level clabjects are shown.", 7), Spacer(1, 4), fig("q6c_deep", 160 * mm),
      Spacer(1, 4))
for lab, txt, pts in [
        ("i)", "Indicate what potency the class <font face='Courier'>Pet</font> should have to specify that it is an "
               "abstract class with no direct instances.", 1),
        ("ii)", "Indicate what durability and mutability values the <font face='Courier'>ChildFriendly</font> attribute "
                "of <font face='Courier'>BigDog</font> should have to indicate that its instances must have a "
                "ChildFriendly attribute, but that its value cannot be changed from that defined in BigDog.", 1),
        ("iii)", "Indicate what durability and mutability values the ChildFriendly attribute of "
                 "<font face='Courier'>PetType</font> should have to ensure that all pet types (e.g. SmallDog, BigDog, "
                 "HairyCat ...) have a ChildFriendly attribute with the property described in (ii).", 1),
        ("iv)", "Indicate what durability and mutability values the attribute Identifier of PetType should have to "
                "ensure that all instances of pet types at O2 (i.e. all instances of all instance of PetType) have an "
                "Identifier attribute that can be unique.", 1),
        ("v)", "Draw an example instance of BigDog, giving new values to its attributes whenever allowed. Include all "
               "potency, durability and mutability values. Consider the restrictions from i) to iv).", 3)]:
    q.add(sub("&nbsp;&nbsp;" + lab, txt, pts), Spacer(1, 3))
q.p("<i>End of the exam. Mark it with 6-Past-Exam-SOLUTIONS.pdf.</i>", "small")
q.build()

# =================================================================== SOLUTIONS (front part)
s = Guide("_past-exam-front.pdf", "MDD - Past exam: lessons, predicted hidden questions, notes",
          "MDD Past Exam - Solutions")
s.p("MDD Past Exam: Solutions", "title")
s.p("Part 1: what this exam tells us. Part 2: <b>predicted answers for the 21 hidden points</b>. Part 3: notes on the "
    "official answers. <b>After that: the professor's own 16-page solutions with the marking scheme</b> (bookmark "
    "\"Professor's solutions\").", "sub")
s.add(Spacer(1, 8))

s.p("Part 1: What the past exam tells us", "h1")
s.add(grid(STRUCT, STRUCT_W))
s.add(Spacer(1, 6))
s.p(bullets([
    "<b>The six questions are not one per lecture.</b> Earlier I guessed one question per topic area of L11. The real "
    "exam instead has <b>Profiles</b> and <b>Powertypes</b> as two separate questions (29 points together, about a "
    "third), puts <b>OCL and ATL into one question</b>, puts <b>Introduction and language definition together</b> "
    "(General Principles), and has a whole question on <b>Design by Contract</b> (with an oclInState state-machine "
    "task).",
    "<b>Pass mark: 50% = 45 of 90 points.</b> (The grade table printed on this old exam starts at 40, but your course says 50%: aim for 45 or more.)",
    "<b>Almost everything is in the study guides already.</b> Q1(c) and (d), Q2(b), Q4(a) and Q6(c) are near copies of "
    "guide questions; Q5(b) is Families2Persons in reverse. The only new kind of task is Q3(c): a powertype drawn on "
    "metalevels (L8 slide 9). It is now in 1-Profiles-Powertypes.pdf.",
]))
s.p("How the professor marks (copy these habits)", "h1")
s.p(bullets([
    "<b>OCL: 0.5 points for the context line and keyword alone</b> (" + c("context Employee inv:") + "). Always write "
    "it, even if you cannot finish the expression.",
    "Partial points for each correct part: navigation, " + c("forAll") + ", the " + c("->") + " operation, the expression. "
    "Write what you can.",
    "ATL: half a point each for the rule declaration, source pattern, target pattern and every binding. The header "
    "alone is 2 points.",
    "Diagrams: one point per correct element (class, extension arrow, " + c("<<stereotype>>") + ", attribute, "
    "{required}).",
    "Deep model drawing: <b>-0.5 for every attribute that should not be there</b>. Don't add extras.",
    "Yes/no questions (Q2c): the answer needs a <b>reason</b>.",
]))

s.add(PageBreak())
s.p("Part 2: The hidden sub-questions (21 points)", "h1")
s.p("They were hidden \"for possible reuse\", so expect them in your exam. Below is my prediction for each, based on the "
    "points, the question title, the visible neighbours and the exam-relevant slides. <b>These are educated guesses, "
    "not the official questions.</b> Learn every candidate: each one is short.", "small")


def pred(label, pts, cands):
    rows = []
    for title, answer in cands:
        rows.append(Paragraph(f"<b>Candidate:</b> {title}<br/>{answer}", S["a"]))
    t = Table([[r] for r in rows], colWidths=[CW])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), ANS_BG), ("LINEBEFORE", (0, 0), (0, -1), 2.5, TEAL),
                           ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#D0D7DE")),
                           ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                           ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    s.add(KeepTogether([Paragraph(f"{label} <font color='#0E6E9C'>({pts} points)</font>", S["q"]), Spacer(1, 3), t,
                        Spacer(1, 9)]))


pred("Q1 a) and b): General Principles", "3 + 3", [
    ("Give Stachowiak's definition of a model and/or its <b>three aspects</b> (3 points = 3 aspects; L1 slide 9).",
     "\"A formal representation of entities and relationships in the real world (abstraction) with a certain "
     "correspondence (homomorphism) for a certain purpose (pragmatics).\" <b>Reduction</b>: not all attributes of the "
     "original, only the relevant ones. <b>Projection</b>: every model represents something; statements about it must hold "
     "for the original. <b>Pragmatics</b>: replaces the original for a specific purpose/questions. "
     "(2-General-Principles.pdf part a Q6-Q7)"),
    ("Name and explain the <b>three MDA viewpoints</b> CIM, PIM, PSM (L6 slide 3).",
     "<b>CIM</b>: the environment the system should fit into; structure and processing hidden or undetermined. "
     "<b>PIM</b>: high-level architecture and operation without platform details. <b>PSM</b>: the PIM refined with how "
     "it runs on a specific platform. (2-General-Principles.pdf part b Q1)"),
    ("Name the <b>three roles</b> (or three tools, or three artifacts) of the MDA process (L1 slide 8).",
     "Roles: PIM analyst, transformation definition creator, PSM creator. Tools: model editor/validator, transformation "
     "definition editor, transformation tool. Artifacts: PIM, transformation definition, PSM; the tool takes PIM + "
     "transformation definition and outputs the PSM. (2-General-Principles.pdf part a Q1)"),
    ("Explain the MDA infrastructure (L6 slide 4, also the first slide of L11).",
     "PIM and PSM are written in languages; the languages are written in the metalanguage (MOF); the transformation "
     "definition is written in the transformation definition language (QVT), which extends MOF; the transformation tool "
     "uses the definition. (2-General-Principles.pdf part b Q2, Q7)"),
])
pred("Q2 a): Profiles", 3, [
    ("What is a <b>profile</b> (and what can it not do)? (L7 slide 3)",
     "A lightweight way to define a DSL as an extension of an existing metamodel: metaclasses are specialised "
     "logically with extra information for a domain, platform or method. Not a first-class extension mechanism: the "
     "existing metamodel cannot be modified. (1-Profiles-Powertypes.pdf Q2)"),
    ("Explain <b>stereotype</b>, <b>tag (tag definition)</b> and <b>tagged value</b> (3 terms = 3 points; L7 slide 5).",
     "Stereotype: defines how an existing metaclass is extended (domain/platform terminology); a limited metaclass that "
     "is always used with the metaclass it extends. Tag: a property of a stereotype. Tagged value: the value of a tag "
     "when the stereotype is applied to a model element. (Q5)"),
    ("What is an <b>extension</b>; required vs optional? (L7 slides 4, 7)",
     "An association with the effect of specialization from a stereotype to the metaclass it extends (filled "
     "arrowhead). {required}: every instance of the metaclass must carry the stereotype; optional: it can, but need "
     "not. (Q4)"),
])
pred("Q3 a): Powertypes", 2, [
    ("What is a <b>powertype</b>? (L7 slide 21; 2 points)",
     "A class whose <b>instances are subclasses of another class</b> (a metaclass whose instances are also classes). "
     "X is a powertype of Y if the instances of X are subclasses of Y. Named after the power set (a set of sets / a "
     "type of types). (1-Profiles-Powertypes.pdf Q17)"),
])
pred("Q3 d): Powertypes, after the two drawings", 2, [
    ("What is <b>special about Poodle and Collie</b> in diagram (c)? / Why is Breed a powertype of Dog?",
     "They are <b>both instances</b> (of Breed) <b>and classes</b> (subclasses of Dog, with instances Fido and "
     "Lassie): a type facet and an instance facet. That is exactly why Breed is the powertype of Dog: its instances "
     "are Dog's subclasses."),
    ("Which <b>generalization-set constraints</b> fit the Dog example? (L7 slides 16-20)",
     "{disjoint, incomplete}: a dog has one breed, and more breeds exist than Poodle and Collie. (Q14-Q15)"),
])
pred("Q4 b): Design by Contract", 3, [
    ("Define <b>precondition, postcondition and invariant</b> (3 terms = 3 points; L2 slides 7-8).",
     "<b>Precondition</b>: the rights of the object offering the service; must be true when the operation is about to "
     "execute. <b>Postcondition</b>: its obligations; must be true when the operation has finished. <b>Invariant</b>: "
     "coupled to a class, must hold for all instances whenever no operation is executing; part of every operation's "
     "pre- and postcondition. (4-OCL.pdf part a, Q9 and Q11)"),
    ("State the <b>Liskov rules</b> for redefined operations (L4 slides 7-9).",
     "Invariants may only be strengthened, preconditions only weakened, postconditions only strengthened: the "
     "subclass may demand no more and must promise no less. (4-OCL.pdf part c, Q7-Q9)"),
])
pred("Q6 a) and b): Deep Modelling", "3 + 2", [
    ("Name and explain the <b>three forms of potency</b> (3 points = 3 forms; L8 slide 19).",
     "<b>Potency</b> (of a clabject): over how many levels it may have instances. <b>Durability</b> (potency of a "
     "feature): over how many levels the attribute/method is present in instances. <b>Mutability</b> (potency of a "
     "value): over how many levels the value may be changed from the default. (3-Deep-Modeling.pdf Q2)"),
    ("State the <b>rules of deep instantiation</b> (2 points; L8 slides 18-19).",
     "Potency is a non-negative integer; an instance always has a potency <b>one lower</b> than its type; "
     "<b>mutability must be no greater than durability</b>; potency and level need not be the same. (Q1-Q3)"),
    ("What is <b>deep instantiation</b>, and which UML concepts can potency model? (L8 slides 18, 20)",
     "A simple mechanism for deep characterization (constraining the instances of instances) using potency. It can "
     "model attributes/slots, tags/tagged values, static variables, abstract classes (potency 0) and default values. "
     "(Q1, Q4)"),
])

s.p("Part 3: Notes on the official answers", "h1")
s.p(bullets([
    "<b>Q2 c)</b> The two YES-or-NO rules: every class needs a <b>concrete</b> Product stereotype (because of "
    "{required} and because Product is abstract), and a tagged value must belong to the stereotype that defines that "
    "tag.",
    "<b>Q3 c)</b> Breed on top, Dog with Poodle:Breed and Collie:Breed as its subclasses in the middle, Fido:Poodle and "
    "Lassie:Collie at the bottom. This is L8 slide 9.",
    "<b>Q4 c)</b> \"Otherwise it does nothing\" means everything keeps its old value (" + c("@pre") + ") and the clock "
    "stays in AlarmRinging. Only the else branch's state check earns the point.",
    "<b>Q5 a iii)</b> Both directions are accepted: " + c("subordinates->forAll(s | s.hireDate > self.hireDate)") +
    " or " + c("supervisor->forAll(s | s.hireDate < self.hireDate)") + ".",
    "<b>Q5 a v)</b> " + c("self.department") + " uses the lower-case class name because the Department end has no role "
    "name; " + c("nbrEmployees->sum()") + " adds them over all departments (a Bag).",
    "<b>Q5 b ii)</b> A Set has no " + c("first()") + ", hence " + c("->asSequence()->first()") + ". " +
    c("members <- s.Person") + " works through ATL's implicit resolution: the Persons become the Members that the "
    "Male/Female rules created from them.",
    "<b>Q6 c v)</b> Rover has <b>no launchDate</b>: BigDog's launchDate has durability 0, so it stops there. Including "
    "it costs 0.5.",
]))
s.build()

# ---- merge: front part + professor's PDF
front = os.path.join(OUT_DIR, "_past-exam-front.pdf")
n_front = len(PdfReader(front).pages)
w = PdfWriter()
w.append(front)
w.add_outline_item(title="Part 1: What the past exam tells us", page_number=0)
w.add_outline_item(title="Part 2: Predicted hidden questions", page_number=1)
w.append(PROF_PDF)
w.add_outline_item(title="Professor's solutions (marking scheme)", page_number=n_front)
w.add_metadata({"/Title": "MDD Past Exam - Solutions"})
with open(os.path.join(OUT_DIR, "6-Past-Exam-SOLUTIONS.pdf"), "wb") as fh:
    w.write(fh)
os.remove(front)
print("wrote", os.path.join(OUT_DIR, "6-Past-Exam-SOLUTIONS.pdf"), f"(professor's solutions from page {n_front + 1})")
