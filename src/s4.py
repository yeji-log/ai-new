# -*- coding: utf-8 -*-
"""슬라이드 25~29 : 02 인공지능과 탐색(후반 — 지능적 탐색)"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 25. 휴리스틱값 ─────────────────────────
    s = D.light(p)
    D.head(s, '5차시  ·  교과서 35쪽', '지능적 탐색 — 휴리스틱값',
           '휴리스틱 = 문제 해결을 위해 알고 있는 경험적 지식.   휴리스틱값 = 그 상태에서 목표 상태까지의 예상 비용(추정값).')
    D.card(s, M, 2.15, 6.1, 3.4, C['paper'], C['line'])
    D.text(s, '예 ①   도시 방문 경로 찾기', M + 0.32, 2.35, 4, 0.34, size=13, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '각 도시에서 목표 도시(e)까지의 ‘직선거리’를 실제 거리의 추정값, 즉 휴리스틱값으로 사용한다.',
           M + 0.32, 2.72, 5.5, 0.5, size=11, color=C['body'], ls=1.25)
    for i, (lb, hv) in enumerate([('a → e', 12), ('b → e', 9), ('c → e', 8), ('d → e', 5)]):
        x = M + 0.32 + i * 1.42
        D.card(s, x, 3.35, 1.3, 1.05, C['white'], C['line'])
        D.text(s, lb, x, 3.48, 1.3, 0.3, size=11, bold=True, font=FN, color=C['muted'],
               align='c', valign='m')
        D.text(s, 'h = %d' % hv, x, 3.8, 1.3, 0.42, size=17, bold=True, font=FN,
               color=C['limeDeep'], align='c', valign='m')
    D.text(s, '목표 도시 e 자신의 휴리스틱값은 h = 0 이다. 값이 작을수록 목표에 가깝다.',
           M + 0.32, 4.58, 5.5, 0.34, size=10.5, color=C['muted'], valign='m')
    D.text(s, 'h(n) = 목표까지 남은 예상 비용', M + 0.32, 4.95, 5.5, 0.34, size=11.5, bold=True,
           color=C['limeDeep'], valign='m')
    D.card(s, 7.05, 2.15, 5.68, 3.4, C['limeTin2'], C['line'])
    D.text(s, '예 ②   틱택토 게임의 휴리스틱 함수', 7.37, 2.35, 5, 0.34, size=13, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, 'h(n) = 내가 둔 돌을 포함하여 이길 수 있는 선의 개수. 값이 클수록 이길 가능성이 높은 자리이다.',
           7.37, 2.72, 5.05, 0.5, size=11, color=C['body'], ls=1.25)
    boards = [([0, 0, 0, 0, 0, 0, 'O', 0, 0], 3), ([0, 0, 0, 0, 'O', 0, 0, 0, 0], 4),
              ([0, 'O', 0, 0, 0, 0, 0, 0, 0], 2)]
    for i, (bd, hv) in enumerate(boards):
        bx, by, cell = 7.55 + i * 1.72, 3.35, 0.36
        for k, v in enumerate(bd):
            r, c = divmod(k, 3)
            D.rect(s, bx + c * cell, by + r * cell, cell, cell, C['white'], C['slate2'], 1.0)
            if v:
                D.text(s, 'O', bx + c * cell, by + r * cell, cell, cell, size=14, bold=True,
                       font=FN, color=C['limeDeep'], align='c', valign='m')
        best = (hv == 4)
        D.text(s, 'h = %d' % hv, bx - 0.15, by + cell * 3 + 0.1, cell * 3 + 0.3, 0.34,
               size=14, bold=True, font=FN, color=C['limeDeep'] if best else C['muted'],
               align='c', valign='m')
        if best:
            D.text(s, '가장 좋은 자리', bx - 0.3, by + cell * 3 + 0.44, cell * 3 + 0.6, 0.3,
                   size=9.5, bold=True, color=C['charcoal'], align='c', valign='m')
    D.card(s, M, 5.72, CW, 0.85, C['charcoal'])
    D.text(s, '휴리스틱값은 경험적 지식이므로 사람마다 다르게 정의할 수 있다.  좋은 휴리스틱을 고르는 것이 곧 탐색 성능을 좌우한다.',
           M + 0.4, 5.72, CW - 0.8, 0.85, size=12.5, bold=True, color=C['lime'], valign='m')
    D.pnum(s, 25)

    # ── 26. A* 탐색 ★URL 2 ────────────────────
    s = D.light(p)
    D.head(s, '5차시  ·  교과서 36쪽', 'A* 탐색 — 지금까지의 비용 + 앞으로의 예상 비용',
           'A* 알고리즘은 실제로 든 비용 g(n)과 앞으로 들 것으로 추정한 비용 h(n)을 더해 다음에 테스트할 상태를 고른다.')
    D.card(s, M, 2.1, 5.4, 2.0, C['charcoal'])
    D.text(s, 'f(n)  =  g(n)  +  h(n)', M, 2.26, 5.4, 0.6, size=26, bold=True, font=FN,
           color=C['lime'], align='c', valign='m')
    D.bullets(s, ['g(n)   초기 상태에서 현재 상태까지의 실제 비용',
                  'h(n)   현재 상태에서 목표 상태까지 추정한 비용(휴리스틱값)'],
              M + 0.5, 2.95, 4.5, 0.95, size=11.5, color=C['white'], bullet=False, sa=6, ls=1.25)
    for i, (t, v) in enumerate([('균일 비용 탐색', 'g(n) 만 사용'),
                                ('탐욕적 최상 우선 탐색', 'h(n) 만 사용'),
                                ('A* 탐색', 'g(n) + h(n) 사용')]):
        y = 2.1 + i * 0.7
        on = (i == 2)
        D.card(s, 6.35, y, 6.38, 0.6, C['lime'] if on else C['paper'], None if on else C['line'])
        D.text(s, t, 6.65, y, 3.4, 0.6, size=12, bold=on, color=C['ink'] if on else C['body'], valign='m')
        D.text(s, v, 10.05, y, 2.4, 0.6, size=11.5, bold=True, font=FN,
               color=C['ink'] if on else C['muted'], align='r', valign='m')
    D.text(s, '도시 방문 경로 찾기에 A*를 적용하면 —  f = (초기 상태에서 후보 상태까지의 비용) + (휴리스틱값)',
           M, 4.28, CW, 0.34, size=11.5, bold=True, color=C['charcoal'], valign='m')
    st = [('a', '시작', '초기 상태', C['lime'], C['ink']),
          ('b', 'f = 5 + 9', '14  제외(값이 큼)', C['paper'], C['body']),
          ('c', 'f = 4 + 8', '12  선택', C['limeTin2'], C['limeDeep']),
          ('d', 'f = (4+3) + 5', '12  선택', C['limeTin2'], C['limeDeep']),
          ('e', 'f = (4+3+5) + 0', '12  목적지 → 종료', C['charcoal'], C['lime'])]
    cw = 2.32
    for i, (n, f, note, fill, col) in enumerate(st):
        x = M + i * (cw + 0.13)
        dkc = (fill == C['charcoal'])
        D.card(s, x, 4.68, cw, 1.2, fill, C['line'] if fill in (C['paper'], C['limeTin2']) else None)
        D.text(s, n, x + 0.24, 4.8, 0.8, 0.36, size=17, bold=True, font=FN,
               color=C['white'] if dkc else C['charcoal'], valign='m')
        D.text(s, f, x + 0.24, 5.16, cw - 0.48, 0.3, size=11, font=FN,
               color=C['mutedD'] if dkc else C['muted'], valign='m')
        D.text(s, note, x + 0.24, 5.46, cw - 0.48, 0.32, size=10.5, bold=True, color=col, valign='m')
    D.card(s, M, 6.05, 7.6, 0.72, C['limeTin2'])
    D.text(s, '균일 비용 탐색은 5개의 상태를 테스트했지만, A*는 4개만 테스트해 같은 답(a → c → d → e)을 더 효율적으로 찾았다.',
           M + 0.32, 6.05, 7.0, 0.72, size=11.5, bold=True, color=C['limeDeep'], valign='m')
    D.link_btn(s, 8.7, 6.02, 4.03, 'A* 8퍼즐 탐색 실습',
               'https://yeji-log.github.io/AI_practice/a*-8puzzle.html')
    D.pnum(s, 26)

    # ── 27. 활동 3 — 8퍼즐 A* ─────────────────
    s = D.actbg(p)
    D.head(s, '활동 3  ·  탐색 · 분석 · 발표  ·  교과서 37쪽', '8퍼즐을 A* 알고리즘으로 탐색해 보기',
           '휴리스틱값을 “목표 상태와 일치하지 않는 숫자 타일의 수(공백 제외)”로 정하고 f(n) = g(n) + h(n)을 계산해 보자.')
    D.card(s, M, 2.2, 4.35, 2.55, C['white'], C['line'])
    D.text(s, '1   초기 상태와 목표 상태', M + 0.3, 2.38, 3.5, 0.32, size=12, bold=True,
           color=C['charcoal'], valign='m')
    D.puzzle(s, M + 0.4, 2.85, 0.42, [2, 8, 3, 1, 6, 4, 7, 0, 5])
    D.text(s, '→', M + 1.75, 2.85, 0.6, 1.26, size=18, bold=True, font=FN, color=C['limeDeep'],
           align='c', valign='m')
    D.puzzle(s, M + 2.42, 2.85, 0.42, [1, 2, 3, 8, 0, 4, 7, 6, 5])
    D.text(s, '초기 상태', M + 0.4, 4.15, 1.3, 0.28, size=9.5, color=C['muted'], align='c', valign='m')
    D.text(s, '목표 상태', M + 2.42, 4.15, 1.3, 0.28, size=9.5, color=C['muted'], align='c', valign='m')
    D.card(s, 5.15, 2.2, 3.8, 2.55, C['white'], C['line'])
    D.text(s, '2   휴리스틱값을 어떻게 정할까?', 5.45, 2.38, 3.3, 0.32, size=12, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, 'f(n) = g(n) + h(n)', 5.45, 2.78, 3.2, 0.4, size=16, bold=True, font=FN,
           color=C['limeDeep'], valign='m')
    D.bullets(s, ['f(n)  최종 비용 추정치', 'g(n)  초기 상태에서 현재 상태까지의 비용',
                  'h(n)  목표 상태와 일치하지 않는 숫자 타일의 수 (공백 제외)'],
              5.45, 3.24, 3.2, 1.35, size=10.5, bullet=False, sa=5, ls=1.25)
    D.card(s, 9.15, 2.2, 3.58, 2.55, C['charcoal'])
    D.text(s, '계산 예 — 초기 상태의 h(n)', 9.45, 2.38, 3.0, 0.32, size=12, bold=True,
           color=C['lime'], valign='m')
    D.bullets(s, ['일치하는 타일 :  3, 4, 5, 6, 7', '일치하지 않는 타일 :  1, 2, 8', '따라서  h(n) = 3'],
              9.45, 2.85, 3.0, 1.3, size=11.5, color=C['white'], bullet=False, sa=8, ls=1.25)
    D.text(s, '초기 상태는 g(n) = 0 이므로  f(n) = 0 + 3 = 3', 9.45, 4.22, 3.0, 0.4, size=10.5,
           color=C['mutedD'], ls=1.2)
    D.card(s, M, 4.95, CW, 1.6, C['white'], C['line'])
    D.text(s, '3   직접 확장해 보기', M + 0.32, 5.12, 3.5, 0.32, size=12, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '빈 타일을 위쪽 · 아래쪽 · 왼쪽 · 오른쪽 순서로 옮기며 각 자식 상태의 f 값을 적어 보자. f 값이 가장 작은 상태를 따라가면 목표 상태에 도달한다.',
           M + 0.32, 5.5, 7.4, 0.7, size=11.5, color=C['body'], ls=1.3)
    for i, t in enumerate(['f = 1+3 = 4', 'f = 2+3 = 5', 'f = 3+3 = 6', 'f = 5+0 = 5']):
        D.pill(s, 8.2 + (i % 2) * 2.3, 5.12 + (i // 2) * 0.62, 2.1, 0.48, t, 10.5)
    D.pnum(s, 27)

    # ── 28. 탐색의 활용 ★URL 3 ────────────────
    s = D.light(p)
    D.head(s, '5차시  ·  교과서 38~39쪽', '탐색은 어디에 쓰일까?',
           '문제의 성격에 따라 서로 다른 탐색 전략을 사용한다. 세 가지 대표 사례를 살펴보자.')
    items = [('경로 탐색', '문제를 상태와 간선으로 정의하고, 초기 상태와 목표 상태가 주어졌을 때 가장 효율적인 경로를 찾는다.',
              ['게임 캐릭터의 최단 경로 찾기', '지도 · 미로 탐색', '항공 경로 계획(공항=노드, 항로=간선)'],
              '대표 알고리즘  A*'),
             ('게임 트리 탐색', '적대적 트리 탐색. 나와 상대방의 모든 가능한 상태를 테스트하여 가장 유리한 수를 결정한다.',
              ['체스 · 바둑에서 다음 수 결정', '대화 시스템 및 협상 전략', '최근에는 확률적 방법 · 강화 학습도 적용'],
              '휴리스틱 함수 + Min-Max 알고리즘'),
             ('지역 탐색', '상태 공간이 너무 커서 목표 상태를 모를 때, 주변의 조금 더 좋은 상태로 이동하는 과정을 반복한다.',
              ['단백질 폴딩 구조 찾기', '항공사의 비행 일정 최적화', '충분히 좋은 답을 빠르게 찾을 때 유용'],
              '언덕 오르기 탐색 · 유전자 알고리즘')]
    cw, gy, ch = 3.93, 2.15, 3.5
    for i, (t, d, its, algo) in enumerate(items):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i == 1 else C['paper'], C['line'])
        D.text(s, t, x + 0.32, gy + 0.26, cw - 0.64, 0.42, size=16, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.32, gy + 0.75, cw - 0.64, 0.85, size=11, color=C['body'], ls=1.3)
        D.bullets(s, its, x + 0.32, gy + 1.68, cw - 0.64, 1.15, size=10.5,
                  color=C['charcoal'], sa=5, ls=1.2)
        D.card(s, x + 0.32, gy + ch - 0.72, cw - 0.64, 0.5, C['white'])
        D.text(s, algo, x + 0.32, gy + ch - 0.72, cw - 0.64, 0.5, size=10, bold=True,
               color=C['limeDeep'], align='c', valign='m')
    D.card(s, M, 5.82, 7.6, 0.72, C['charcoal'])
    D.text(s, '세 전략은 “목표를 아는가 / 상대가 있는가 / 상태 공간이 감당 가능한가”에 따라 나뉜다.',
           M + 0.35, 5.82, 7.0, 0.72, size=12, bold=True, color=C['lime'], valign='m')
    D.link_btn(s, 8.7, 5.8, 4.03, '탐색 알고리즘 종합 실습',
               'https://yeji-log.github.io/AI_practice/search-algor.html')
    D.pnum(s, 28)

    # ── 29. 활동 4 — 틱택토 ───────────────────
    s = D.actbg(p)
    D.head(s, '활동 4  ·  탐색 · 분석 · 발표  ·  교과서 39쪽', '틱택토 게임으로 게임 트리 탐색 경험하기',
           'Min-Max 알고리즘을 적용해 만든 사이트에서 게임을 진행해 보고, 컴퓨터를 이길 수 없다면 그 이유를 설명해 보자.')
    D.card(s, M, 2.2, 5.4, 3.1, C['white'], C['line'])
    D.text(s, '게임 규칙', M + 0.32, 2.4, 3, 0.32, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['3 × 3 격자판에 두 명이 번갈아 빈칸에 O, X 를 놓는다.',
                  '가로 · 세로 · 대각선으로 3개를 먼저 만들면 이긴다.'],
              M + 0.32, 2.78, 3.1, 0.9, size=11, sa=6, ls=1.25)
    bx, by, cell = 4.05, 2.8, 0.55
    for k, v in enumerate(['O', 'X', 0, 0, 'O', 0, 'X', 0, 'O']):
        r, c = divmod(k, 3)
        D.rect(s, bx + c * cell, by + r * cell, cell, cell, C['limeTint'], C['slate2'], 1.25)
        if v:
            D.text(s, v, bx + c * cell, by + r * cell, cell, cell, size=20, bold=True, font=FN,
                   color=C['limeDeep'] if v == 'O' else C['charcoal'], align='c', valign='m')
    D.link_btn(s, M + 0.32, 4.42, 5.0, '틱택토 게임 해 보기', 'https://josephpetitti.com/tic-tac-toe')
    D.card(s, 6.4, 2.2, 6.33, 3.1, C['charcoal'])
    D.text(s, 'Min-Max 알고리즘', 6.72, 2.4, 4, 0.34, size=13.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '최적의 수를 선택할 수 있도록 자신의 최대 이익을 확보하고 상대방의 이익을 최소화하는 방식이다.',
           6.72, 2.8, 5.7, 0.55, size=11.5, color=C['white'], ls=1.3)
    D.bullets(s, ['나의 차례 — 휴리스틱값이 가장 큰(유리한) 수를 고른다.',
                  '상대의 차례 — 나에게 가장 불리한 수를 둘 것이라고 가정한다.',
                  '이 과정을 트리로 끝까지 펼쳐 최선의 첫 수를 결정한다.'],
              6.72, 3.5, 5.7, 1.4, size=11, color=C['mutedD'], sa=7, ls=1.25)
    D.card(s, M, 5.62, CW, 0.92, C['white'], C['line'])
    D.rich(s, [dict(t='정리 질문   ', b=True, color=C['limeDeep']),
               dict(t='컴퓨터는 Min-Max 알고리즘으로 모든 가능한 수를 탐색한다. 그렇다면 플레이어가 할 수 있는 결과는 무엇과 무엇뿐일까?', color=C['body'])],
           M + 0.35, 5.62, CW - 0.7, 0.92, size=12, valign='m')
    D.pnum(s, 29)
