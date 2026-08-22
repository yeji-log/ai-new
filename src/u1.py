# -*- coding: utf-8 -*-
"""Ⅲ단원 슬라이드 1~13 : 도입 + 01 인공지능의 발전과 사회 변화"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 1. 타이틀 ──────────────────────────────
    s = D.dark(p)
    D.text(s, '고등학교 인공지능 기초  ·  Ⅲ단원', M, 1.55, CW, 0.3, size=13, bold=True,
           color=C['lime'], valign='m', spc=1.2)
    D.text(s, '인공지능의 사회적 영향', M, 1.95, 10.5, 1.15, size=50, bold=True, color=C['white'], valign='m')
    D.text(s, '인공지능이 바꾸는 삶과 진로, 그리고 우리가 함께 지켜야 할 윤리',
           M, 3.15, 10.5, 0.4, size=14.5, color=C['mutedD'], valign='m')
    for i, (n, t, sub) in enumerate([
            ('01', '인공지능의 발전과 사회 변화', '사회 변화 사례 · 사회적 문제 해결 · 직업과 진로'),
            ('02', '인공지능 윤리', '6가지 윤리적 쟁점 · 국내외 윤리 기준 · 인간과의 공존')]):
        x, w = M + i * 6.16, 5.9
        D.card(s, x, 4.15, w, 1.5, C['charcoal'], C['lineD'], 0.1)
        D.chip(s, x + 0.32, 4.45, n, 0.4, 13)
        D.text(s, t, x + 0.85, 4.42, w - 1.1, 0.4, size=16, bold=True, color=C['white'], valign='m')
        D.text(s, sub, x + 0.32, 4.98, w - 0.64, 0.5, size=10.5, color=C['mutedD'], ls=1.2)
    D.text(s, '교과서 168~197쪽  ·  총 6차시 구성', M, 6.15, CW, 0.32, size=11, color=C['dim'], valign='m')

    # ── 2. 생각에 날개 달기 ────────────────────
    s = D.light(p)
    D.head(s, '생각에 날개 달기  ·  교과서 168쪽', '인공지능이 발전하면서 우리 사회에 어떤 영향을 미치게 될까?')
    cases = [('마케팅 전문가를 꿈꾸는 학생', '오늘 아침에 자율주행 자동차를 타고 등교하면서 자율주행 자동차의 홍보 전략을 짜는 마케팅 전문가가 되고 싶다는 생각을 했어.'),
             ('스마트워치로 건강을 관리하는 할머니', '우리 할머니는 스마트워치랑 인공지능 스피커로 평소에 건강 관리를 하고 계셔. “어르신! 심장 박동 수가 평소보다 1.3배 빨라요.”'),
             ('영상 추천을 받는 학생', '인공지능과 관련된 다양한 영상을 추천해 주네? 이것도 참고해 보자!')]
    cw, cy, ch = 3.93, 2.05, 2.85
    for i, (t, d) in enumerate(cases):
        x = M + i * (cw + 0.17)
        D.card(s, x, cy, cw, ch, C['paper'] if i != 1 else C['limeTin2'], C['line'])
        D.text(s, t, x + 0.3, cy + 0.24, cw - 0.6, 0.62, size=13, bold=True, color=C['charcoal'], ls=1.15, valign='t')
        D.text(s, d, x + 0.3, cy + 0.98, cw - 0.6, ch - 1.2, size=11, color=C['body'], ls=1.3)
    D.text(s, '[발문]  “인공지능과 관련해 우리 주변에서 찾아볼 수 있는 기술이나 서비스로는 무엇이 있을까?”', M, 5.15, CW, 0.4,
           size=12, bold=True, color=C['limeDeep'], valign='m')
    D.link_btn(s, W - M - 3.3, 5.65, 3.3, '도입 동영상 보기', 'https://dtqr.kr/3EBhuQj')
    D.text(s, '인공지능이 발전하면서 우리 사회는 어떤 변화를 맞이할까?', M, 5.65, 8.0, 0.5,
           size=12, color=C['muted'], valign='m')
    D.pnum(s, 2)

    # ── 3. 미리 보는 AI ────────────────────────
    s = D.light(p)
    D.head(s, '미리 보는 AI  ·  교과서 169쪽', '자율주행 자동차가 사고를 내면, 누구의 책임일까?',
           '“그런데 얘들아, 자율주행 자동차가 사고를 내면 누구 책임일까?” — 서로 다른 세 입장이 부딪힌다.')
    who = [('인공지능 개발자', '“설계 문제는 아니에요!”', C['paper']),
           ('인공지능 운영 · 관리자', '“우리는 서비스만 제공했어요!”', C['limeTin2']),
           ('인공지능 사용자', '“제 잘못이 아니에요!”', C['paper'])]
    cw, cy, ch = 3.93, 2.05, 1.55
    for i, (t, q, fill) in enumerate(who):
        x = M + i * (cw + 0.17)
        D.card(s, x, cy, cw, ch, fill, C['line'])
        D.text(s, t, x + 0.28, cy + 0.2, cw - 0.56, 0.34, size=12.5, bold=True, color=C['charcoal'], valign='m')
        D.text(s, q, x + 0.28, cy + 0.68, cw - 0.56, 0.7, size=13, bold=True, color=C['limeDeep'], valign='m', ls=1.2)
    D.card(s, M, 3.85, CW, 0.62, C['charcoal'])
    D.text(s, '“누가 책임지실 건가요?”  —  서로가 이해할 수 있는 윤리적 설계 기준이 있으면 좋을 것 같아.',
           M + 0.4, 3.85, CW - 0.8, 0.62, size=13, bold=True, color=C['lime'], valign='m')
    D.text(s, '국내외 인공지능 윤리 기준을 참고하면서 안전한 자율주행을 위한 기준을 만들자!', M, 4.72, CW, 0.4,
           size=12, color=C['body'], valign='m')
    D.card(s, M, 5.3, CW, 1.3, C['limeTin2'], C['line'])
    D.text(s, '이 단원에서 살펴볼 것', M + 0.34, 5.48, 3, 0.32, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.text(s, '개발자 · 운영관리자 · 사용자 각자의 책임과 역할, 그리고 우리가 함께 지켜야 할 인공지능 윤리 기준을 배운다.\n(관련 내용은 02. 인공지능 윤리 — 24번 슬라이드에서 다시 다룬다.)',
           M + 0.34, 5.86, CW - 0.68, 0.65, size=11, color=C['body'], valign='t', ls=1.25)
    D.pnum(s, 3)

    # ── 4. 단원 지도 ───────────────────────────
    s = D.light(p)
    D.head(s, 'OVERVIEW', '이 단원에서 무엇을 배울까?',
           '인공지능의 발전에 따른 인간의 삶과 진로의 변화를 탐색하고, 인공지능의 다양한 측면에 대한 비판적인 자세를 바탕으로 인공지능과 관련된 윤리적 문제에서 가치관을 형성할 수 있다.')
    secs = [('01', '인공지능의 발전과 사회 변화', '170~177쪽',
             ['인공지능과 사회 변화 — 협업 · 자동화 · 맞춤형 · 생성',
              '인공지능과 사회적 문제 해결', '인공지능과 개인의 삶 · 직업의 변화',
              '인공지능 시대의 진로 탐색']),
            ('02', '인공지능 윤리', '178~193쪽',
             ['인공지능의 6가지 윤리적 쟁점', '생성형 인공지능의 신뢰성',
              '인공지능과 공존을 위한 노력', '해외 · 국내의 인공지능 윤리 기준'])]
    cw, gy, ch = 5.95, 2.2, 2.75
    for i, (n, t, pg, its) in enumerate(secs):
        x = M + i * (cw + 0.23)
        D.card(s, x, gy, cw, ch, C['paper'], C['line'])
        D.chip(s, x + 0.3, gy + 0.28, n)
        D.text(s, t, x + 0.85, gy + 0.25, cw - 1.15, 0.48, size=16, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, '교과서 ' + pg, x + 0.3, gy + 0.78, cw - 0.6, 0.26, size=9.5,
               color=C['muted'], valign='m')
        D.bullets(s, its, x + 0.3, gy + 1.12, cw - 0.6, 1.5, size=11.5, sa=7, ls=1.2)
    D.text(s, '차시 흐름', M, 5.15, 2, 0.3, size=11, bold=True, color=C['limeDeep'], valign='m')
    steps = ['1차시\n인공지능과 사회 변화', '2차시\n인공지능과 진로', '3차시\n윤리적 쟁점 ①\n신뢰성·공정성·윤리성',
             '4차시\n윤리적 쟁점 ②\n투명성·안전성·책무성', '5차시\n생성형 AI · 공존 ·\n국내외 윤리 기준', '6차시\n프로젝트 · 마무리']
    sw = 1.92
    for i, t in enumerate(steps):
        x = M + i * (sw + 0.09)
        D.card(s, x, 5.5, sw, 0.9, C['limeTin2'] if i == 5 else (C['paper'] if i % 2 else C['white']), C['line'])
        D.text(s, t, x + 0.08, 5.5, sw - 0.16, 0.9, size=9, color=C['charcoal'],
               align='c', valign='m', ls=1.2)
    D.text(s, '성취기준  ·  인공지능의 발전으로 인한 사회 변화와 사회적 문제 해결 사례를 분석하고, 인공지능 윤리 관점에서 활용 사례와 딜레마 상황을 분석할 수 있다.',
           M, 6.55, CW, 0.35, size=10.5, color=C['muted'], valign='m')
    D.pnum(s, 4)

    # ── 5. 섹션 01 ─────────────────────────────
    s = D.dark(p)
    D.text(s, '01', M, 1.75, 3, 1.6, size=96, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, '인공지능의 발전과 사회 변화', M, 3.35, 10.5, 0.85, size=34, bold=True, color=C['white'], valign='m')
    D.text(s, '교과서 170~177쪽  ·  1~2차시', M, 4.25, 6, 0.35, size=12, color=C['dim'], valign='m')
    D.bullets(s, ['인공지능의 발전으로 우리 사회에 나타난 변화 네 가지',
                  '인공지능으로 사회적 문제를 해결하려는 시도',
                  '인공지능이 개인의 삶과 직업 세계에 미치는 영향',
                  '인공지능 시대, 나의 진로를 어떻게 탐색할 것인가'],
              7.3, 2.4, 5.4, 2.6, size=13, color=C['mutedD'], bullet='▪', sa=12, ls=1.2, valign='m')
    D.text(s, '학습 목표  ·  인공지능의 발전으로 인한 사회 변화를 살펴보고 인공지능으로 해결할 수 있는 사회적 문제를 분석하며, 인공지능에 의해 변화하는 인간의 삶과 직업의 양상을 이해하고 진로를 탐색할 수 있다.',
           M, 5.45, CW, 0.5, size=11.5, color=C['lime'], valign='m', ls=1.2)
    D.pnum(s, 5, True)

    # ── 6. 인공지능과 사회 변화 ① ──────────────
    s = D.light(p)
    D.head(s, '1차시  ·  01 인공지능의 발전과 사회 변화  ·  교과서 170쪽', '인공지능은 우리 사회를 어떻게 바꾸고 있을까?',
           '방대하고 복잡한 데이터를 처리하고 분석하는 인공지능 기술의 발달은 의료 · 금융 · 예술 등 다양한 분야에 폭넓게 적용되며 우리 사회에 많은 변화를 가져왔다.')
    cw, cy, ch = 5.95, 2.05, 3.2
    D.card(s, M, cy, cw, ch, C['paper'], C['line'])
    D.pill(s, M + 0.3, cy + 0.24, 2.0, 0.34, '사례 1  인간과 AI의 협업', 10)
    D.text(s, '의료 데이터를 분석하는 인공지능', M + 0.3, cy + 0.72, cw - 0.6, 0.36, size=14, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '빅데이터를 기반으로 한 인공지능이 환자의 의료 데이터 분석이나 정밀한 수술과 같은 업무를 보조한다. 환자가 인지하지 못한 질병을 조기에 발견함으로써 의사는 환자와의 상담에 더 많은 시간을 할애할 수 있다.',
           M + 0.3, cy + 1.16, cw - 0.6, 1.2, size=11, color=C['body'], ls=1.3)
    D.text(s, '새로운 직업이 등장하거나 기존 업무가 변화하는 등 직업 세계에도 많은 변화가 나타난다.', M + 0.3, cy + 2.5, cw - 0.6, 0.6,
           size=10.5, bold=True, color=C['limeDeep'], ls=1.25)
    x2 = M + cw + 0.23
    D.card(s, x2, cy, cw, ch, C['limeTin2'], C['line'])
    D.pill(s, x2 + 0.3, cy + 0.24, 2.6, 0.34, '사례 2  업무의 자동화', 10)
    D.text(s, '생산성을 끌어올리는 자동화 · 지능화', x2 + 0.3, cy + 0.72, cw - 0.6, 0.36, size=14, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '인공지능을 이용한 자동화는 반복적이고 노동 집약적인 업무를 처리한다. 사람은 더 가치 있는 일에 집중할 수 있고, 자동화 · 지능화된 인공지능은 생산성 향상과 비용 절감이라는 경제적 가치 창출을 돕는다.',
           x2 + 0.3, cy + 1.16, cw - 0.6, 1.2, size=11, color=C['body'], ls=1.3)
    D.card(s, x2 + 0.3, cy + 2.5, cw - 0.6, 0.6, C['white'])
    D.text(s, '자동화 — 반복 작업을 사람의 개입 없이 스스로 처리   ·   지능화 — 스스로 판단하여 문제를 해결', x2 + 0.15, cy + 2.5, cw - 0.3, 0.6,
           size=9.5, bold=True, color=C['limeDeep'], align='c', valign='m', ls=1.2)
    D.text(s, '[발문]  “의료 분야 외에 사람과 인공지능이 협업할 수 있는 분야는 무엇이 있을까?”', M, 5.5, CW, 0.4,
           size=12, bold=True, color=C['limeDeep'], valign='m')
    D.text(s, '우리 주변에서 인공지능으로 자동화된 업무는 무엇이 있을지 찾아보자.', M, 5.95, CW, 0.4, size=11, color=C['muted'], valign='m')
    D.pnum(s, 6)

    # ── 7. 인공지능과 사회 변화 ② ──────────────
    s = D.light(p)
    D.head(s, '1차시  ·  교과서 171쪽', '나를 알아보는 서비스, 새로운 것을 만들어 내는 인공지능',
           '빅데이터와 인공지능의 발전으로 우리는 개인 데이터에 기반한 맞춤형 서비스를 실생활에서 쉽게 접할 수 있다.')
    cw, cy, ch = 5.95, 2.05, 3.2
    D.card(s, M, cy, cw, ch, C['paper'], C['line'])
    D.pill(s, M + 0.3, cy + 0.24, 2.6, 0.34, '사례 3  개인 맞춤형 서비스', 10)
    D.text(s, '나의 취향을 학습하는 추천 시스템', M + 0.3, cy + 0.72, cw - 0.6, 0.36, size=14, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '온라인 쇼핑 사이트는 사용자가 자주 검색하는 단어나 과거 방문 기록 등의 데이터를 활용해 좋아할 만한 제품이나 광고를 추천한다. 영상 시청 사이트도 과거 시청 정보를 이용해 맞춤형 영상을 추천해 준다.',
           M + 0.3, cy + 1.16, cw - 0.6, 1.6, size=11, color=C['body'], ls=1.3)
    x2 = M + cw + 0.23
    D.card(s, x2, cy, cw, ch, C['limeTin2'], C['line'])
    D.pill(s, x2 + 0.3, cy + 0.24, 2.9, 0.34, '사례 4  콘텐츠를 생성하는 AI', 10)
    D.text(s, '없던 것을 만들어 내는 생성형 인공지능', x2 + 0.3, cy + 0.72, cw - 0.6, 0.36, size=14, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '컴퓨터와 대화하듯 원하는 것을 말하면 인공지능은 학습한 데이터를 기반으로 적절한 답변을 제공한다. 생성형 인공지능의 발전으로 글을 쓰거나 그림을 그리는 데 드는 시간을 크게 줄일 수 있게 되었다.',
           x2 + 0.3, cy + 1.16, cw - 0.6, 1.1, size=11, color=C['body'], ls=1.3)
    D.text(s, 'StyleGAN(2018, Nvidia) — 성별 · 나이 · 민족성을 입력하면 실존하지 않는 얼굴을 무작위로 생성', x2 + 0.3, cy + 2.35, cw - 0.6, 0.7,
           size=9.5, bold=True, color=C['limeDeep'], ls=1.2)
    D.link_btn(s, x2 + 0.3, cy + 2.75, cw - 0.6, 'Random Face Generator', 'https://this-person-does-not-exist.com/en')
    D.card(s, M, 5.6, CW, 0.85, C['charcoal'])
    D.text(s, '네 가지 사례가 보여 주는 것  ·  인간과 AI의 협업 · 업무의 자동화 · 개인 맞춤형 서비스 · 새로운 콘텐츠 생성 — 인공지능은 이미 우리 삶 곳곳에 스며들어 있다.',
           M + 0.4, 5.6, CW - 0.8, 0.85, size=12, color=C['white'], valign='m', ls=1.25)
    D.pnum(s, 7)

    # ── 8. 사회적 문제 해결 ────────────────────
    s = D.light(p)
    D.head(s, '1차시  ·  교과서 172쪽', '인공지능으로 사회적 문제를 해결할 수 있을까?',
           '우리 사회에는 단순한 문제부터 인간이 오랫동안 해결하지 못한 어려운 문제까지 다양한 문제가 존재한다. 인공지능이 발전함에 따라 이를 해결하려는 시도가 이루어지고 있다.')
    D.bullets(s, ['고령화 시대의 노인 돌봄, 자연재해 · 산업 재해, 범죄 예방 — 상황 인지 · 실시간 위험 탐지 · 정밀 진단 기술',
                  '교육 격차, 환경, 식량, 교통 문제 — 데이터 분석 및 예측 기술'],
              M, 2.15, CW, 0.85, size=12, sa=8, ls=1.25)
    D.card(s, M, 3.1, CW, 3.0, C['limeTin2'], C['line'])
    D.text(s, '사회적 문제를 해결하기 위한 협력  ·  혹등고래를 지켜 낸 음향 데이터', M + 0.34, 3.3, CW - 0.68, 0.36,
           size=14, bold=True, color=C['charcoal'], valign='m')
    D.text(s, '혹등고래는 플라스틱 오염 · 서식지와 먹이 상실 · 기후 변화 · 선박 충돌 등으로 생존을 위협받고 있다. NOAA(미국 국립 해양 대기국)와 구글의 과학자들이 협력해, 14년 동안 수집한 187,000시간 이상의 음향 데이터로 혹등고래의 울음소리를 인식하는 모델을 만들었다.',
           M + 0.34, 3.72, 7.3, 1.5, size=11, color=C['body'], ls=1.3)
    D.text(s, '이 시스템으로 고래를 종합적으로 분석하고 이동을 확인해, 새로운 서식지를 발견하여 보호 구역으로 지정할 수 있었다.',
           M + 0.34, 5.15, 7.3, 0.7, size=11, bold=True, color=C['limeDeep'], ls=1.3)
    D.card(s, M + 7.9, 3.3, 3.9, 2.5, C['charcoal'])
    D.text(s, '혹등고래 울음소리 데이터', M + 8.2, 3.48, 3.3, 0.3, size=10.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '스펙트로그램(주파수-시간)으로 나타낸 소리는 일정한 패턴이 없는 비정형 데이터다.', M + 8.2, 3.82, 3.3, 0.65,
           size=9.5, color=C['mutedD'], ls=1.25)
    D.link_btn(s, M + 8.2, 4.55, 3.3, '고래 이동 경로 확인', 'https://apps-nefsc.fisheries.noaa.gov/pacm/#/humpback', dk=True)
    D.pnum(s, 8)

    # ── 9. 활동① 인공지능의 사회적 문제 해결 ──
    s = D.actbg(p)
    D.head(s, 'ACTIVITY 01  ·  교과서 173쪽', '활동 ① 인공지능의 사회적 문제 해결',
           '다양한 인공지능 기술을 살펴보고, 우리가 직면한 사회적 문제를 어떻게 해결할 수 있을지 생각해 보자.')
    D.card(s, M, 2.15, 4.0, 3.35, C['white'], C['line'])
    D.text(s, '우리 사회의 문제', M + 0.3, 2.35, 3.4, 0.3, size=12, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['자연재해 · 산업 재해', '개인 정보 유출', '정서 불안', '저출산 · 고령화',
                  '기후 변화', '가짜 뉴스', '환경 오염', '감염병 확산', '교육 격차'],
              M + 0.3, 2.72, 3.4, 1.6, size=10, sa=4, ls=1.15)
    D.card(s, M + 4.25, 2.15, 4.0, 3.35, C['white'], C['line'])
    D.text(s, '인공지능 분야 · 기술', M + 4.55, 2.35, 3.4, 0.3, size=12, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['기계학습 — 분류 · 예측 · 군집', '컴퓨터 비전 — 객체 탐지 · 세그먼테이션 · 얼굴 탐지',
                  '자연어 처리 — 언어 탐지 · 텍스트 분류 · 요약 · 번역 · 생성', '음성 — 음성 인식 · 음성 생성'],
              M + 4.55, 2.72, 3.4, 1.6, size=10, sa=6, ls=1.25)
    D.card(s, M + 8.5, 2.15, 4.23, 3.35, C['charcoal'])
    D.text(s, '진행 방법', M + 8.8, 2.35, 3.6, 0.3, size=12, bold=True, color=C['lime'], valign='m')
    D.bullets(s, ['① 사회 문제와 어울리는 AI 분야 · 기술을 짝지어 본다.', '② 그 기술을 활용한 서비스를 한 가지 정한다.',
                  '③ 필요한 대상 · AI 분야 · 사례를 조사해 발표한다.'],
              M + 8.8, 2.72, 3.6, 1.6, size=10.5, color=C['mutedD'], sa=6, ls=1.25)
    ex = [('스마트 인공지능 드론', '자연재해', '컴퓨터 비전(객체 탐지·세그먼테이션)', '화재를 감지하면 바로 매체에 신속히 알려 줌'),
          ('돌봄 인공지능 스피커', '노인, 몸이 불편한 사람', '음성 인식 · 자연어 처리 · 음성 생성', '말동무가 되어 주고 약 복용 체크, 긴급 서비스 지원'),
          ('시각 장애인 인공지능 안경', '시각 장애인', '컴퓨터 비전(객체 탐지) · 음성 생성', '주변 사물 · 장애물을 탐지해 신호나 음성으로 이동 보조')]
    ew = 3.95
    for i, (t, target, tech, d) in enumerate(ex):
        x = M + i * (ew + 0.16)
        D.card(s, x, 5.62, ew, 1.2, C['white'], C['line'])
        D.text(s, t, x + 0.22, 5.72, ew - 0.44, 0.26, size=11, bold=True, color=C['charcoal'], valign='m')
        D.text(s, '대상 — ' + target + '\n기술 — ' + tech, x + 0.22, 5.98, ew - 0.44, 0.42, size=8, color=C['limeDeep'], ls=1.2)
        D.text(s, d, x + 0.22, 6.42, ew - 0.44, 0.34, size=8, color=C['body'], ls=1.15)
    D.pnum(s, 9)

    # ── 10. 인공지능과 개인의 삶 ───────────────
    s = D.light(p)
    D.head(s, '2차시  ·  01 인공지능과 진로  ·  교과서 174쪽', '인공지능은 개인의 삶을 어떻게 바꾸는가',
           '사람과 인공지능의 협업, 업무의 자동화 같은 사회 변화는 개인의 삶과 의사 결정 과정에도 상당한 영향을 미치고 있다.')
    D.card(s, M, 2.15, 7.1, 3.4, C['paper'], C['line'])
    D.text(s, '인공지능과 개인의 삶', M + 0.34, 2.4, 4, 0.34, size=15, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['인공지능은 반복적이거나 획일화된 작업을 자동화하여 사람을 지원한다.',
                  '때로는 업무에 필요한 상황과 데이터 분석, 학습 결과를 기반으로 의사 결정을 내리기도 한다.',
                  '우리는 인공지능이 하는 일을 이해하고 관리 · 조정할 수 있어야 하며, 변화하는 기술을 활용할 수 있어야 한다.',
                  '인공지능의 처리 결과를 고려하되, 최종적인 의사 결정은 사람이 수행한다.'],
              M + 0.34, 2.9, 6.4, 2.5, size=11.5, sa=9, ls=1.3)
    x2 = M + 7.3
    D.card(s, x2, 2.15, 4.83, 3.4, C['limeTin2'])
    D.text(s, '대형 물류 센터의 인공지능 로봇', x2 + 0.3, 2.35, 4.2, 0.32, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.text(s, '인공지능 로봇은 무거운 물건을 통째로 이동시키며, 물건의 위치와 이동 경로를 스스로 판단할 수 있다.',
           x2 + 0.3, 2.75, 4.2, 0.85, size=10.5, color=C['body'], ls=1.3)
    D.card(s, x2 + 0.3, 3.7, 4.2, 1.6, C['white'])
    D.text(s, '작업자의 역할 변화', x2 + 0.5, 3.85, 3.8, 0.28, size=10.5, bold=True, color=C['limeDeep'], valign='m')
    D.text(s, '물건을 직접 옮기던 작업자는 이제 로봇을 관리하고 작업장의 전반적인 상황을 관리 · 감독하는 일에 집중하여, 물류 작업의 효율성과 정확성을 높인다.',
           x2 + 0.5, 4.15, 3.8, 1.05, size=10, color=C['body'], ls=1.25)
    D.text(s, '[발문]  “인공지능이 대신하는 일과, 사람이 계속 맡아야 할 일은 각각 무엇일까?”', M, 5.9, CW, 0.4,
           size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 10)

    # ── 11. 인공지능 시대의 직업 ───────────────
    s = D.light(p)
    D.head(s, '2차시  ·  교과서 175쪽', '인공지능 시대, 직업은 어떻게 변화할까?',
           '인공지능을 연구 · 개발하는 직종의 역할이 커지고, 여러 직업 분야 간 융합이 이루어지며, 정보 기술을 활용 · 관리하는 다양한 직업이 나타난다.')
    types = [('연구', '인공지능 기술을 연구 · 개발하는 직업', ['자율주행 소프트웨어 공학자 — 도로 상황의 객체를 인식하는 알고리즘 연구', '자연어 처리 연구원 — 언어 생성 모델 연구 · 개발']),
             ('융합과 적용', '인공지능 기술을 적용해 새 제품 · 서비스를 만드는 직업', ['자율주행 시스템 설치 기술자 — 기존 차량에 설치 · 유지보수', '자연어 검색 서비스 기획 · 개발자 — 대화형 검색 서비스 개발']),
             ('활용', '인공지능 기술 · 서비스를 자신의 업무에 활용하는 직업', ['택배 운송원 — 자율주행 기능의 도움으로 장거리 운송', '고객 상담원 — 챗봇 · 음성 비서로 문의 수집 · 분류'])]
    cw, ch = 3.93, 2.55
    for i, (n, d, exs) in enumerate(types):
        x = M + i * (cw + 0.17)
        D.card(s, x, 2.05, cw, ch, C['limeTin2'] if i == 1 else C['paper'], C['line'])
        D.text(s, n, x + 0.28, 2.22, cw - 0.56, 0.34, size=14, bold=True, color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.28, 2.6, cw - 0.56, 0.55, size=10, color=C['body'], ls=1.25)
        D.bullets(s, exs, x + 0.28, 3.2, cw - 0.56, 1.3, size=9.5, sa=6, ls=1.25)
    D.card(s, M, 4.8, CW, 1.65, C['charcoal'])
    D.text(s, 'ACTIVITY 02  ·  지진 전문 인공지능 기자 ‘퀘이크봇’', M + 0.34, 4.98, 8, 0.3, size=11.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '미국 LA 타임스가 개발한 인공지능 기자 ‘퀘이크봇(Quakebot)’은 자동화된 알고리즘으로 미국 지질조사국(USGS)이 보고하는 지진의 초기 기사를 자동 작성한다. 이후 인간 기자나 편집자가 기사를 검토하고 보도한다.',
           M + 0.34, 5.32, 9.0, 0.85, size=11, color=C['mutedD'], ls=1.3)
    D.text(s, '[발문]  “인공지능 기자와 인간 기자의 역할은 각각 무엇일까?”', M + 0.34, 6.08, 8, 0.3, size=10.5, bold=True, color=C['white'], valign='m')
    D.pnum(s, 11)

    # ── 12. 인공지능 시대의 진로 탐색 ─────────
    s = D.light(p)
    D.head(s, '2차시  ·  교과서 176쪽', '다양한 직업 속으로 들어온 인공지능과의 협업',
           '인공지능 기술과 관련해 새로운 연구 · 개발 분야가 등장하며 진로 탐색의 분야도 다양해지고 있다.')
    jobs = [('개발자', '코드에서 오류를 찾거나 최적화하는 작업으로 개발 시간을 단축한다.'),
            ('미용사', '모발 · 두피 상태, 시술 색깔, 고객 데이터를 기반으로 헤어 스타일을 추천한다.'),
            ('건축가', '견적 물량 데이터를 검증하고, CCTV 영상 처리로 현장 안전사고를 예방한다.'),
            ('경찰관', '교통사고 · 인구 · 기상 데이터를 분석해 범죄 가능성이 높은 지역의 순찰을 강화한다.'),
            ('간호사', '입원 환자 관련 업무를 음성으로 기록해 효율을 높이고 기록 누락을 방지한다.'),
            ('소방관', '연기로 시야가 없는 공간에서 센서를 장착한 로봇으로 구조 대상자의 위치를 파악한다.'),
            ('화학자', '화학 반응을 시뮬레이션하고 반응 경로를 자동 탐색해 시간과 비용을 절약한다.'),
            ('요리사', '오랫동안 수집된 재료 데이터를 학습해 새로운 맛의 조합을 제안받는다.')]
    cw, ch = 2.92, 1.42
    for i, (t, d) in enumerate(jobs):
        x = M + (i % 4) * (cw + 0.13)
        y = 2.05 + (i // 4) * (ch + 0.15)
        D.card(s, x, y, cw, ch, C['limeTin2'] if i % 2 else C['paper'], C['line'])
        D.text(s, t, x + 0.22, y + 0.16, cw - 0.44, 0.32, size=13, bold=True, color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.22, y + 0.52, cw - 0.44, 0.85, size=9.5, color=C['body'], ls=1.2)
    D.text(s, '[발문]  “내가 희망하는 직업에서 인공지능은 어떤 도움을 줄 수 있을까?”', M, 5.25, CW, 0.4,
           size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 12)

    # ── 13. 활동 · 인공지능과 진로 탐색 ───────
    s = D.actbg(p)
    D.head(s, 'ACTIVITY  ·  교과서 177쪽', '활동 ③ 인공지능과 진로 탐색',
           '일상생활에서 체험한 인공지능 기술을 떠올려 보고, 미래의 내 직업에서 인공지능을 어떻게 활용할지 그려 보자.')
    D.card(s, M, 2.15, 5.9, 2.35, C['white'], C['line'])
    D.text(s, '1  일상 속 인공지능 체험', M + 0.3, 2.35, 5, 0.32, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['학교 — 자료 조사에 필요한 영어 문서를 번역 프로그램으로 읽었다.',
                  '가정 — 등교 준비를 하며 AI 스피커에 날씨와 뉴스를 물어보았다.',
                  '여가 — 자기 전 추천 시스템이 추천해 주는 영상을 시청하였다.'],
              M + 0.3, 2.75, 5.5, 1.6, size=10.5, sa=6, ls=1.25)
    D.card(s, M + 6.15, 2.15, 6.58, 2.35, C['white'], C['line'])
    D.text(s, '2  희망 직업 포트폴리오 — 핑거형 비주얼 씽킹', M + 6.45, 2.35, 6, 0.32, size=12.5, bold=True, color=C['charcoal'], valign='m')
    fingers = ['엄지 — 미래 직업이 하는 일', '집게 — AI의 도움을 받을 수 있는 일', '가운데 — 내가 할 수 있는 일',
               '약지 — 필요한 적성 · 흥미', '새끼 — 관련 학과 · 자격']
    D.bullets(s, ['A4 용지에 손을 대고 따라 그린 뒤, 손가락마다 아래 내용을 적는다.'] + fingers,
              M + 6.45, 2.75, 6.0, 1.6, size=10, sa=4, ls=1.2)
    D.card(s, M, 4.7, CW, 1.75, C['white'], C['line'])
    D.text(s, '참고 사이트', M + 0.34, 4.9, 3, 0.3, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.bullets(s, ['CLOVA X (clova-x.naver.com)  ·  구글 제미니 (gemini.google.com)  ·  챗GPT (chat.openai.com)  ·  뤼튼 (wrtn.ai)',
                  '커리어넷 (career.go.kr)  ·  My next move (mynextmove.org)'],
              M + 0.34, 5.28, CW - 0.68, 0.9, size=10.5, sa=6, ls=1.3)
    D.pnum(s, 13)
