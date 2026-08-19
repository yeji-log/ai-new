# -*- coding: utf-8 -*-
"""공통 디자인 시스템 — 차콜 + 라임"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.oxml.ns import qn
from lxml import etree

C = dict(
    ink="1C2127", charcoal="22272E", slate="2D343D", slate2="39424C",
    lime="A3E635", limeDeep="4D7C0F", limeMid="65A30D",
    limeTint="F7FEE7", limeTin2="ECFCCB",
    white="FFFFFF", paper="F5F6F7", line="E2E5E8", lineD="3A424B",
    body="4A5157", muted="8C949B", mutedD="AEB6BE", amber="D97706",
    dim="6B747D", gray="5A636C", olive="2F3B15",
)
F = "Malgun Gothic"
FN = "Arial"
W, H, M = 13.333, 7.5, 0.6
CW = W - M * 2

_rgb = lambda h: RGBColor.from_string(h)
I = Inches


def new_deck():
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    return prs


def _blank(prs, bg):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = _rgb(bg)
    return s


def light(prs): return _blank(prs, C['white'])
def actbg(prs): return _blank(prs, C['limeTint'])
def dark(prs):  return _blank(prs, C['ink'])


# ── 텍스트 ──────────────────────────────────────────────
def _style_run(r, size, bold, color, font, italic=False, spc=None, url=None):
    f = r.font
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = _rgb(color)
    f.name = font
    rPr = r._r.get_or_add_rPr()
    for tag in ('a:ea', 'a:cs'):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set('typeface', font)
    if spc:
        rPr.set('spc', str(int(spc * 100)))
    if url:
        r.hyperlink.address = url


def _style_para(p, align, ls, sa, bullet, indent_lvl=0):
    if align:
        p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[align]
    if ls:
        p.line_spacing = ls
    if sa:
        p.space_after = Pt(sa)
    pPr = p._p.get_or_add_pPr()
    for t in ('a:buNone', 'a:buChar', 'a:buFont', 'a:buAutoNum'):
        for e in pPr.findall(qn(t)):
            pPr.remove(e)
    if bullet:
        pPr.set('marL', '160020')
        pPr.set('indent', '-160020')
        bf = etree.SubElement(pPr, qn('a:buFont')); bf.set('typeface', 'Arial')
        bc = etree.SubElement(pPr, qn('a:buChar')); bc.set('char', bullet if isinstance(bullet, str) else '•')
    else:
        pPr.set('marL', '0'); pPr.set('indent', '0')
        etree.SubElement(pPr, qn('a:buNone'))


def tb(slide, x, y, w, h, valign='t'):
    box = slide.shapes.add_textbox(I(x), I(y), I(w), I(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE, 'b': MSO_ANCHOR.BOTTOM}[valign]
    return box, tf


def text(slide, s, x, y, w, h, size=12, bold=False, color=None, font=None,
         align='l', valign='t', ls=None, italic=False, spc=None, url=None):
    color = color or C['body']; font = font or F
    box, tf = tb(slide, x, y, w, h, valign)
    lines = s.split('\n') if isinstance(s, str) else s
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        _style_para(p, align, ls, None, None)
        r = p.add_run(); r.text = ln
        _style_run(r, size, bold, color, font, italic, spc, None)
        r.font.underline = False
    if url:
        box.click_action.hyperlink.address = url
    return box


def rich(slide, segs, x, y, w, h, size=12, color=None, font=None,
         align='l', valign='t', ls=None, sa=None, bullet=None):
    """segs: list of dict(t=, b=, color=, size=, font=, italic=, br=True→다음은 새 문단)"""
    color = color or C['body']; font = font or F
    box, tf = tb(slide, x, y, w, h, valign)
    p = tf.paragraphs[0]
    _style_para(p, align, ls, sa, bullet)
    for i, sg in enumerate(segs):
        r = p.add_run(); r.text = sg['t']
        _style_run(r, sg.get('size', size), sg.get('b', False), sg.get('color', color),
                   sg.get('font', font), sg.get('italic', False), None, sg.get('url'))
        if sg.get('br') and i < len(segs) - 1:
            p = tf.add_paragraph()
            _style_para(p, align, ls, sa, bullet)
    return box


def bullets(slide, items, x, y, w, h, size=11.5, color=None, font=None,
            ls=1.25, sa=6, bullet=True, bold=False, align='l', valign='t'):
    return rich(slide, [dict(t=t, br=True, b=bold) for t in items], x, y, w, h,
                size=size, color=color, font=font, align=align, valign=valign,
                ls=ls, sa=sa, bullet=('•' if bullet is True else bullet) if bullet else None)


# ── 도형 ────────────────────────────────────────────────
def _sh(slide, kind, x, y, w, h, fill=None, linec=None, lw=0.75, adj=None):
    sp = slide.shapes.add_shape(kind, I(x), I(y), I(w), I(h))
    sp.shadow.inherit = False
    if adj is not None and len(sp.adjustments):
        sp.adjustments[0] = adj
    if fill:
        sp.fill.solid(); sp.fill.fore_color.rgb = _rgb(fill)
    else:
        sp.fill.background()
    if linec:
        sp.line.color.rgb = _rgb(linec); sp.line.width = Pt(lw)
    else:
        sp.line.fill.background()
    sp.text_frame.word_wrap = True
    return sp


def card(slide, x, y, w, h, fill=None, border=None, radius=0.09):
    fill = fill or C['paper']
    m = min(w, h)
    return _sh(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, fill,
               border, 0.75, min(0.5, radius / m) if m else 0.1)


def rect(slide, x, y, w, h, fill=None, border=None, lw=1.0):
    return _sh(slide, MSO_SHAPE.RECTANGLE, x, y, w, h, fill, border, lw)


def pill(slide, x, y, w, h, s, size=10.5, fill=None, color=None, font=None):
    _sh(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, fill or C['limeTin2'], None, 0, 0.5)
    text(slide, s, x, y, w, h, size=size, bold=True, color=color or C['limeDeep'],
         font=font or F, align='c', valign='m')


def chip(slide, x, y, s, size=0.42, fs=13.5, fill=None, color=None):
    _sh(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, size, size, fill or C['lime'], None, 0, 0.28)
    text(slide, s, x, y, size, size, size=fs, bold=True, color=color or C['ink'],
         font=FN, align='c', valign='m')


def oval(slide, cx, cy, r, s, fill=None, border=None, color=None, fs=12, lw=1.5):
    _sh(slide, MSO_SHAPE.OVAL, cx - r, cy - r, r * 2, r * 2, fill or C['white'],
        border or C['charcoal'], lw)
    text(slide, s, cx - r, cy - r, r * 2, r * 2, size=fs, bold=True,
         color=color or C['charcoal'], font=FN, align='c', valign='m')


def conn(slide, x1, y1, x2, y2, color=None, lw=1.25, dash=None):
    cn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x1), I(y1), I(x2), I(y2))
    cn.line.color.rgb = _rgb(color or C['muted'])
    cn.line.width = Pt(lw)
    if dash:
        cn.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    return cn


def puzzle(slide, x, y, cell, vals, fill=None, blank=None, border=None, fs=13, color=None):
    for i, v in enumerate(vals):
        r, c = divmod(i, 3)
        rect(slide, x + c * cell, y + r * cell, cell, cell,
             (fill or C['white']) if v else (blank or C['limeTin2']),
             border or C['slate2'], 1.0)
        if v:
            text(slide, str(v), x + c * cell, y + r * cell, cell, cell, size=fs, bold=True,
                 color=color or C['charcoal'], font=FN, align='c', valign='m')


# ── 페이지 요소 ─────────────────────────────────────────
def head(slide, kicker, title, lead=None, dk=False, ts=27):
    text(slide, kicker, M, 0.38, CW, 0.26, size=11.5, bold=True,
         color=C['lime'] if dk else C['limeMid'], valign='m', spc=0.6)
    text(slide, title, M, 0.66, CW, 0.62, size=ts, bold=True,
         color=C['white'] if dk else C['charcoal'], valign='m')
    if lead:
        text(slide, lead, M, 1.30, CW, 0.52, size=13,
             color=C['mutedD'] if dk else C['body'], valign='t', ls=1.25)


UNIT = 'Ⅰ. 인공지능의 이해'   # build 스크립트에서 단원명을 바꿔 쓴다


def pnum(slide, n, dk=False):
    col = C['dim'] if dk else C['muted']
    text(slide, UNIT, M, 6.92, 4, 0.3, size=9, color=col, valign='m')
    text(slide, str(n), W - M - 1.2, 6.92, 1.2, 0.3, size=10.5, bold=True, color=col,
         font=FN, align='r', valign='m')


def link_btn(slide, x, y, w, label, url, dk=False):
    h = 0.44
    btn = _sh(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, C['lime'], None, 0, 0.5)
    btn.click_action.hyperlink.address = url
    text(slide, label + '  →', x, y, w, h, size=11.5, bold=True, color=C['ink'],
         align='c', valign='m', url=url)
    text(slide, url, x - 0.6, y + h + 0.05, w + 1.2, 0.24, size=8.5,
         color=C['mutedD'] if dk else C['muted'], font=FN, align='c', valign='m', url=url)
