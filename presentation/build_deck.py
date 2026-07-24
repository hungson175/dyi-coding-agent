from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
from pptx.oxml.ns import qn
from PIL import Image

DARK = RGBColor(0x2A,0x0A,0x22)
DIAG = "diagrams"
BORIS = "/Users/sonph36/Downloads/_Documents/bc.jpeg"

def img_ar(path):
    with Image.open(path) as im:
        return im.width/im.height

def fit(path, L,T,W,H, align="center"):
    ar = img_ar(path)
    if W/H > ar:
        h=H; w=H*ar
    else:
        w=W; h=W/ar
    if align=="center":
        l=L+(W-w)/2
    elif align=="left":
        l=L
    else:
        l=L+(W-w)
    t=T+(H-h)/2
    return Inches(l),Inches(t),Inches(w),Inches(h)

def del_shape(sh):
    sh._element.getparent().remove(sh._element)

def set_title(shape, text):
    tf=shape.text_frame
    p=tf.paragraphs[0]
    if p.runs:
        p.runs[0].text=text
        for extra in list(p.runs[1:]):
            extra._r.getparent().remove(extra._r)
    else:
        p.add_run().text=text
    for extra_p in list(tf.paragraphs[1:]):
        extra_p._p.getparent().remove(extra_p._p)
    shape.width=Inches(9.3)

def set_bullet(p):
    pPr=p._p.get_or_add_pPr()
    pPr.set('marL','265000'); pPr.set('indent','-265000')
    for tag in ('a:buNone','a:buChar','a:buAutoNum','a:buFont'):
        for e in pPr.findall(qn(tag)): pPr.remove(e)
    pPr.append(pPr.makeelement(qn('a:buFont'),{'typeface':'Arial'}))
    pPr.append(pPr.makeelement(qn('a:buChar'),{'char':'•'}))

def no_bullet(p):
    pPr=p._p.get_or_add_pPr()
    for tag in ('a:buNone','a:buChar','a:buAutoNum','a:buFont'):
        for e in pPr.findall(qn(tag)): pPr.remove(e)
    pPr.append(pPr.makeelement(qn('a:buNone'),{}))

def add_body(slide, L,T,W,H, items, size=16):
    tb=slide.shapes.add_textbox(Inches(L),Inches(T),Inches(W),Inches(H))
    tf=tb.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.TOP
    first=True
    for it in items:
        p=tf.paragraphs[0] if first else tf.add_paragraph(); first=False
        p.space_after=Pt(it.get('after',9)); p.line_spacing=1.04
        r=p.add_run(); r.text=it['text']
        f=r.font; f.size=Pt(it.get('size',size)); f.name='Arial'
        f.color.rgb=DARK; f.bold=it.get('bold',False); f.italic=it.get('italic',False)
        if it.get('bullet',True): set_bullet(p)
        else: no_bullet(p)
    return tb

def keep_title_only(slide):
    """Return the title shape (top textbox) and delete all other shapes."""
    title=None
    for sh in list(slide.shapes):
        if sh.has_text_frame and sh.top is not None and sh.top < Inches(0.75) and sh.shape_type==17:
            if title is None:
                title=sh; continue
        del_shape(sh)
    return title

p=Presentation("ref_template.pptx")
S=p.slides

# ---- Slide 0: title ----
s0=S[0]
for sh in s0.shapes:
    if sh.is_placeholder and sh.placeholder_format.type==3:   # CENTER_TITLE
        set_title(sh,"DIY: Coding Agent")
    elif sh.is_placeholder and sh.placeholder_format.type==4: # SUBTITLE
        tf=sh.text_frame; tf.word_wrap=True
        tf.paragraphs[0].runs[0].text="Reverse-engineering Claude Code, then building one from scratch"
        if len(tf.paragraphs)>1 and tf.paragraphs[1].runs:
            tf.paragraphs[1].runs[0].text="(24/7/2026)"
        # keep clear of the mascot (starts ~5.27in) and darken for contrast
        sh.left=Inches(0.73); sh.top=Inches(3.55); sh.width=Inches(4.35); sh.height=Inches(1.7)
        for par in tf.paragraphs:
            for r in par.runs:
                r.font.color.rgb=RGBColor(0x8A,0x12,0x52); r.font.bold=True

# ---- content slides data ----
content=[
 # 1
 dict(title="I Reverse-Engineered Claude Code", body=[
   dict(text="Ran the CLI through Proxyman in headless mode — just watched the raw HTTPS traffic"),
   dict(text="Nothing is hidden: no encryption, no obfuscation"),
   dict(text="The full system prompt, every tool description, the complete message history — all plaintext"),
   dict(text="Responses stream straight back over Server-Sent Events (SSE)"),
 ]),
 # 2  while-loop diagram (wide, bottom)
 dict(title="The Shocking Simplicity: It's a while loop", body=[
   dict(text="The core agent is about 10 lines of code"),
   dict(text="Read input → build context → call the LLM"),
   dict(text="Tool call? run it, append the result, loop again"),
   dict(text="No tool call? return the answer and wait for the next turn"),
 ], body_box=(0.5,1.05,9.0,1.7), diagram="d1_loop.png", diag_box=(0.7,3.0,8.6,2.2)),
 # 3
 dict(title="The Core Tools", body=[
   dict(text="Bash — run any shell / OS command"),
   dict(text="Read — read files"),
   dict(text="Write — create & edit files"),
   dict(text="TodoWrite — the planning tool that keeps it on track"),
   dict(text="That's basically it — everything else is built from these"),
 ]),
 # 4
 dict(title="Let's Build One — Live", body=[
   dict(text="s01–s03: raw LLM call → interactive chat → system prompt & history"),
   dict(text="s04: memory — just append the whole conversation"),
   dict(text="s05–s07: first tool → debugging tools → the tool-call loop"),
   dict(text="s08: Bash — real OS access"),
   dict(text="s09: TodoWrite — planning & attention"),
   dict(text="s10: the final agent"),
 ]),
 # 5  memory  d2 right, d3 small
 dict(title="1. Memory: Just Append", body=[
   dict(text="Short-term: no compression — append every message & reply, resend it all"),
   dict(text="Hundreds of thousands of tokens per call, on purpose"),
   dict(text="Long-term: one CLAUDE.md injected at session start (progressive disclosure)"),
   dict(text="No vector DB, no embeddings, no RAG pipeline"),
 ], body_box=(0.45,1.15,4.9,3.9), diagram="d2_memory.png", diag_box=(5.5,1.05,4.2,2.9),
    diagram2="d3_claude_md.png", diag2_box=(5.35,3.95,3.75,1.05)),
 # 6 todowrite d4 right
 dict(title="2. TodoWrite: Attention Management", body=[
   dict(text="~800 of ~3,200 system-prompt tokens are about TodoWrite — a full quarter"),
   dict(text="Fights the LLM's weak spot: losing the middle of a long context"),
   dict(text="Break the task into steps → check progress → mark done → continue"),
   dict(text="Mimics how a human keeps focus across a long task"),
 ], body_box=(0.45,1.2,5.0,3.8), diagram="d4_todowrite.png", diag_box=(5.7,1.0,4.0,4.3)),
 # 7 rag d5 right
 dict(title="3. Human-Like RAG: No Indexing", body=[
   dict(text="ls → guess keywords → grep → read the hits"),
   dict(text="verify → follow the imports → make the edit"),
   dict(text="No embeddings, no chunking, no similarity search"),
   dict(text="Exactly how a senior dev explores an unfamiliar codebase"),
 ], body_box=(0.45,1.2,4.5,3.8), diagram="d5_rag.png", diag_box=(5.1,0.95,4.7,4.45)),
 # 8 bash + boris
 dict(title="Worth Billions — Even Trillions: Just Add Bash", body=[
   dict(text="Give the model one tool — Bash — and everything else is just history"),
   dict(text="The terminal is the universal tool: read, write, search, run, chain anything the OS can do"),
   dict(text="“I gave it access to the terminal and the ability to code. And suddenly, it just felt very useful.”", bullet=False, italic=True, after=6),
   dict(text="“We had this DAU chart for internal users… and it was vertical, for days.”", bullet=False, italic=True, after=6),
   dict(text="— Boris Cherny, creator of Claude Code", bullet=False, bold=True),
 ], body_box=(0.45,1.15,6.3,4.0), photo=BORIS, photo_box=(6.55,1.2,2.5,3.9)),
 # 9
 dict(title="It Works", body=[
   dict(text="All three techniques, wired into one small agent — and it runs"),
   dict(text="Happily drives Grok at about $0.20 per million tokens"),
   dict(text="Proof that the architecture — not the brand — is what matters"),
 ]),
 # 10
 dict(title="The Paradox", body=[
   dict(text="The code is trivial — a while loop anyone could write"),
   dict(text="The value lives in the prompts, tool descriptions, and the massive eval infrastructure behind them"),
   dict(text="Anthropic ships all of it unencrypted"),
   dict(text="“It doesn't work because it's simple. It works — and it happens to be simple.”", bullet=False, italic=True, bold=True),
 ]),
]

for idx, c in enumerate(content, start=1):
    slide=S[idx]
    title=keep_title_only(slide)
    if title is None:
        raise SystemExit(f"no title found on slide {idx}")
    set_title(title, c['title'])
    bx=c.get('body_box',(0.5,1.15,8.6,4.0))
    add_body(slide, *bx, c['body'], size=c.get('size',16))
    if c.get('diagram'):
        L,T,W,H=c['diag_box']
        slide.shapes.add_picture(f"{DIAG}/{c['diagram']}", *fit(f"{DIAG}/{c['diagram']}",L,T,W,H))
    if c.get('diagram2'):
        L,T,W,H=c['diag2_box']
        slide.shapes.add_picture(f"{DIAG}/{c['diagram2']}", *fit(f"{DIAG}/{c['diagram2']}",L,T,W,H,align="left"))
    if c.get('photo'):
        L,T,W,H=c['photo_box']
        slide.shapes.add_picture(c['photo'], *fit(c['photo'],L,T,W,H))

p.save("DIY_Coding_Agent_v2.pptx")
print("saved DIY_Coding_Agent_v2.pptx ; slides:", len(p.slides))
