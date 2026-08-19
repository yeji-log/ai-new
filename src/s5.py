# -*- coding: utf-8 -*-
"""슬라이드 30~38 : 03 지식의 표현과 추론"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 30. 섹션 03 ────────────────────────────
    s = D.dark(p)
    D.text(s, '03', M, 1.75, 3, 1.6, size=96, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, '지식의 표현과 추론', M, 3.35, 8, 0.85, size=38, bold=True, color=C['white'], valign='m')
    D.text(s, '교과서 42~51쪽  ·  6차시', M, 4.25, 6, 0.35, size=12, color=C['dim'], valign='m')
    D.bullets(s, ['추론의 개념과 과정 — 연역적 추론',
                  '지식 표현 방법 — 명제 논리 · 술어 논리 · 규칙 · 의미망 · 지식 그래프',
                  '인공지능 추론 시스템과 전문가 시스템',
                  '전문가 시스템의 한계, 그리고 기계학습으로'],
              7.3, 2.4, 5.4, 2.6, size=13, color=C['mutedD'], bullet='▪', sa=12, ls=1.2, valign='m')
    D.text(s, '학습 목표  ·  규칙과 사실을 활용하여 지식을 표현하고, 새로운 지식을 추론하여 생성할 수 있다.',
           M, 5.45, CW, 0.5, size=11.5, color=C['lime'], valign='m')
    D.pnum(s, 30, True)

    # ── 31. 과일 바구니 퍼즐 ───────────────────
    s = D.light(p)
    D.head(s, '6차시  ·  무엇을 배울까?  ·  교과서 42쪽',
           '오늘의 질문 — 이미 아는 것에서 새로운 것을 알아낼 수 있을까?',
           '네 개의 바구니가 있고, 각 바구니에는 사과 · 바나나 · 오렌지 · 체리 중 한 가지가 들어 있다. 힌트만 보고 답을 맞혀 보자.')
    D.card(s, M, 2.2, 6.3, 3.05, C['paper'], C['line'])
    D.text(s, '힌트', M + 0.32, 2.4, 2, 0.32, size=12.5, bold=True, color=C['limeDeep'], valign='m')
    D.bullets(s, ['❶번 바구니에는 오렌지가 들어 있지 않습니다.',
                  '❷번 바구니에는 바나나가 들어 있습니다.',
                  '사과는 ❶번 바구니 또는 ❸번 바구니에 들어 있습니다.',
                  '❹번 바구니에는 바나나가 들어 있지 않습니다.',
                  '체리는 ❶번 또는 ❹번 바구니에 들어 있습니다.',
                  '❸번 바구니에는 오렌지가 들어 있습니다.'],
              M + 0.32, 2.78, 5.7, 2.3, size=11.5, sa=6, ls=1.2)
    D.card(s, 7.25, 2.2, 5.48, 3.05, C['limeTin2'], C['line'])
    D.text(s, '바구니에 무엇이 들어 있을까?', 7.55, 2.4, 4, 0.32, size=12.5, bold=True,
           color=C['charcoal'], valign='m')
    for i, t in enumerate(['❶', '❷', '❸', '❹']):
        x = 7.6 + i * 1.28
        D.card(s, x, 2.85, 1.12, 1.5, C['white'])
        D.text(s, t, x, 2.95, 1.12, 0.4, size=17, bold=True, color=C['limeDeep'],
               align='c', valign='m')
        D.text(s, '?', x, 3.4, 1.12, 0.8, size=26, bold=True, font=FN, color=C['line'],
               align='c', valign='m')
    D.text(s, '힌트 ❻ 과 ❸ 을 먼저 맞춰 보면 나머지가 하나씩 정해진다.', 7.6, 4.5, 4.9, 0.5,
           size=10.5, color=C['muted'], valign='m')
    D.card(s, M, 5.45, CW, 1.1, C['charcoal'])
    D.text(s, '인공지능 연구자들은 “지식을 어떻게 컴퓨터에 저장하고 활용할까”에 관심을 가졌고, 컴퓨터가 사실로부터 새로운 결론을 논리적으로 이끌어 내는 추론 시스템을 개발해 왔다.',
           M + 0.4, 5.45, CW - 0.8, 1.1, size=12.5, bold=True, color=C['lime'], valign='m', ls=1.25)
    D.pnum(s, 31)

    # ── 32. 추론이란 ───────────────────────────
    s = D.light(p)
    D.head(s, '6차시  ·  교과서 43쪽', '추론이란 — 알고 있는 것에서 새로운 것을 이끌어 내기',
           '추론은 어떠한 판단을 근거로 삼아 다른 판단을 이끌어 내는 것으로, 인간의 지능에서 가장 핵심적인 기능이다.')
    D.card(s, M, 2.2, 5.6, 2.5, C['paper'], C['line'])
    D.text(s, '①  철학과 논리학에서의 연역적 추론 — 삼단 논법', M + 0.32, 2.4, 5, 0.32,
           size=12, bold=True, color=C['charcoal'], valign='m')
    for i, (k, v) in enumerate([('대전제', '인간은 죽는다.'), ('소전제', '소크라테스는 인간이다.'),
                                ('결론', '소크라테스는 죽는다.')]):
        y = 2.82 + i * 0.58
        last = (i == 2)
        D.card(s, M + 0.32, y, 4.95, 0.48, C['lime'] if last else C['white'])
        D.text(s, k, M + 0.5, y, 1.1, 0.48, size=10.5, bold=True,
               color=C['ink'] if last else C['muted'], valign='m')
        D.text(s, v, M + 1.6, y, 3.5, 0.48, size=12, bold=last,
               color=C['ink'] if last else C['body'], valign='m')
    D.text(s, '아리스토텔레스 논리학의 삼단 논법 — 대전제 · 소전제 · 결론', M + 0.32, 4.4, 5, 0.3,
           size=9.5, color=C['muted'], valign='m')
    D.card(s, 6.55, 2.2, 6.18, 2.5, C['charcoal'])
    D.text(s, '②  인공지능에서의 연역적 추론', 6.87, 2.4, 5, 0.32, size=12, bold=True,
           color=C['lime'], valign='m')
    flow = [('지식(규칙)\n베이스', 'if A, then B\nif B, then F'), ('새로운\n사실 입력', 'A 를 입력한다'),
            ('논리적\n추론 규칙', '지식 베이스와 비교'), ('추론된\n결과 출력', 'F 라고 답한다')]
    for i, (t, v) in enumerate(flow):
        x = 6.87 + i * 1.46
        last = (i == 3)
        D.card(s, x, 2.82, 1.3, 1.35, C['lime'] if last else C['slate'])
        D.text(s, t, x + 0.06, 2.9, 1.18, 0.52, size=9.5, bold=True,
               color=C['ink'] if last else C['lime'], align='c', valign='m', ls=1.1)
        D.text(s, v, x + 0.06, 3.45, 1.18, 0.62, size=9, font=FN,
               color=C['ink'] if last else C['mutedD'], align='c', ls=1.2)
        if i < 3:
            D.text(s, '→', x + 1.3, 2.82, 0.16, 1.35, size=12, bold=True, font=FN,
                   color=C['lime'], align='c', valign='m')
    D.text(s, 'A를 넣었을 뿐인데 F가 나온다 — 지식 베이스에 저장된 논리 표현을 따라간 결과이다.',
           6.87, 4.25, 5.5, 0.34, size=10, color=C['mutedD'], valign='m')
    D.card(s, M, 4.95, CW, 1.6, C['limeTin2'], C['line'])
    D.text(s, '지식의 추론 과정', M + 0.35, 5.12, 3, 0.32, size=12.5, bold=True,
           color=C['charcoal'], valign='m')
    D.bullets(s, ['① 정제된 형태의 지식이 저장된 지식 베이스가 있다.',
                  '② 새로운 사실(지식)이 들어오면, 지식 베이스의 기존 지식을 기반으로 논리적 추론 규칙을 적용하여 새로운 사실 · 지식을 생성한다.'],
              M + 0.35, 5.5, CW - 0.7, 0.85, size=12, bullet=False, sa=6, ls=1.25)
    D.pnum(s, 32)

    # ── 33. 지식 표현 5가지 ────────────────────
    s = D.light(p)
    D.head(s, '6차시  ·  교과서 44쪽', '컴퓨터는 지식을 어떻게 표현할까?',
           '논리 · 규칙 등을 이용해 지식을 기호화하여 저장하고, 이를 통해 새로운 사실을 추론해 낸다.')
    items = [('1', '명제 논리', '기호를 사용하여 명제를 표현하는 방법', 'A : 비가 온다.\nB : 습도가 높아진다.\nA → B'),
             ('2', '술어 논리', '술어와 변수를 사용하여 개체와 속성, 관계를 표현', '∀x, 인간(x)\n→ 죽는다(x)'),
             ('3', '규칙', '조건과 행동을 서술하는 표현 방법', 'IF 신호등이 녹색불이다\nTHEN 횡단보도를 건넌다'),
             ('4', '의미망', '거미줄과 같은 구조로 개념 간의 관계를 나타내는 표현 방법', '고양이 —is a→ 포유동물\n포유동물 —has→ 척추'),
             ('5', '지식 그래프', '실제 세상의 사실과 관계를 그래프 형식으로 표현', '이순신 —발명→ 거북선\n이순신 —참전→ 임진왜란')]
    cw, gy, ch = 2.32, 2.15, 3.35
    for i, (n, t, d, ex) in enumerate(items):
        x = M + i * (cw + 0.13)
        odd = i % 2
        D.card(s, x, gy, cw, ch, C['paper'] if odd else C['limeTin2'], C['line'])
        D.chip(s, x + 0.26, gy + 0.26, n, 0.38, 12,
               C['charcoal'] if odd else C['lime'], C['lime'] if odd else C['ink'])
        D.text(s, t, x + 0.26, gy + 0.76, cw - 0.52, 0.4, size=14.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.26, gy + 1.2, cw - 0.52, 1.0, size=10.5, color=C['body'], ls=1.3)
        D.card(s, x + 0.26, gy + 2.28, cw - 0.52, 0.85, C['white'])
        D.text(s, ex, x + 0.36, gy + 2.28, cw - 0.72, 0.85, size=9, font=FN,
               color=C['charcoal'], valign='m', ls=1.25)
    D.card(s, M, 5.72, CW, 0.85, C['charcoal'])
    D.rich(s, [dict(t='술어 논리 한정자    ', b=True, color=C['lime']),
               dict(t='∀ : 모든(전칭 기호)        ∃ : 어떤(존재 기호)        예)  ∀x : 모든 x에 대하여,   ∃y : 어떤 y에 대하여', color=C['white'])],
           M + 0.4, 5.72, CW - 0.8, 0.85, size=12, valign='m')
    D.pnum(s, 33)

    # ── 34. 명제 논리 · 술어 논리 ─────────────
    s = D.light(p)
    D.head(s, '6차시  ·  교과서 44~45쪽', '명제 논리와 술어 논리 자세히 보기',
           '명제 = 참 또는 거짓을 판별할 수 있는 문장. 기호로 표현하고 논리 연산으로 결합한다.')
    D.card(s, M, 2.15, 6.3, 4.4, C['paper'], C['line'])
    D.text(s, '명제 논리', M + 0.32, 2.35, 3, 0.36, size=15, bold=True, color=C['charcoal'], valign='m')
    for i, (k, v) in enumerate([('A', '비가 온다.'), ('B', '습도가 높아진다.'), ('C', '나는 우산을 가지고 있다.')]):
        x = M + 0.32 + i * 1.98
        D.card(s, x, 2.78, 1.85, 0.78, C['white'])
        D.text(s, k, x + 0.12, 2.86, 0.5, 0.3, size=13, bold=True, font=FN,
               color=C['limeDeep'], valign='m')
        D.text(s, v, x + 0.12, 3.14, 1.62, 0.34, size=9.5, color=C['body'], valign='m')
    for i, (op, mean, kind) in enumerate([('NOT A', '비가 오지 않는다.', '논리 부정'),
                                          ('A AND B', '비가 오고 습도가 높아진다.', '논리곱'),
                                          ('A OR C', '비가 오거나 나는 우산을 가지고 있다.', '논리합'),
                                          ('A → B', '비가 오면 습도가 높아진다.', '조건(함축)')]):
        y = 3.72 + i * 0.66
        D.card(s, M + 0.32, y, 5.65, 0.56, C['white'])
        D.text(s, op, M + 0.5, y, 1.15, 0.56, size=11.5, bold=True, font=FN,
               color=C['limeDeep'], valign='m')
        D.text(s, mean, M + 1.7, y, 3.15, 0.56, size=11, color=C['body'], valign='m')
        D.text(s, kind, M + 4.85, y, 1.0, 0.56, size=9.5, color=C['muted'], align='r', valign='m')
    D.card(s, 7.25, 2.15, 5.48, 4.4, C['charcoal'])
    D.text(s, '술어 논리', 7.57, 2.35, 3, 0.36, size=15, bold=True, color=C['lime'], valign='m')
    D.text(s, '문장을 주어와 술부로 나누고 변수와 한정자를 도입해, 명제 논리보다 훨씬 간결하고 풍부하게 표현한다.',
           7.57, 2.75, 4.9, 0.6, size=11, color=C['mutedD'], ls=1.3)
    D.card(s, 7.57, 3.42, 4.85, 0.62, C['slate'])
    D.text(s, '∀x,  인간(x)  →  죽는다(x)', 7.57, 3.42, 4.85, 0.62, size=15, bold=True, font=FN,
           color=C['white'], align='c', valign='m')
    for i, (k, v) in enumerate([('사실', '인간(소크라테스)'), ('규칙 적용', '∀x, 인간(x) → 죽는다(x)'),
                                ('추론 결과', '죽는다(소크라테스)')]):
        y = 4.22 + i * 0.6
        last = (i == 2)
        D.card(s, 7.57, y, 4.85, 0.5, C['lime'] if last else C['slate'])
        D.text(s, k, 7.75, y, 1.15, 0.5, size=10, bold=True,
               color=C['ink'] if last else C['lime'], valign='m')
        D.text(s, v, 8.9, y, 3.3, 0.5, size=11, bold=last, font=FN,
               color=C['ink'] if last else C['white'], valign='m')
    D.text(s, '→ 논리식에 따라 “소크라테스는 죽는다”라는 결론을 이끌어 냈다.', 7.57, 6.0, 4.9, 0.4,
           size=10.5, color=C['mutedD'], valign='m')
    D.pnum(s, 34)

    # ── 35. 규칙 · 의미망 · 지식 그래프 ───────
    s = D.light(p)
    D.head(s, '6차시  ·  교과서 45~46쪽', '규칙 · 의미망 · 지식 그래프',
           '조건과 행동으로 쓰는 규칙, 개념을 잇는 의미망, 실제 세상의 사실을 잇는 지식 그래프.')
    D.card(s, M, 2.15, 4.1, 4.4, C['limeTin2'], C['line'])
    D.text(s, '규칙', M + 0.3, 2.35, 2, 0.36, size=15, bold=True, color=C['charcoal'], valign='m')
    D.card(s, M + 0.3, 2.78, 3.5, 0.5, C['white'])
    D.text(s, 'IF  <조건>   THEN  <행동>', M + 0.3, 2.78, 3.5, 0.5, size=12, bold=True, font=FN,
           color=C['limeDeep'], align='c', valign='m')
    for i, (cond, act) in enumerate([('IF 눈이 충혈되었다.\nAND 눈을 깜빡일 때 통증이 느껴진다.', 'THEN 결막염 진단을 한다.'),
                                     ('IF 눈물의 양이 적다.\nOR 눈에 피로감을 느낀다.', 'THEN 인공 눈물을 처방한다.')]):
        y = 3.45 + i * 1.02
        D.card(s, M + 0.3, y, 3.5, 0.9, C['white'])
        D.text(s, cond, M + 0.45, y + 0.08, 3.2, 0.5, size=9.5, color=C['body'], ls=1.2)
        D.text(s, act, M + 0.45, y + 0.56, 3.2, 0.28, size=10, bold=True,
               color=C['limeDeep'], valign='m')
    D.text(s, '규칙의 유형 — 생산 규칙 · 연쇄 규칙\n제약 조건 규칙 · 변환 규칙', M + 0.3, 5.6, 3.5, 0.7,
           size=10, color=C['muted'], ls=1.25)

    D.card(s, 5.05, 2.15, 3.75, 4.4, C['paper'], C['line'])
    D.text(s, '의미망 (semantic network)', 5.35, 2.35, 3.2, 0.36, size=13, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '단어나 개념 간의 관계를 다이어그램으로 표현한다. 언어 이해 · 정보 검색 · 자연어 처리에 쓰인다.',
           5.35, 2.72, 3.2, 0.6, size=10, color=C['body'], ls=1.25)
    SN = {'동물': (6.9, 3.65), '포유동물': (6.9, 4.6), '고양이': (5.85, 5.5),
          '고래': (7.9, 5.5), '척추': (5.6, 4.02)}
    for u, v, lb in [('포유동물', '동물', 'is an'), ('고양이', '포유동물', 'is a'),
                     ('고래', '포유동물', 'is a'), ('포유동물', '척추', 'has')]:
        D.conn(s, SN[u][0], SN[u][1], SN[v][0], SN[v][1], C['muted'], 1.25)
        mx, my = (SN[u][0] + SN[v][0]) / 2, (SN[u][1] + SN[v][1]) / 2
        D.text(s, lb, mx - 0.32, my - 0.13, 0.64, 0.26, size=7.5, font=FN,
               color=C['limeDeep'], align='c', valign='m')
    for k, (cx, cy) in SN.items():
        on = (k == '포유동물')
        D.card(s, cx - 0.48, cy - 0.19, 0.96, 0.38, C['charcoal'] if on else C['white'],
               C['slate2'], 0.19)
        D.text(s, k, cx - 0.48, cy - 0.19, 0.96, 0.38, size=9, bold=True,
               color=C['lime'] if on else C['charcoal'], align='c', valign='m')
    D.text(s, '개념과 아이디어를 연결하는 데 초점', 5.35, 6.1, 3.2, 0.3, size=9.5, bold=True,
           color=C['limeDeep'], valign='m')

    D.card(s, 9.05, 2.15, 3.68, 4.4, C['charcoal'])
    D.text(s, '지식 그래프 (knowledge graph)', 9.35, 2.35, 3.2, 0.36, size=13, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '실제 세계의 사물 · 사건 · 인물의 관계를 노드와 간선으로 저장한다. 질문에 답하거나 진위를 확인하는 데 쓰인다.',
           9.35, 2.72, 3.1, 0.6, size=10, color=C['mutedD'], ls=1.25)
    KN = {'이순신': (10.35, 3.72), '거북선': (9.72, 4.62), '조선': (11.55, 4.28),
          '임진왜란': (10.35, 5.42), '일본': (11.95, 5.05)}
    for u, v, lb in [('이순신', '거북선', '발명'), ('이순신', '조선', '국적'),
                     ('이순신', '임진왜란', '참전'), ('일본', '임진왜란', '침략')]:
        D.conn(s, KN[u][0], KN[u][1], KN[v][0], KN[v][1], C['gray'], 1.25)
        mx, my = (KN[u][0] + KN[v][0]) / 2, (KN[u][1] + KN[v][1]) / 2
        D.text(s, lb, mx - 0.3, my - 0.13, 0.6, 0.26, size=7.5, color=C['lime'],
               align='c', valign='m')
    for k, (cx, cy) in KN.items():
        on = (k == '이순신')
        D.card(s, cx - 0.48, cy - 0.19, 0.96, 0.38, C['lime'] if on else C['slate'], None, 0.19)
        D.text(s, k, cx - 0.48, cy - 0.19, 0.96, 0.38, size=9, bold=True,
               color=C['ink'] if on else C['white'], align='c', valign='m')
    D.text(s, '실제 세상의 사실과 관계를 나타내는 데 초점', 9.35, 6.1, 3.1, 0.3, size=9.5,
           bold=True, color=C['lime'], valign='m')
    D.pnum(s, 35)

    # ── 36. 활동 5 ─────────────────────────────
    s = D.actbg(p)
    D.head(s, '활동 5  ·  탐색 · 분석 · 발표  ·  교과서 47쪽', '지식을 표현하고 추론해 보기',
           '배운 다섯 가지 표현 방법 중 규칙 · 명제 논리 · 의미망 · 술어 논리를 직접 만들어 보자.')
    tasks = [('1', 'IF-THEN 규칙 만들기', 'IF  비가 온다.\nTHEN  우산을 챙긴다.', '규칙을 두 개 이상 만들어 보자.'),
             ('2', '복합 명제 만들기', 'P 수업을 듣는다.\nQ 식사를 한다.\nR 집에 간다.', 'NOT P / P AND Q\nP OR Q / P → R'),
             ('3', '의미망으로 표현하기', '자전거 —is a→ 이동 수단\n버스 —is a→ 이동 수단\n버스 —has→ 바퀴', '주변 사물로 의미망을 그려 보자.'),
             ('4', '삼단 논법 추론하기', '∀x, 인간(x)\n→ 죽음을 피할 수 없다(x)\n인간(소크라테스)', '변수 x에 소크라테스를 대입해\n결론을 써 보자.')]
    cw, gy, ch = 2.92, 2.2, 3.5
    for i, (n, t, ex, note) in enumerate(tasks):
        x = M + i * (cw + 0.15)
        D.card(s, x, gy, cw, ch, C['white'], C['line'])
        D.chip(s, x + 0.28, gy + 0.28, n, 0.4)
        D.text(s, t, x + 0.28, gy + 0.8, cw - 0.56, 0.65, size=13.5, bold=True,
               color=C['charcoal'], ls=1.15)
        D.card(s, x + 0.28, gy + 1.5, cw - 0.56, 1.15, C['limeTin2'])
        D.text(s, ex, x + 0.4, gy + 1.5, cw - 0.8, 1.15, size=9, font=FN,
               color=C['charcoal'], valign='m', ls=1.3)
        D.text(s, note, x + 0.28, gy + 2.75, cw - 0.56, 0.6, size=10, color=C['body'], ls=1.25)
    D.card(s, M, 5.9, CW, 0.72, C['charcoal'])
    D.text(s, '네 가지 표현은 결국 같은 목적을 갖는다 — 사람의 지식을 컴퓨터가 다룰 수 있는 기호로 바꾸는 것.',
           M + 0.4, 5.9, CW - 0.8, 0.72, size=12.5, bold=True, color=C['lime'], valign='m')
    D.pnum(s, 36)

    # ── 37. 전문가 시스템 ──────────────────────
    s = D.light(p)
    D.head(s, '6차시  ·  교과서 48쪽', '인공지능 추론 시스템과 전문가 시스템',
           '특정 분야에서 전문가의 의사 결정 능력을 흉내 내는 프로그램을 전문가 시스템이라고 한다.')
    D.card(s, M, 2.15, 6.5, 2.35, C['paper'], C['line'])
    for i, (t, fill, col) in enumerate([('비전문가\n· 사용자', C['white'], C['charcoal']),
                                        ('사용자\n인터페이스', C['charcoal'], C['lime']),
                                        ('추론 엔진', C['charcoal'], C['lime']),
                                        ('지식 베이스', C['lime'], C['ink'])]):
        x = M + 0.32 + i * 1.52
        D.card(s, x, 2.72, 1.35, 1.15, fill, C['line'] if fill == C['white'] else None)
        D.text(s, t, x, 2.72, 1.35, 1.15, size=10.5, bold=True, color=col,
               align='c', valign='m', ls=1.2)
        if i < 3:
            D.text(s, '↔', x + 1.35, 2.72, 0.17, 1.15, size=12, bold=True, font=FN,
                   color=C['muted'], align='c', valign='m')
    D.text(s, '질의 · 응답이 오가는 대화 형식', M + 0.32, 4.0, 3.0, 0.3, size=9.5,
           color=C['muted'], valign='m')
    D.text(s, '전문가의 지식이 저장되는 곳', M + 4.0, 4.0, 2.2, 0.3, size=9.5, color=C['muted'],
           align='r', valign='m')
    for i, (k, v) in enumerate([('사용자 인터페이스', '의사가 문진하듯 대화 형식으로 질문하고, 입력된 내용으로 추론 결과를 설명해 준다.'),
                                ('지식 베이스', '전문가의 지식을 저장한다. 잘 만들어질수록 전문가와 유사한 의사 결정을 내린다.'),
                                ('추론 엔진', '지식 베이스를 이용해 새로운 사실을 추론한다.')]):
        y = 4.68 + i * 0.63
        D.card(s, M, y, 6.5, 0.53, C['white'], C['line'])
        D.text(s, k, M + 0.28, y, 1.9, 0.53, size=10.5, bold=True, color=C['limeDeep'], valign='m')
        D.text(s, v, M + 2.2, y, 4.1, 0.53, size=9.5, color=C['body'], valign='m')
    for i, (yr, nm, d) in enumerate([('1972', '마이신 (MYCIN)', '감염증 전문 의사 대신 전염성 혈액 질환이 있는 환자를 진단하고 항생제를 처방하도록 설계된 의료 전문가 시스템'),
                                     ('2011', '퀴즈왕 왓슨 (Watson)', '퀴즈 쇼에서 인간 챔피언을 이긴 인공지능. 사회자의 질문을 듣고 버저를 울려 문제에 응답하도록 설계되었다.')]):
        y = 2.15 + i * 2.28
        D.card(s, 7.4, y, 5.33, 2.1, C['limeTin2'] if i else C['charcoal'], C['line'] if i else None)
        D.text(s, yr, 7.72, y + 0.22, 1.5, 0.34, size=14, bold=True, font=FN,
               color=C['limeDeep'] if i else C['lime'], valign='m')
        D.text(s, nm, 7.72, y + 0.6, 4.7, 0.4, size=15, bold=True,
               color=C['charcoal'] if i else C['white'], valign='m')
        D.text(s, d, 7.72, y + 1.05, 4.7, 0.85, size=11,
               color=C['body'] if i else C['mutedD'], ls=1.3)
    D.pnum(s, 37)

    # ── 38. 한계와 기계학습 ────────────────────
    s = D.dark(p)
    D.head(s, '6차시  ·  교과서 49쪽', '전문가 시스템의 성공과 한계, 그리고 기계학습',
           '지식을 사람이 일일이 넣어 주는 방식은 어디에서 막혔을까?', dk=True)
    D.card(s, M, 2.2, 3.93, 3.1, C['charcoal'], C['lineD'])
    D.text(s, '성공', M + 0.32, 2.4, 2, 0.36, size=15, bold=True, color=C['lime'], valign='m')
    D.text(s, '정해진 절차대로 명령을 실행해 결과를 내는 기존 방식이 아니라, 사람의 의사 결정 방법과 비슷하게 저장된 지식을 활용해 결론을 낸다는 점에서 인공지능으로서 큰 성공을 거두었다.',
           M + 0.32, 2.85, 3.3, 2.2, size=11.5, color=C['mutedD'], ls=1.4)
    D.card(s, 4.7, 2.2, 3.93, 3.1, C['charcoal'], C['lineD'])
    D.text(s, '한계', 5.02, 2.4, 2, 0.36, size=15, bold=True, color=C['amber'], valign='m')
    D.bullets(s, ['지식 베이스에 저장할 충분한 양의 전문가 지식을 구하기 어렵다.',
                  '구축한 지식 베이스를 유지 · 관리하기도 쉽지 않다.',
                  '지식을 사람이 일일이 넣어 주어야 한다.',
                  '규칙이 많아질수록 관계의 모호성이 증가한다.'],
              5.02, 2.85, 3.3, 2.2, size=11, color=C['mutedD'], sa=7, ls=1.3)
    D.card(s, 8.8, 2.2, 3.93, 3.1, C['lime'])
    D.text(s, '그래서 기계학습으로', 9.12, 2.4, 3.3, 0.36, size=15, bold=True, color=C['ink'], valign='m')
    D.text(s, '미리 입력된 지식이 없어도 데이터로부터 새로운 지식을 스스로 만들어 낼 수 있는 기계학습 방법에 대한 관심이 커지기 시작했다.',
           9.12, 2.85, 3.3, 1.5, size=11.5, color=C['ink'], ls=1.4)
    D.text(s, '→  Ⅱ단원 「인공지능과 학습」\n     으로 이어진다.', 9.12, 4.55, 3.3, 0.55, size=11.5,
           bold=True, color=C['ink'], valign='m', ls=1.2)
    D.card(s, M, 5.55, CW, 0.95, C['charcoal'], C['lineD'])
    D.text(s, '전문가 시스템은 지금도 의료 진단, 지진 예측, 기계 고장 진단, 법률 조언 등에 쓰인다. 다만 항상 정확하지는 않으므로 실제 전문가의 판단과 함께 사용하는 것이 중요하다.',
           M + 0.4, 5.55, CW - 0.8, 0.95, size=12, color=C['white'], valign='m', ls=1.25)
    D.pnum(s, 38, True)
