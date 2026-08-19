# -*- coding: utf-8 -*-
"""슬라이드 39~42 : 대단원 마무리 · 평가"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 39. 개념 정리 ──────────────────────────
    s = D.light(p)
    D.head(s, '대단원 마무리  ·  교과서 54쪽', '개념 정리 — 한 장으로 다시 보기',
           '세 개의 중단원에서 배운 핵심 개념을 정리해 보자.')
    secs = [('01', '인공지능의 원리',
             ['인공지능 — 인간의 지능적 행위를 컴퓨터로 구현하는 기술',
              '특성 — 문제 해결 · 추론 · 학습 · 예측 · 인식 · 생성',
              '인공지능 시스템은 목적을 자율적으로 달성하는 지능 에이전트 구조로 만들어진다',
              '튜링 테스트(1950) ↔ 중국어 방 사고 실험(1980)']),
            ('02', '인공지능과 탐색',
             ['문제 = 현재 상태와 목표 상태의 차이 / 문제 해결 = 목표 상태 도달',
              '맹목적 탐색 — 주어진 정보만 사용 (너비 우선 · 균일 비용)',
              '지능적 탐색 — 경험적 지식(휴리스틱)을 활용 (A*,  f = g + h)',
              '경로 · 게임 트리 · 지역 탐색이 실생활 문제 해결에 사용']),
            ('03', '지식의 표현과 추론',
             ['추론 — 기존 지식을 근거로 새로운 판단을 이끌어 내는 기능',
              '지식 표현 — 명제 논리 · 술어 논리 · 규칙 · 의미망 · 지식 그래프',
              '추론 시스템의 대표는 전문가 시스템 (마이신 · 왓슨)',
              '지식 구축의 한계 → 데이터에서 배우는 기계학습으로'])]
    cw, gy, ch = 3.93, 2.15, 4.2
    for i, (n, t, its) in enumerate(secs):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i == 1 else C['paper'], C['line'])
        D.chip(s, x + 0.32, gy + 0.3, n, 0.44, 13)
        D.text(s, t, x + 0.88, gy + 0.27, cw - 1.2, 0.5, size=15.5, bold=True,
               color=C['charcoal'], valign='m')
        D.bullets(s, its, x + 0.32, gy + 0.95, cw - 0.64, 3.0, size=11.5, sa=10, ls=1.3)
    D.text(s, '세 흐름은 하나로 이어진다 —  지능이 무엇인지 정의하고(01) → 선택지를 효율적으로 탐색하고(02) → 아는 것에서 새로운 결론을 이끌어 낸다(03).',
           M, 6.5, CW, 0.4, size=11.5, color=C['muted'], valign='m')
    D.pnum(s, 39)

    # ── 40. 실력 확인 ① ───────────────────────
    s = D.actbg(p)
    D.head(s, 'CHECK-UP  ·  교과서 54~55쪽', '실력 확인 ① — 개념 점검',
           '교과서 대단원 마무리 문제로 배운 내용을 확인해 보자.')
    D.card(s, M, 2.2, 6.3, 4.3, C['white'], C['line'])
    D.chip(s, M + 0.32, 2.42, '1', 0.4)
    D.text(s, '다음 설명은 인간 지능의 어느 요소일까?', M + 0.85, 2.4, 5.2, 0.44, size=14,
           bold=True, color=C['charcoal'], valign='m')
    for i, (k, v) in enumerate([('(가)', '여러 문제 상황에서 지능적인 전략을 이용해서 문제를 해결하는 것'),
                                ('(나)', '이미 가지고 있는 지식을 이용하여 새로운 지식을 유도해 내는 것'),
                                ('(다)', '과거의 경험을 바탕으로 새로운 상황에서 판단을 내릴 수 있도록 하는 것'),
                                ('(라)', '환경을 감지하고, 감지된 개체를 분별하여 의미를 파악하는 것')]):
        y = 2.98 + i * 0.72
        D.card(s, M + 0.32, y, 5.65, 0.62, C['limeTin2'])
        D.text(s, k, M + 0.5, y, 0.6, 0.62, size=11, bold=True, color=C['limeDeep'], valign='m')
        D.text(s, v, M + 1.12, y, 4.7, 0.62, size=10.5, color=C['body'], valign='m')
    D.text(s, '→  문제 해결 · 추론 · 학습 · 예측 · 인식 · 생성 중에서 골라 (가)~(라)에 알맞게 짝지어 보자.',
           M + 0.32, 5.95, 5.65, 0.45, size=10.5, bold=True, color=C['limeDeep'], valign='m')
    for i, (n, q, opts) in enumerate([
            ('2', '인공지능의 문제 해결 사례로 옳지 않은 것은?',
             ['① 의료 이미지 분석으로 의사의 진료 돕기', '② 사용자 데이터를 분석하여 맞춤형 제품 추천',
              '③ 실시간 교통 데이터를 분석하여 교통난 해결', '④ 기후 데이터를 분석하여 주식 시장 예측하기',
              '⑤ 위성 영상 데이터로 산림 파괴 지역 모니터링']),
            ('3', '컴퓨터에서 지식을 처리 · 저장하는 방법이 아닌 것은?',
             ['① 규칙', '② 의미망', '③ 산술 논리', '④ 명제 논리', '⑤ 지식 그래프'])]):
        y = 2.2 + i * 2.2
        D.card(s, 7.25, y, 5.48, 2.1, C['white'], C['line'])
        D.chip(s, 7.55, y + 0.2, n, 0.36, 11.5)
        D.text(s, q, 8.02, y + 0.16, 4.45, 0.44, size=12.5, bold=True, color=C['charcoal'], valign='m')
        D.bullets(s, opts, 7.55, y + 0.68, 4.9, 1.3, size=10, bullet=False, sa=3, ls=1.15)
    D.pnum(s, 40)

    # ── 41. 실력 확인 ② 물통 문제 ─────────────
    s = D.actbg(p)
    D.head(s, 'CHECK-UP  ·  교과서 55쪽 [3~5번]', '실력 확인 ② — 물통 문제를 너비 우선 탐색으로 풀기',
           '첫 번째 물통은 4리터, 두 번째 물통은 3리터를 담을 수 있다. 눈금이 없어 부분적으로 물을 채울 수 없다.')
    D.card(s, M, 2.2, 3.5, 2.4, C['white'], C['line'])
    D.text(s, '가능한 작업 (간선)', M + 0.3, 2.38, 3, 0.32, size=12, bold=True,
           color=C['charcoal'], valign='m')
    D.bullets(s, ['한 개의 물통 비우기', '한 개의 물통 채우기', '한 물통의 물을 다른 통에 붓기'],
              M + 0.3, 2.78, 2.95, 1.1, size=11, sa=6, ls=1.25)
    D.text(s, '초기 상태 (0, 0)   →   목표 상태 (3, 0)', M + 0.3, 4.0, 2.95, 0.4, size=11,
           bold=True, font=FN, color=C['limeDeep'], valign='m')
    D.card(s, 4.4, 2.2, 8.33, 2.4, C['white'], C['line'])
    T = {'(0, 0)': (5.35, 3.3), '(4, 0)': (6.6, 2.75), '(0, 3)': (6.6, 3.75),
         '(4, 3)a': (8.1, 2.75), '(1, 3)': (8.1, 3.3), '(4, 3)b': (8.1, 4.25),
         '(3, 0)': (9.7, 3.75)}
    for u, v in [('(0, 0)', '(4, 0)'), ('(0, 0)', '(0, 3)'), ('(4, 0)', '(4, 3)a'),
                 ('(4, 0)', '(1, 3)'), ('(0, 3)', '(4, 3)b'), ('(0, 3)', '(3, 0)')]:
        D.conn(s, T[u][0] + 0.45, T[u][1], T[v][0] - 0.45, T[v][1], C['muted'], 1.1)
    for k, (cx, cy) in T.items():
        goal = (k == '(3, 0)')
        dup = k.endswith('a') or k.endswith('b')
        D.card(s, cx - 0.45, cy - 0.19, 0.9, 0.38,
               C['lime'] if goal else (C['paper'] if dup else C['white']),
               C['lime'] if goal else C['slate2'], 0.09)
        D.text(s, k.rstrip('ab'), cx - 0.45, cy - 0.19, 0.9, 0.38, size=9.5, bold=True, font=FN,
               color=C['ink'] if goal else (C['muted'] if dup else C['charcoal']),
               align='c', valign='m')
    for i, (t, x) in enumerate([('깊이 0', 4.9), ('깊이 1', 6.15), ('깊이 2', 7.65)]):
        D.text(s, t, x, 2.28, 0.9, 0.24, size=9, color=C['muted'], align='c', valign='m')
    D.text(s, '중복 상태 (4, 3) 은 제외', 8.75, 4.12, 2.1, 0.28, size=9, color=C['muted'], valign='m')
    D.text(s, '목표 상태 도달', 10.28, 3.61, 1.6, 0.28, size=9.5, bold=True,
           color=C['limeDeep'], valign='m')
    for i, (k, v) in enumerate([('탐색 순서', '(0,0) → (4,0) → (0,3) → (4,3) → (1,3) → (3,0)'),
                                ('최단 경로', '(0,0) → (0,3) → (3,0)   —   두 번의 작업으로 해결')]):
        y = 4.85 + i * 0.78
        D.card(s, M, y, CW, 0.68, C['charcoal'] if i else C['white'], None if i else C['line'])
        D.text(s, k, M + 0.35, y, 1.6, 0.68, size=11.5, bold=True,
               color=C['lime'] if i else C['limeDeep'], valign='m')
        D.text(s, v, M + 2.05, y, 9.7, 0.68, size=12, bold=bool(i), font=FN,
               color=C['white'] if i else C['body'], valign='m')
    D.pnum(s, 41)

    # ── 42. 마무리 · 진로 ──────────────────────
    s = D.dark(p)
    D.head(s, '정리하며', '인공지능은 아직도 발전 중이다',
           '스스로 점검하고, 이 분야가 어떤 진로로 이어지는지도 살펴보자.', dk=True)
    D.card(s, M, 2.2, 7.5, 3.35, C['charcoal'], C['lineD'])
    D.text(s, '스스로 점검하기', M + 0.32, 2.4, 4, 0.34, size=13.5, bold=True,
           color=C['lime'], valign='m')
    chk = [('인공지능의 지능적 판단을 바탕으로 실생활 및 학문 분야의 문제 해결 사례를 비교 · 분석할 수 있는가?', '14쪽'),
           ('인공지능에서 탐색의 중요성을 이해하고 문제 해결을 위한 탐색 과정을 설계할 수 있는가?', '26쪽'),
           ('맹목적 탐색과 정보 이용 탐색의 차이를 중심으로 지능적 탐색의 원리를 파악할 수 있는가?', '26쪽'),
           ('지능적 탐색이 필요한 문제를 찾아 정보 이용 탐색 알고리즘을 적용할 수 있는가?', '26쪽'),
           ('규칙과 사실을 활용하여 지식을 표현하고, 새로운 지식을 추론하여 생성할 수 있는가?', '42쪽')]
    for i, (t, pg) in enumerate(chk):
        y = 2.8 + i * 0.53
        D.card(s, M + 0.32, y + 0.09, 0.26, 0.26, C['slate'], C['gray'], 0.05)
        D.text(s, t, M + 0.72, y, 5.85, 0.44, size=10, color=C['mutedD'], valign='m', ls=1.15)
        D.text(s, pg, M + 6.6, y, 0.7, 0.42, size=9.5, font=FN, color=C['lime'],
               align='r', valign='m')
    D.card(s, 8.4, 2.2, 4.33, 3.35, C['lime'])
    D.text(s, '나의 꿈 · 나의 미래', 8.72, 2.4, 3.7, 0.34, size=13.5, bold=True,
           color=C['ink'], valign='m')
    for i, (job, d) in enumerate([('자연어 처리 전문가', '컴퓨터가 사람의 언어를 이해하고 생성하도록 연구한다. 자동 번역 · 챗봇 등을 개발한다.'),
                                  ('인공지능 연구원', '컴퓨터가 인간처럼 학습하고 판단하도록 하는 인공지능 기술을 연구 · 개발한다.')]):
        y = 2.82 + i * 1.15
        D.text(s, job, 8.72, y, 3.7, 0.34, size=12.5, bold=True, color=C['ink'], valign='m')
        D.text(s, d, 8.72, y + 0.34, 3.7, 0.7, size=10, color=C['olive'], ls=1.25)
    D.text(s, '필요한 역량  ·  알고리즘 지식 · 프로그래밍 · 창의성 · 데이터 분석 능력',
           8.72, 5.08, 3.7, 0.34, size=9.5, bold=True, color=C['olive'], valign='m')
    D.link_btn(s, M, 5.85, 3.4, '커리어넷에서 직업 찾아보기', 'https://www.career.go.kr/', dk=True)
    D.text(s, '다음 단원 —  Ⅱ. 인공지능과 학습에서는 데이터로부터\n스스로 지식을 만들어 내는 기계학습을 배운다.',
           4.3, 5.85, 8.43, 0.6, size=12, bold=True, color=C['lime'], valign='m', ls=1.25)
    D.pnum(s, 42, True)
