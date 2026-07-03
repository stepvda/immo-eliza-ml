# -*- coding: utf-8 -*-
"""Build the Immo Eliza v2 PowerPoint (adds concept cards: def + formula + code + visual)."""
import os, importlib.util
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "assets")          # v1 diagrams / result charts
V2 = os.path.join(HERE, "assets_v2")        # code + formula images
OUT_PPTX = "/Users/nstephane/Dev/AI_Data_Science_training/immo-eliza-ml/reports/Immo_Eliza_ML_Explained_v2.pptx"

spec = importlib.util.spec_from_file_location("deck_v2", os.path.join(HERE, "deck_v2.py"))
deck = importlib.util.module_from_spec(spec); spec.loader.exec_module(deck)
SLIDES = deck.SLIDES; T = deck.THEME; BRAND = deck.BRAND
FONT = "Helvetica Neue"


def C(h): return RGBColor.from_string(h.lstrip("#"))
BG=C(T["bg"]); PANEL=C(T["panel"]); PANEL2=C(T["panel2"]); CODEBG=C(T["code"]); FORMBG=C(T["formula"])
INK=C(T["ink"]); MUTED=C(T["muted"]); ACCENT=C(T["accent"]); ACCENT2=C(T["accent2"])
GOOD=C(T["good"]); WARN=C(T["warn"]); LINE=C(T["line"])
COLORMAP={"accent":ACCENT,"accent2":ACCENT2,"good":GOOD,"muted":MUTED,"ink":INK}

SW, SH = Inches(13.333), Inches(7.5)
prs = Presentation(); prs.slide_width=SW; prs.slide_height=SH
BLANK = prs.slide_layouts[6]
ML=Inches(0.72); MR=Inches(0.72); CW=SW-ML-MR


def no_line(s): s.line.fill.background()
def solid(s,c): s.fill.solid(); s.fill.fore_color.rgb=c

def add_bg(slide):
    r=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,0,SW,SH); solid(r,BG); no_line(r); r.shadow.inherit=False; return r

def rrect(slide,x,y,w,h,fill=None,line=None,lw=1.25,rad=0.08):
    s=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,x,y,w,h); s.shadow.inherit=False
    try: s.adjustments[0]=rad
    except Exception: pass
    if fill is None: s.fill.background()
    else: solid(s,fill)
    if line is None: no_line(s)
    else: s.line.color.rgb=line; s.line.width=Pt(lw)
    return s

def rect(slide,x,y,w,h,fill=None,line=None,lw=1.0):
    s=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,x,y,w,h); s.shadow.inherit=False
    if fill is None: s.fill.background()
    else: solid(s,fill)
    if line is None: no_line(s)
    else: s.line.color.rgb=line; s.line.width=Pt(lw)
    return s

def _set_run(r,text,size,color,bold,italic=False,font=FONT,spacing=None):
    r.text=text; r.font.size=Pt(size); r.font.bold=bold; r.font.italic=italic
    r.font.name=font; r.font.color.rgb=color
    if spacing is not None:
        r._r.get_or_add_rPr().set("spc",str(int(spacing)))

def textbox(slide,x,y,w,h,paras,anchor=MSO_ANCHOR.TOP,align=PP_ALIGN.LEFT,wrap=True):
    tb=slide.shapes.add_textbox(x,y,w,h); tf=tb.text_frame; tf.word_wrap=wrap
    tf.vertical_anchor=anchor
    tf.margin_left=0; tf.margin_right=0; tf.margin_top=0; tf.margin_bottom=0
    for i,p in enumerate(paras):
        para=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        para.alignment=p.get("align",align)
        if p.get("space_before") is not None: para.space_before=Pt(p["space_before"])
        if p.get("space_after") is not None: para.space_after=Pt(p["space_after"])
        if p.get("line_spacing") is not None: para.line_spacing=p["line_spacing"]
        for rr in p["runs"]:
            run=para.add_run()
            _set_run(run, rr[0], rr[1], rr[2], rr[3],
                     rr[4] if len(rr)>4 else False, rr[5] if len(rr)>5 else FONT,
                     rr[6] if len(rr)>6 else None)
    return tb

def eyebrow(slide,text,y=Inches(0.46)):
    rect(slide,ML,y+Inches(0.02),Inches(0.32),Inches(0.055),fill=ACCENT)
    textbox(slide,ML+Inches(0.44),y-Inches(0.05),CW-Inches(0.44),Inches(0.35),
            [{"runs":[(text,11.5,ACCENT,True,False,FONT,240)]}],anchor=MSO_ANCHOR.MIDDLE)

def title(slide,text,y=Inches(0.88),size=27,color=INK,w=None,h=Inches(1.1)):
    paras=[{"runs":[(ln,size,color,True)],"line_spacing":1.02,"space_before":0,"space_after":0}
           for ln in text.split("\n")]
    textbox(slide,ML,y,w or CW,h,paras,anchor=MSO_ANCHOR.TOP)

def footer(slide,idx):
    textbox(slide,ML,SH-Inches(0.42),CW-Inches(1.2),Inches(0.3),
            [{"runs":[(BRAND,8,MUTED,False)]}],anchor=MSO_ANCHOR.MIDDLE)
    textbox(slide,SW-MR-Inches(1.2),SH-Inches(0.42),Inches(1.2),Inches(0.3),
            [{"runs":[(f"{idx:02d}",8,MUTED,True)]}],anchor=MSO_ANCHOR.MIDDLE,align=PP_ALIGN.RIGHT)

def keyidea(slide,text,label="KEY IDEA",color=ACCENT,bottom=Inches(7.04)):
    nlines=max(1,-(-len(text)//108)); h=Inches(0.6+0.28*(nlines-1)); y=bottom-h
    rrect(slide,ML,y,CW,h,fill=PANEL,rad=0.12); rect(slide,ML,y,Inches(0.07),h,fill=color)
    textbox(slide,ML+Inches(0.32),y,CW-Inches(0.62),h,
            [{"runs":[(label+"   ",11,color,True,False,FONT,120),(text,13,INK,False)],"line_spacing":1.05}],
            anchor=MSO_ANCHOR.MIDDLE)

def place_image(slide,path,bx,by,bw,bh):
    im=Image.open(path); iw,ih=im.size; ar=iw/ih
    if bw/bh>ar: h=bh; w=int(bh*ar)
    else: w=bw; h=int(bw/ar)
    slide.shapes.add_picture(path,bx+(bw-w)//2,by+(bh-h)//2,width=w,height=h)

def blocks_paras(items,htsize=15,btsize=12.5,first_sb=0):
    paras=[]
    for i,(h,b) in enumerate(items):
        paras.append({"runs":[("▪  ",htsize,ACCENT,True),(h,htsize,INK,True)],
                      "space_before":first_sb if i==0 else 12,"space_after":3,"line_spacing":1.03})
        paras.append({"runs":[(b,btsize,MUTED,False)],"space_before":0,"space_after":0,"line_spacing":1.06})
    return paras


# --------------------------------------------------------------------------- #
# Panels for the concept card
# --------------------------------------------------------------------------- #
def panel(slide,x,y,w,h,label,label_color,fill=PANEL):
    rrect(slide,x,y,w,h,fill=fill,rad=0.07)
    textbox(slide,x+Inches(0.24),y+Inches(0.12),w-Inches(0.4),Inches(0.3),
            [{"runs":[(label,10,label_color,True,False,FONT,200)]}],anchor=MSO_ANCHOR.TOP)
    # inner content box (below the label)
    pad=Inches(0.24); lab_h=Inches(0.44)
    return (x+pad, y+lab_h, w-2*pad, h-lab_h-Inches(0.18))


def defs_paras(terms):
    paras=[]
    for i,(term,d) in enumerate(terms):
        paras.append({"runs":[(term,13.5,ACCENT,True)],
                      "space_before":0 if i==0 else 9,"space_after":2,"line_spacing":1.02})
        paras.append({"runs":[(d,11.5,MUTED,False)],"space_before":0,"space_after":0,"line_spacing":1.05})
    return paras


# --------------------------------------------------------------------------- #
# Slide builders
# --------------------------------------------------------------------------- #
def build_title(slide,s,idx,closing=False):
    add_bg(slide)
    rect(slide,0,0,Inches(0.16),SH,fill=ACCENT); rect(slide,Inches(0.16),0,Inches(0.04),SH,fill=ACCENT2)
    textbox(slide,ML,Inches(1.5),CW,Inches(0.4),[{"runs":[(s["eyebrow"],12.5,ACCENT,True,False,FONT,240)]}])
    title(slide,s["title"],y=Inches(2.1),size=44,w=CW,h=Inches(2.2))
    textbox(slide,ML,Inches(4.35),Inches(10.2),Inches(1.2),
            [{"runs":[(s["subtitle"],15.5,MUTED,False)],"line_spacing":1.18}])
    chips=s.get("chips",[])
    if chips:
        cw=Inches(2.72); gap=Inches(0.28); x=ML; cy=Inches(5.75); ch=Inches(1.05)
        for num,lab in chips:
            rrect(slide,x,cy,cw,ch,fill=PANEL,line=LINE,lw=1.0,rad=0.14)
            textbox(slide,x+Inches(0.22),cy+Inches(0.12),cw-Inches(0.4),Inches(0.5),
                    [{"runs":[(num,24,ACCENT,True)]}],anchor=MSO_ANCHOR.MIDDLE)
            textbox(slide,x+Inches(0.22),cy+Inches(0.58),cw-Inches(0.4),Inches(0.4),
                    [{"runs":[(lab,10.5,MUTED,False)]}],anchor=MSO_ANCHOR.MIDDLE)
            x+=cw+gap
    textbox(slide,ML,SH-Inches(0.5),CW,Inches(0.3),[{"runs":[(BRAND,8.5,MUTED,False,False,FONT,120)]}])


def build_content(slide,s,idx):
    add_bg(slide); eyebrow(slide,s["eyebrow"]); title(slide,s["title"],size=27)
    has_img="image" in s
    body_top=Inches(2.05); body_bot=Inches(6.34) if s.get("keyidea") else Inches(6.9)
    body_h=body_bot-body_top
    if has_img and ("bullets" in s or "two_col" in s):
        text_w=Inches(6.35); img_x=ML+text_w+Inches(0.3); img_w=SW-MR-img_x
        items=s.get("bullets") or (s["two_col"]["left"]+s["two_col"]["right"])
        textbox(slide,ML,body_top,text_w,body_h,blocks_paras(items))
        place_image(slide,os.path.join(FIG,s["image"]),img_x,body_top,img_w,body_h)
    elif "two_col" in s:
        colw=(CW-Inches(0.6))/2
        textbox(slide,ML,body_top,colw,body_h,blocks_paras(s["two_col"]["left"]))
        textbox(slide,ML+colw+Inches(0.6),body_top,colw,body_h,blocks_paras(s["two_col"]["right"]))
    elif "bullets" in s:
        textbox(slide,ML,body_top,CW,body_h,blocks_paras(s["bullets"],htsize=15.5,btsize=12.5))
    elif has_img:
        place_image(slide,os.path.join(FIG,s["image"]),ML,body_top,CW,body_h)
    if s.get("keyidea"): keyidea(slide,s["keyidea"])
    footer(slide,idx)


def build_image_full(slide,s,idx):
    add_bg(slide); eyebrow(slide,s["eyebrow"]); title(slide,s["title"],size=27)
    body_top=Inches(1.95); body_bot=Inches(6.34) if s.get("keyidea") else Inches(6.95)
    place_image(slide,os.path.join(FIG,s["image"]),ML,body_top,CW,body_bot-body_top)
    if s.get("keyidea"): keyidea(slide,s["keyidea"])
    footer(slide,idx)


def build_table(slide,s,idx):
    add_bg(slide); eyebrow(slide,s["eyebrow"]); title(slide,s["title"],size=27)
    spec=s["table"]; header=spec["header"]; rows=spec["rows"]
    ncol=len(header); nrow=len(rows)+1; top=Inches(2.1)
    row_h=0.56 if ncol==2 else 0.9
    gt=slide.shapes.add_table(nrow,ncol,ML,top,CW,Inches(row_h*nrow)).table
    if ncol==2:
        gt.columns[0].width=Inches(8.4); gt.columns[1].width=CW-Inches(8.4)
    elif ncol==4:
        for i,wd in enumerate([Inches(1.7),Inches(1.1),Inches(3.7),CW-Inches(6.5)]): gt.columns[i].width=wd
    gt._tbl.tblPr.set("firstRow","0"); gt._tbl.tblPr.set("bandRow","0")
    for r in range(nrow):
        for c in range(ncol):
            cell=gt.cell(r,c)
            cell.margin_left=Inches(0.16); cell.margin_right=Inches(0.12)
            cell.margin_top=Inches(0.06); cell.margin_bottom=Inches(0.06)
            cell.vertical_anchor=MSO_ANCHOR.MIDDLE
            if r==0:
                cell.fill.solid(); cell.fill.fore_color.rgb=PANEL2
                txt=header[c]; color=ACCENT; bold=True; size=12.5
            else:
                cell.fill.solid(); cell.fill.fore_color.rgb=PANEL if (r%2==1) else BG
                txt=rows[r-1][c]; bold=(c==ncol-1) or (ncol==2 and c==1)
                color=INK if bold else MUTED; size=12.5 if ncol==2 else 11.5
            tf=cell.text_frame; tf.word_wrap=True; p=tf.paragraphs[0]
            p.alignment=PP_ALIGN.RIGHT if (c==ncol-1 and ncol==2) else PP_ALIGN.LEFT
            _set_run(p.add_run(),str(txt),size,color,bold)
    for r in range(nrow): gt.rows[r].height=Inches(row_h)
    if s.get("keyidea"): keyidea(slide,s["keyidea"])
    footer(slide,idx)


def build_legend(slide,s,idx):
    add_bg(slide); eyebrow(slide,s["eyebrow"]); title(slide,s["title"],size=27)
    items=s["legend"]; top=Inches(2.2); gap=Inches(0.3)
    pw=(CW-gap)/2; ph=Inches(1.85)
    for i,(lab,desc,col) in enumerate(items):
        r=i//2; c=i%2
        x=ML+c*(pw+gap); y=top+r*(ph+Inches(0.25))
        rrect(slide,x,y,pw,ph,fill=PANEL,rad=0.08)
        rect(slide,x,y,Inches(0.07),ph,fill=COLORMAP[col])
        textbox(slide,x+Inches(0.34),y+Inches(0.22),pw-Inches(0.6),Inches(0.4),
                [{"runs":[(lab,15,COLORMAP[col],True,False,FONT,150)]}])
        textbox(slide,x+Inches(0.34),y+Inches(0.72),pw-Inches(0.6),ph-Inches(0.9),
                [{"runs":[(desc,13,MUTED,False)],"line_spacing":1.12}])
    if s.get("keyidea"): keyidea(slide,s["keyidea"])
    footer(slide,idx)


def build_concept(slide,s,idx):
    add_bg(slide); eyebrow(slide,s["eyebrow"]); title(slide,s["title"],size=23,y=Inches(0.80),h=Inches(0.75))
    LX=Inches(0.55); LW=Inches(6.35); RX=Inches(7.15); RW=Inches(5.63)
    top_y=Inches(1.52); top_h=Inches(1.92); bot_y=Inches(3.6); bot_h=Inches(2.55)
    full_w=(RX+RW)-LX
    has_visual="visual" in s; tall=s.get("formula_tall")

    # In tall (full-height formula) mode the left column stacks a taller
    # definitions panel over a shorter code panel, so 3 terms don't overflow.
    def_h = Inches(2.44) if tall else top_h
    code_y = Inches(4.08) if tall else bot_y
    code_h = Inches(2.06) if tall else bot_h

    # DEFINITIONS (top-left)
    ix,iy,iw,ih=panel(slide,LX,top_y,LW,def_h,"IN PLAIN TERMS",ACCENT)
    textbox(slide,ix,iy,iw,ih,defs_paras(s["terms"]))

    # FORMULA (top-right; full height if tall)
    fh=(top_h+Inches(0.16)+bot_h) if tall else top_h
    fx,fy,fiw,fih=panel(slide,RX,top_y,RW,fh,"THE FORMULA",ACCENT2,fill=FORMBG)
    # formula image occupies upper part; read text below
    img_frac=0.62 if tall else 0.58
    fimg_h=int(fih*img_frac)
    place_image(slide,os.path.join(V2,f"formula_{s['formula']}.png"),fx,fy,fiw,fimg_h)
    read_y=fy+fimg_h+Inches(0.06)
    textbox(slide,fx,read_y,fiw,(fy+fih)-read_y,
            [{"runs":[("reads:  ",10.5,ACCENT2,True),(s["formula_read"],11.5,INK,False,True)],"line_spacing":1.08}],
            anchor=MSO_ANCHOR.TOP)

    # CODE (bottom-left, or full width if no visual & not tall)
    code_w=LW if (has_visual or tall) else full_w
    cx,cy,ciw,cih=panel(slide,LX,code_y,code_w,code_h,"IN THE CODE",GOOD,fill=CODEBG)
    place_image(slide,os.path.join(V2,f"code_{s['code']}.png"),cx,cy,ciw,cih)

    # VISUAL (bottom-right) when present
    if has_visual:
        vx,vy,viw,vih=panel(slide,RX,bot_y,RW,bot_h,"VISUAL",MUTED)
        place_image(slide,os.path.join(FIG,s["visual"]),vx,vy,viw,vih)

    if s.get("keyidea"): keyidea(slide,s["keyidea"])
    footer(slide,idx)


BUILDERS={"title":build_title,"content":build_content,"table":build_table,
          "image_full":build_image_full,"closing":build_title,"legend":build_legend,
          "concept":build_concept}


def main():
    for i,s in enumerate(SLIDES,1):
        slide=prs.slides.add_slide(BLANK)
        BUILDERS[s["kind"]](slide,s,i)
        if s.get("narration"):
            slide.notes_slide.notes_text_frame.text=s["narration"]
    os.makedirs(os.path.dirname(OUT_PPTX),exist_ok=True)
    prs.save(OUT_PPTX)
    print("Saved",OUT_PPTX,"·",len(SLIDES),"slides")


if __name__=="__main__":
    main()
