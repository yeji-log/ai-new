# -*- coding: utf-8 -*-
"""슬라이드 18~24 : 02 인공지능과 탐색(전반)"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 18. 섹션 02 ────────────────────────────
    s = D.dark(p)
    D.text(s, '02', M, 1.75, 3, 1.6, size=96, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, '인공지능과 탐색', M, 3.35, 8, 0.85, size=38, bold=True, color=C['white'], valign='m')
    D.text(s, '교과서 26~41쪽  ·  4~5차시', M, 4.25, 6, 0.35, size=12, color=C['dim'], valign='m')
    D.bullets(s, ['문제 해결과 문제의 표현 — 상태 · 간선 · 상태 공간',
                  '맹목적 탐색 — 너비 우선 · 깊이 우선 · 균일 비용 탐색',
                  '지능적 탐색 — 휴리스틱값과 A* 알고리즘',
                  '경로 탐색 · 게임 트리 탐색 · 지역 탐색'],
              7.3, 2.4, 5.4, 2.6, size=13, color=C['mutedD'], bullet='▪', sa=12, ls=1.2, valign='m')
    D.text(s, '학습 목표  ·  맹목적 탐색과 정보 이용 탐색의 차이를 중심으로 지능적 탐색의 원리를 파악하고, 문제 해결을 위한 탐색 과정을 설계할 수 있다.',
           M, 5.45, CW, 0.5, size=11.5, color=C['lime'], valign='m')
    D.pnum(s, 18, True)

    # ── 19. 문제와 탐색 ────────────────────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 26~27쪽', '오늘의 질문 — 지도 앱은 어떻게 길을 찾아 줄까?',
           '인공지능에서 문제 = 현재 상태와 목표 상태 사이에 차이가 있는 상황.   문제 해결 = 가장 효율적인 선택으로 목표 상태에 이르는 것.')
    st = [('초기 상태', '문제가 시작하는 상태', '집'), ('현재 상태', '진행 과정에서의 상태', '편의점'),
          ('목표 상태', '달성해야 하는 상태', '학교')]
    cw, gy = 2.9, 2.2
    for i, (t, d, ex) in enumerate(st):
        x = M + i * (cw + 0.42)
        D.card(s, x, gy, cw, 1.5, C['limeTin2'] if i == 2 else C['paper'], C['line'])
        D.text(s, t, x + 0.26, gy + 0.2, cw - 0.52, 0.36, size=14, bold=True, color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.26, gy + 0.58, cw - 0.52, 0.4, size=10.5, color=C['body'], ls=1.2)
        D.text(s, '예)  ' + ex, x + 0.26, gy + 1.05, cw - 0.52, 0.32, size=11, bold=True,
               color=C['limeDeep'], valign='m')
        if i < 2:
            D.text(s, '→', x + cw + 0.05, gy, 0.32, 1.5, size=18, bold=True, color=C['muted'],
                   font=FN, align='c', valign='m')
    D.card(s, 10.06, gy, 2.67, 1.5, C['white'], C['line'])
    D.text(s, '간선', 10.32, gy + 0.2, 2.2, 0.36, size=14, bold=True, color=C['charcoal'], valign='m')
    D.text(s, '상태들 사이의 연결선. 한 상태에서 다른 상태로 가기 위한 조건 혹은 행동',
           10.32, gy + 0.58, 2.15, 0.8, size=10.5, color=C['body'], ls=1.25)
    for i, (k, t, d) in enumerate([('STEP 1', '문제의 표현', '문제를 상태(초기 · 현재 · 목표 상태)와 간선을 이용하여 상태 공간으로 표현한다.'),
                                   ('STEP 2', '탐색', '만들어진 상태 공간에서 목표 상태를 효율적으로 탐색하여 문제를 해결한다.')]):
        x = M + i * 6.08
        D.card(s, x, 4.1, 5.75, 1.5, C['charcoal'])
        D.text(s, k, x + 0.32, 4.28, 2, 0.3, size=10.5, bold=True, color=C['lime'], valign='m')
        D.text(s, t, x + 0.32, 4.6, 3, 0.36, size=16, bold=True, color=C['white'], valign='m')
        D.text(s, d, x + 0.32, 5.0, 5.1, 0.5, size=11, color=C['mutedD'], ls=1.25)
    D.text(s, '탐색은 단순 반복 계산에 강한 컴퓨터의 강점을 잘 활용한 문제 해결 전략이다.   문제 상황 — 집에서 학교로 갈 수 있는 가장 좋은 경로 찾기',
           M, 5.85, CW, 0.45, size=11.5, color=C['muted'], valign='m')
    D.pnum(s, 19)

    # ── 20. 8퍼즐로 문제 표현하기 ──────────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 28~29쪽', '문제의 표현 — 8퍼즐로 연습하기',
           '주어진 문제를 탐색 가능한 형태로 다시 표현한다. 가장 일반적인 형태는 트리 구조이다.')
    steps = [('1', '상태 정의', '8퍼즐의 가능한 숫자 타일 위치 하나하나가 상태이다. 그중 초기 상태와 목표 상태를 설정한다.'),
             ('2', '간선 정의', '빈칸이 위 · 아래 · 왼쪽 · 오른쪽으로 이동한다고 보고, 네 방향을 간선(조건 혹은 행동)으로 정의한다.'),
             ('3', '탐색 트리 구성', '초기 상태에서 간선의 정의에 따라 자식 상태가 생성되며 트리가 확장된다.')]
    cw, gy, ch = 2.62, 2.15, 2.05
    for i, (n, t, d) in enumerate(steps):
        x = M + i * (cw + 0.16)
        D.card(s, x, gy, cw, ch, C['paper'], C['line'])
        D.chip(s, x + 0.26, gy + 0.26, n, 0.38, 12)
        D.text(s, t, x + 0.74, gy + 0.22, cw - 1.0, 0.46, size=13.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.26, gy + 0.8, cw - 0.52, 1.1, size=11, color=C['body'], ls=1.3)
    D.card(s, 9.06, gy, 3.67, ch, C['limeTin2'], C['line'])
    D.text(s, '초기 상태', 9.35, gy + 0.18, 1.3, 0.28, size=10, bold=True, color=C['limeDeep'], valign='m')
    D.puzzle(s, 9.35, gy + 0.5, 0.42, [2, 8, 3, 1, 0, 4, 7, 6, 5])
    D.text(s, '→', 10.7, gy + 0.5, 0.5, 1.26, size=18, bold=True, color=C['limeDeep'],
           font=FN, align='c', valign='m')
    D.text(s, '목표 상태', 11.2, gy + 0.18, 1.3, 0.28, size=10, bold=True, color=C['limeDeep'], valign='m')
    D.puzzle(s, 11.2, gy + 0.5, 0.42, [1, 2, 3, 8, 0, 4, 7, 6, 5])
    D.card(s, M, 4.42, 8.28, 1.85, C['white'], C['line'])
    D.text(s, '간선 정의 — 빈칸의 이동 방향 네 가지', M + 0.3, 4.58, 4.5, 0.3, size=11, bold=True,
           color=C['charcoal'], valign='m')
    for i, t in enumerate(['위쪽 ↑', '아래쪽 ↓', '왼쪽 ←', '오른쪽 →']):
        D.pill(s, M + 0.3 + i * 1.62, 5.0, 1.5, 0.42, t, 11)
    D.text(s, '전체 탐색 트리를 완성한 뒤 탐색하는 것이 아니라, 탐색을 진행하면서 트리를 확장한다.',
           M + 0.3, 5.55, 7.6, 0.32, size=10.5, color=C['muted'], valign='m')
    D.card(s, 9.06, 4.42, 3.67, 1.85, C['charcoal'])
    D.text(s, '직접 해 보기', 9.36, 4.58, 3, 0.3, size=11, bold=True, color=C['lime'], valign='m')
    D.link_btn(s, 9.36, 4.95, 3.07, '8퍼즐 게임 해 보기', 'http://bit.ly/8PuzzleGame', dk=True)
    D.pnum(s, 20)

    # ── 21. 맹목적 탐색 BFS / DFS ──────────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 30~31쪽', '맹목적 탐색 — 너비 우선 탐색과 깊이 우선 탐색',
           '문제에서 사전에 주어진 정보만으로 모든 상태를 하나씩 테스트하면서 목표 상태를 찾는 전략. 무정보(uninformed) 탐색이라고도 한다.')
    D.card(s, M, 2.15, 5.1, 3.4, C['paper'], C['line'])
    nx = dict(a=(3.15, 2.7), b=(2.1, 3.6), c=(4.2, 3.6), d=(1.5, 4.6), e=(2.7, 4.6), f=(4.2, 4.6))
    for u, v in [('a', 'b'), ('a', 'c'), ('b', 'd'), ('b', 'e'), ('c', 'f')]:
        D.conn(s, nx[u][0], nx[u][1] + 0.24, nx[v][0], nx[v][1] - 0.24, C['muted'], 1.5)
    for k, (cx, cy) in nx.items():
        D.oval(s, cx, cy, 0.24, k, C['lime'] if k == 'a' else C['white'], C['charcoal'], fs=12)
    D.text(s, '시작 노드', 3.45, 2.52, 1.2, 0.3, size=9.5, bold=True, color=C['limeDeep'], valign='m')
    D.text(s, '아무 정보가 없을 때는 모든 간선의 비용을 1로 가정하고 깊이(레벨)별로 차례대로 테스트한다.',
           M + 0.3, 5.02, 4.5, 0.42, size=10, color=C['muted'], valign='m', ls=1.2)
    alg = [('BFS', '너비 우선 탐색', 'Breadth-first Search',
            '트리에서 너비, 즉 가로 방향으로 먼저 진행하면서 목표 상태를 탐색한다. 같은 깊이를 모두 확인한 뒤 아래로 내려간다.',
            'a - b - c - d - e - f'),
           ('DFS', '깊이 우선 탐색', 'Depth-first Search',
            '트리에서 깊이, 즉 세로 방향으로 먼저 진행하면서 목표 상태를 탐색한다. 한 갈래를 끝까지 파고든 뒤 옆으로 이동한다.',
            'a - b - d - e - c - f')]
    for i, (tag, t, en, d, order) in enumerate(alg):
        y = 2.15 + i * 1.78
        D.card(s, 6.0, y, 6.73, 1.62, C['paper'] if i else C['limeTin2'], C['line'])
        D.pill(s, 6.28, y + 0.2, 0.85, 0.34, tag, 10.5,
               C['charcoal'] if i else C['lime'], C['lime'] if i else C['ink'])
        D.text(s, t, 7.22, y + 0.16, 2.6, 0.4, size=15, bold=True, color=C['charcoal'], valign='m')
        D.text(s, en, 9.8, y + 0.2, 2.65, 0.32, size=9.5, color=C['muted'], font=FN,
               align='r', valign='m')
        D.text(s, d, 6.28, y + 0.62, 6.17, 0.5, size=11, color=C['body'], ls=1.25)
        D.rich(s, [dict(t='탐색 순서   ', b=True, color=C['muted']),
                   dict(t=order, b=True, color=C['charcoal'], font=FN)],
               6.28, y + 1.16, 6.17, 0.34, size=11.5, valign='m')
    D.text(s, '상태 수가 많은 문제는 트리를 다 만든 뒤 탐색하는 것이 불가능하므로, 매 단계에서 목표 상태인지 확인하며 트리를 확장한다.',
           M, 5.75, CW, 0.4, size=11.5, color=C['muted'], valign='m')
    D.pnum(s, 21)

    # ── 22. 균일 비용 탐색 ★URL 1 ──────────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 32쪽', '비용 정보가 주어졌을 때 — 균일 비용 탐색',
           '누적 비용이 가장 작은 상태를 먼저 선택하는 순서로 탐색한다. 모든 비용이 같다면 너비 우선 탐색과 같아진다.')
    D.card(s, M, 2.15, 5.5, 3.3, C['paper'], C['line'])
    P = dict(a=(1.25, 3.75), b=(2.55, 2.8), c=(2.7, 4.6), d=(4.15, 4.1), e=(5.35, 3.3))
    for u, v, w in [('a', 'b', 5), ('a', 'c', 4), ('b', 'c', 5), ('b', 'd', 8),
                    ('b', 'e', 9), ('c', 'd', 3), ('d', 'e', 5)]:
        D.conn(s, P[u][0], P[u][1], P[v][0], P[v][1], C['muted'], 1.5)
        mx, my = (P[u][0] + P[v][0]) / 2, (P[u][1] + P[v][1]) / 2
        D.card(s, mx - 0.16, my - 0.14, 0.32, 0.28, C['white'], C['line'], 0.06)
        D.text(s, str(w), mx - 0.16, my - 0.14, 0.32, 0.28, size=10, bold=True, font=FN,
               color=C['limeDeep'], align='c', valign='m')
    for k, (cx, cy) in P.items():
        D.oval(s, cx, cy, 0.26, k,
               C['lime'] if k == 'a' else (C['charcoal'] if k == 'e' else C['white']),
               C['charcoal'], C['lime'] if k == 'e' else C['charcoal'], 12)
    D.text(s, '출발' + chr(10) + '초기 상태', 0.62, 4.08, 1.1, 0.5, size=8.5, bold=True, color=C['limeDeep'],
           align='c', valign='t', ls=1.15)
    D.text(s, '목적지(목표 상태)', 4.62, 2.66, 1.5, 0.28, size=9, bold=True, color=C['limeDeep'],
           align='c', valign='m')
    D.text(s, '도시 a~e를 잇는 도로망(간선) 위의 숫자는 이동 시간(비용)', M + 0.25, 5.05, 5.0, 0.3,
           size=9.5, color=C['muted'], valign='m')
    D.card(s, 6.4, 2.15, 6.33, 3.3, C['white'], C['line'])
    D.text(s, '균일 비용 탐색 알고리즘', 6.7, 2.35, 4, 0.34, size=13, bold=True,
           color=C['charcoal'], valign='m')
    D.bullets(s, ['① 초기 상태가 목표 상태이면 마친다.',
                  '② 갈 수 있는 간선에 따라 자식 상태를 생성해 오픈 리스트에 넣는다.',
                  '③ 오픈 리스트에서 누적 비용이 가장 작은 상태를 선택한다.',
                  '④ 목표 상태이면 종료, 아니면 자식 상태를 만들어 ③으로 돌아간다.'],
              6.7, 2.8, 5.73, 1.5, size=11.5, bullet=False, sa=8, ls=1.25)
    D.card(s, 6.7, 4.4, 5.73, 0.85, C['limeTin2'])
    D.text(s, '오픈 리스트 = 목표 상태인지 테스트할 후보들의 대기실.\n테스트가 끝난 상태는 닫힌 리스트로 옮긴다.',
           6.95, 4.4, 5.23, 0.85, size=10.5, color=C['limeDeep'], valign='m', ls=1.2)
    D.card(s, M, 5.6, 6.5, 0.95, C['charcoal'])
    D.rich(s, [dict(t='탐색 결과   ', b=True, color=C['lime']),
               dict(t='a → c → d → e     경로 비용  4 + 3 + 5 = 12', color=C['white'], b=True, br=True),
               dict(t='다섯 번의 테스트만에 가장 비용이 작은 경로를 찾았다.', color=C['mutedD'], size=10.5)],
           M + 0.35, 5.6, 5.9, 0.95, size=11.5, valign='m', ls=1.25)
    D.link_btn(s, 7.6, 5.6, 4.4, 'BFS · DFS · 균일 비용 탐색 실습',
               'https://yeji-log.github.io/AI_practice/bfs-dfs-ucs.html')
    D.pnum(s, 22)

    # ── 23. 균일 비용 탐색 진행 과정 ───────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 33쪽', '균일 비용 탐색은 어떻게 진행될까?',
           '오픈 리스트에서 누적 비용이 가장 작은 상태를 하나씩 꺼내며 목표 상태에 도달할 때까지 반복한다.')
    steps = [('1', '시작점 a를 오픈 리스트에 넣는다.', '오픈  [ a(0) ]', '닫힘  [ ]'),
             ('2', 'a는 목표가 아니므로 자식 b, c를 생성해 오픈 리스트에 넣는다.', '오픈  [ b(5), c(4) ]', '닫힘  [ a(0) ]'),
             ('3', '가장 작은 c(4)를 선택. 자식 b, d 생성. 이미 있는 b(5)가 더 작으므로 b(9)는 제외.', '오픈  [ b(5), d(7) ]', '닫힘  [ a(0), c(4) ]'),
             ('4', 'b(5) 선택. c는 테스트 완료, d(13)는 기존 d(7)보다 크므로 제외. e(14)를 추가.', '오픈  [ d(7), e(14) ]', '닫힘  [ a, c, b ]'),
             ('5', 'd(7) 선택. 새로 생성된 e(12)가 기존 e(14)보다 작으므로 e(12)만 남긴다.', '오픈  [ e(12) ]', '닫힘  [ a, c, b, d(7) ]'),
             ('6', 'e(12) 선택 — 목적지이므로 종료한다.', '오픈  [ ]', '닫힘  [ a, c, b, d, e(12) ]')]
    cw, ch = 3.93, 1.72
    for i, (n, d, op, cl) in enumerate(steps):
        col, row = i % 3, i // 3
        x, y = M + col * (cw + 0.17), 2.12 + row * (ch + 0.24)
        last = (i == 5)
        D.card(s, x, y, cw, ch, C['charcoal'] if last else C['paper'], None if last else C['line'])
        D.chip(s, x + 0.26, y + 0.22, n, 0.36, 11.5,
               C['lime'] if last else C['charcoal'], C['ink'] if last else C['lime'])
        D.text(s, d, x + 0.72, y + 0.18, cw - 0.98, 0.78, size=10.5,
               color=C['white'] if last else C['body'], ls=1.25)
        D.text(s, op, x + 0.26, y + 1.02, cw - 0.52, 0.3, size=10, bold=True, font=FN,
               color=C['lime'] if last else C['limeDeep'], valign='m')
        D.text(s, cl, x + 0.26, y + 1.32, cw - 0.52, 0.3, size=10, font=FN,
               color=C['mutedD'] if last else C['muted'], valign='m')
    D.text(s, '오픈 리스트에 똑같은 상태가 있으면 더 작은 누적 비용을 가진 것만 남긴다.  →  최종 경로  a → c → d → e  (비용 12)',
           M, 6.05, CW, 0.4, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 23)

    # ── 24. 맹목적 탐색의 장단점 ───────────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 34쪽', '맹목적 탐색의 장점과 한계',
           '언젠가는 반드시 답을 찾지만, 상태의 수가 늘어나면 현실적인 시간 안에 끝나지 않는다.')
    for i, (t, fill, col, its) in enumerate([
            ('장점', C['limeTin2'], C['limeDeep'],
             ['목표 상태를 언젠가는 찾는다는 것이 보장된다. (완전성)',
              '목표가 여러 개일 때, 너비 우선 탐색은 경로 길이가 가장 짧은 목표를 찾아 준다. (최적성)']),
            ('단점', C['paper'], C['charcoal'],
             ['상태 수가 많아질수록 탐색 시간이 급격히 늘어난다.',
              '현실적으로 가능한 시간 안에 답을 찾지 못하는 경우가 생긴다. (시간 복잡도)'])]):
        x = M + i * 6.08
        D.card(s, x, 2.1, 5.75, 1.5, fill, C['line'])
        D.text(s, t, x + 0.3, 2.26, 2, 0.34, size=14, bold=True, color=col, valign='m')
        D.bullets(s, its, x + 0.3, 2.66, 5.15, 0.82, size=11, sa=6, ls=1.2)
    D.text(s, '상태 공간의 크기 — 얼마나 커질까?', M, 3.82, 6, 0.32, size=12, bold=True,
           color=C['charcoal'], valign='m')
    sp = [('8퍼즐', '362,880', '9!'), ('15퍼즐', '약 1.3조', '15!'),
          ('24퍼즐', '6.2 × 10²³', '가능한 상태의 수'), ('바둑', '10³⁶⁰ 이상', '3³⁶¹')]
    cw = 2.92
    for i, (t, v, sub) in enumerate(sp):
        x = M + i * (cw + 0.15)
        last = (i == 3)
        D.card(s, x, 4.22, cw, 1.32, C['charcoal'] if last else C['paper'], None if last else C['line'])
        D.text(s, t, x + 0.26, 4.36, cw - 0.52, 0.3, size=11, bold=True,
               color=C['lime'] if last else C['limeDeep'], valign='m')
        D.text(s, v, x + 0.26, 4.66, cw - 0.52, 0.5, size=21, bold=True,
               color=C['white'] if last else C['charcoal'], valign='m')
        D.text(s, sub, x + 0.26, 5.16, cw - 0.52, 0.28, size=9.5,
               color=C['mutedD'] if last else C['muted'], valign='m')
    D.card(s, M, 5.72, CW, 0.85, C['limeTin2'])
    D.text(s, '우주에 있는 분자의 개수가 약 10⁸⁰개이다. 바둑의 상태 공간은 그보다 훨씬 크다.  그래서 “알고 있는 정보”를 쓰는 지능적 탐색이 필요하다.',
           M + 0.4, 5.72, CW - 0.8, 0.85, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 24)
