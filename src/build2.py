# -*- coding: utf-8 -*-
"""Ⅱ단원 「인공지능과 학습」 빌드 스크립트"""
import sys
from pptx.util import Pt
from pptx.oxml.ns import qn
from lxml import etree

import deck as D
D.UNIT = 'Ⅱ. 인공지능과 학습'

import t1, t2, t3, t4, t5, t6, t7
from notes2 import NOTES

p = D.new_deck()
for m in (t1, t2, t3, t4, t5, t6, t7):
    m.build(p)


# ── 발표자 노트(대본) 삽입 ──────────────────────────────
def set_notes(slide, body):
    tf = slide.notes_slide.notes_text_frame
    tf.clear()
    lines = body.strip().split('\n')
    for i, ln in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        run = para.add_run()
        run.text = ln
        f = run.font
        f.size = Pt(11)
        f.name = D.F
        f.bold = ln.startswith('[') or ln.startswith('▶')
        rPr = run._r.get_or_add_rPr()
        for tag in ('a:ea', 'a:cs'):
            el = rPr.find(qn(tag))
            if el is None:
                el = etree.SubElement(rPr, qn(tag))
            el.set('typeface', D.F)


for i, slide in enumerate(p.slides, start=1):
    if i in NOTES:
        set_notes(slide, NOTES[i])

p.core_properties.title = '인공지능과 학습 — Ⅱ단원 수업 자료'
p.core_properties.subject = '고등학교 인공지능 기초 Ⅱ단원 (교과서 58~166쪽)'
p.core_properties.comments = '슬라이드별 수업 대본은 발표자 노트에 포함되어 있습니다.'

out = sys.argv[1]
p.save(out)
print('slides:', len(p.slides._sldIdLst))
print('notes :', sum(1 for s in p.slides if s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip()))
print('saved :', out)
