# -*- coding: utf-8 -*-
"""슬라이드 10~17 : 01 인공지능의 원리(후반)"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 10. 인공지능의 개념과 특성 ─────────────
    s = D.light(p)
    D.head(s, '2차시  ·  교과서 16쪽', '인공지능의 개념과 특성',
           '인공지능(AI, Artificial Intelligence)은 인간의 지능적인 판단과 행위를 컴퓨터로 흉내 내어 구현한 것이다.')
    items = [('1', '문제 해결', '다양한 상황을 미리 고려하여 가장 좋은 선택을 하는 것', '체스 · 스도쿠\n내비게이션 · 로봇 팔'),
             ('2', '추론', '주어진 사실로부터 새로운 사실과 지식을 이끌어 내는 것', '전문가 시스템\n퀴즈 쇼 왓슨'),
             ('3', '학습', '경험이 반영된 예시 데이터로부터 일반화된 모델을 만들어 내는 것', '분류 · 예측\n군집 시스템'),
             ('4', '인식', '이미지 · 소리 · 언어 등을 인식하고 이해하는 것', '음성 인식 · 번역\n컴퓨터 비전'),
             ('5', '생성', '주어진 상황이나 조건에 따라 이미지 · 언어 · 소리를 생성해 내는 것', '그림 생성\n언어 생성')]
    cw, gy, ch = 2.32, 2.15, 3.05
    for i, (n, t, d, ex) in enumerate(items):
        x = M + i * (cw + 0.13)
        odd = i % 2
        D.card(s, x, gy, cw, ch, C['paper'] if odd else C['limeTin2'], C['line'])
        D.chip(s, x + 0.26, gy + 0.26, n, 0.38, 12,
               C['charcoal'] if odd else C['lime'], C['lime'] if odd else C['ink'])
        D.text(s, t, x + 0.26, gy + 0.76, cw - 0.52, 0.4, size=15, bold=True, color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.26, gy + 1.2, cw - 0.52, 1.15, size=11, color=C['body'], ls=1.3)
        D.text(s, ex, x + 0.26, gy + ch - 0.85, cw - 0.52, 0.62, size=9.5, bold=True,
               color=C['limeDeep'], ls=1.2)
    D.card(s, M, 5.45, CW, 0.85, C['charcoal'])
    D.rich(s, [dict(t='용어의 탄생   ', b=True, color=C['lime']),
               dict(t='1956년 미국 다트머스 대학교 학회에서 존 매카시가 ‘인공지능(Artificial Intelligence)’이라는 용어를 처음 사용하였다.', color=C['white'])],
           M + 0.42, 5.45, CW - 0.84, 0.85, size=12.5, valign='m')
    D.pnum(s, 10)

    # ── 11. 분야별 문제 해결 사례 ──────────────
    s = D.light(p)
    D.head(s, '2차시  ·  교과서 18~19쪽', '인공지능은 어떤 문제를 해결하고 있을까?',
           '기존에는 해결하기 어렵거나 불가능했던 일들이 인공지능으로 해결 가능해졌다.')
    items = [('의료', 'X-ray · MRI 영상을 분석하여 의료 진단, 암 치료 방법 제안, 유전자 발견으로 의사의 진료를 돕는다.', '분류와 예측 · 맞춤형 추천 · 탐색 발견'),
             ('교통', '실시간 교통 데이터를 분석하여 교통난을 해소하고 흐름을 원활하게 하는 방안을 제시한다.', '학습 · 문제 해결'),
             ('금융', '부적절한 사용자의 패턴 인식, 대출 심사, 금융 상품 추천 등에 이용한다.', '분류 · 맞춤형 평가 · 맞춤형 추천'),
             ('환경', '위성 영상으로 산림 파괴 지역을 모니터링하고, 환경 데이터로 대기질을 예측한다.', '학습 · 예측'),
             ('언어학', '새로운 방식의 소설 집필, 다양한 문헌 분석, 자동 번역 등에 이용한다.', '생성 · 이해'),
             ('문화 · 예술 · 스포츠', '음악 작곡, 미술 작품 제작, 선수의 몸 상태와 상대 전력 분석에 이용한다.', '생성 · 예측')]
    cw, ch = 3.93, 1.72
    for i, (tag, d, k) in enumerate(items):
        col, row = i % 3, i // 3
        x, y = M + col * (cw + 0.17), 2.1 + row * (ch + 0.25)
        D.card(s, x, y, cw, ch, C['paper'], C['line'])
        D.pill(s, x + 0.26, y + 0.22, 2.0 if len(tag) > 4 else 1.15, 0.34, tag, 10.5)
        D.text(s, d, x + 0.26, y + 0.68, cw - 0.52, 0.66, size=11, color=C['body'], ls=1.28)
        D.text(s, k, x + 0.26, y + ch - 0.48, cw - 0.52, 0.3, size=9.5, bold=True,
               color=C['limeDeep'], valign='m')
    D.text(s, '이 외에도 맞춤형 추천 서비스, 얼굴 인식, 스마트홈 디바이스, 과학 · 사회 · 수학 · 물리 분야 등에서 다양한 문제를 해결하고 있다.',
           M, 6.0, CW, 0.4, size=11.5, color=C['muted'], valign='m')
    D.pnum(s, 11)

    # ── 12. 활동 1 ─────────────────────────────
    s = D.actbg(p)
    D.head(s, '활동 1  ·  조사 · 수집 · 탐색  ·  교과서 17쪽', '검색 분야 인공지능 체험해 보기',
           '스마트폰 앱의 ‘렌즈’ 기능으로 주변 식물의 이름을 알아보자. 이미지로 정보를 검색해 주는 인공지능 기능이다.')
    steps = [('1', '앱 준비하기', '구글 또는 네이버 앱을 설치한 후, 앱에서 렌즈 기능을 실행한다.'),
             ('2', '촬영하고 확인하기', '이름을 알고 싶은 식물을 촬영한다. 어떤 결과가 나오는지 확인해 보자.'),
             ('3', '기능 넓혀 보기', '번역 · 쇼핑 메뉴도 활용해 보자. 주변 사물을 촬영해 비교하거나 외국어로 된 글을 번역해 본다.')]
    cw, gy, ch = 3.93, 2.2, 1.95
    for i, (n, t, d) in enumerate(steps):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, C['white'], C['line'])
        D.chip(s, x + 0.3, gy + 0.28, n)
        D.text(s, t, x + 0.85, gy + 0.25, cw - 1.15, 0.48, size=14.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.3, gy + 0.92, cw - 0.6, 0.9, size=11.5, color=C['body'], ls=1.3)
    D.card(s, M, 4.45, 5.9, 1.05, C['white'], C['line'])
    D.text(s, '사용할 수 있는 앱', M + 0.3, 4.6, 3, 0.3, size=10.5, bold=True,
           color=C['limeDeep'], valign='m')
    for i, t in enumerate(['구글 렌즈', '네이버 스마트 렌즈']):
        D.pill(s, M + 0.3 + i * 2.05, 4.92, 1.9, 0.4, t, 11, C['limeTin2'])
    D.card(s, 6.83, 4.45, 5.9, 1.05, C['charcoal'])
    D.text(s, '정리 질문 —  렌즈 기능은 인공지능의\n여섯 가지 지능 중 무엇을 사용했을까?',
           7.13, 4.45, 5.3, 1.05, size=12, bold=True, color=C['lime'], valign='m', ls=1.25)
    D.card(s, M, 5.7, CW, 0.85, C['white'], C['line'])
    D.rich(s, [dict(t='더 생각해 보기   ', b=True, color=C['limeDeep']),
               dict(t='이 기능이 잘못된 답을 내놓는다면 어떤 경우일까? 인공지능이 “실수할 수 있다”는 것은 무엇을 의미할까?', color=C['body'])],
           M + 0.3, 5.7, CW - 0.6, 0.85, size=12, valign='m')
    D.pnum(s, 12)

    # ── 13. AI 이야기 — 화성 탐사 로봇 ─────────
    s = D.dark(p)
    D.head(s, 'AI 이야기  ·  교과서 17쪽', '화성 탐사 로봇에게 필요한 지능적 특성',
           '생명체가 살 수 있는 환경을 찾기 위해 화성으로 보낸 탐사 로봇(큐리오시티)에는 어떤 지능이 필요할까?', dk=True)
    items = [('문제 해결', '목표 탐사 지점까지 안전하게 이동하려면 다양한 변수를 고려한 경로를 설정해야 한다.'),
             ('추론', '화성의 지질학적 특징을 분석하기 위해 수집된 데이터로 지질학적 구조를 추론할 수 있다.'),
             ('학습', '수집된 데이터와 경험을 바탕으로 이동 경로를 재설정하고 더 효율적인 자료 수집을 한다.'),
             ('인식', '센서로 주변을 인식하고 장애물을 피하거나 이동할 수 있다.'),
             ('생성', '수집된 데이터를 바탕으로 보고서를 쓰거나 지도를 작성할 수 있다.')]
    cw, gy, ch = 2.32, 2.25, 2.7
    for i, (t, d) in enumerate(items):
        x = M + i * (cw + 0.13)
        D.card(s, x, gy, cw, ch, C['charcoal'], C['lineD'])
        D.text(s, t, x + 0.26, gy + 0.28, cw - 0.52, 0.42, size=14.5, bold=True,
               color=C['lime'], valign='m')
        D.text(s, d, x + 0.26, gy + 0.85, cw - 0.52, 1.6, size=11, color=C['mutedD'], ls=1.35)
    D.text(s, '생각해 보기 —  화성에서는 지구와 교신하는 데 몇 분이 걸린다. 그래서 로봇은 왜 스스로 판단해야 할까?',
           M, 5.35, CW, 0.45, size=12.5, bold=True, color=C['white'], valign='m')
    D.pnum(s, 13, True)

    # ── 14. AI 역사 타임라인 ───────────────────
    s = D.light(p)
    D.head(s, '2차시  ·  교과서 20~21쪽', '인공지능의 역사 한눈에 보기',
           '기술이 먼저 등장하고, 몇 년 뒤 우리가 쓰는 제품으로 이어진다. 두 줄을 위아래로 비교해 보자.')
    tech = [('1950', '튜링 테스트'), ('1956', 'AI 용어 등장'), ('1958', '퍼셉트론'),
            ('1980', '결정트리 ID3'), ('1986', '역전파'), ('2001', '랜덤 포레스트'),
            ('2006', '딥러닝'), ('2014', 'GAN'), ('2017', '트랜스포머')]
    prod = [('1966', '엘리자'), ('1969', '쉐이키'), ('1972', '마이신'), ('1996', '북매치'),
            ('1997', '딥블루'), ('2011', '왓슨'), ('2014', '알렉사'), ('2016', '알파고'),
            ('2020', 'GPT-3'), ('2023', 'GPT-4')]

    def row(label, arr, y, dk):
        D.text(s, label, M, y - 0.36, 3, 0.3, size=11.5, bold=True,
               color=C['charcoal'] if dk else C['limeDeep'], valign='m')
        gap = 0.1
        cw = (CW - gap * (len(arr) - 1)) / len(arr)
        for i, (yr, nm) in enumerate(arr):
            x = M + i * (cw + gap)
            D.card(s, x, y, cw, 1.42, C['charcoal'] if dk else C['limeTin2'])
            D.text(s, yr, x + 0.06, y + 0.34, cw - 0.12, 0.34, size=13.5, bold=True, font=FN,
                   color=C['lime'] if dk else C['limeDeep'], align='c', valign='m')
            D.text(s, nm, x + 0.05, y + 0.74, cw - 0.1, 0.5, size=9.5,
                   color=C['white'] if dk else C['charcoal'], align='c', valign='t', ls=1.2)
    row('기술의 역사', tech, 2.35, True)
    row('제품의 역사', prod, 4.55, False)
    D.text(s, '1950 튜링 테스트 → 1956 다트머스 회의 → 1958 퍼셉트론 …  기초 기술이 쌓인 뒤에야 엘리자 · 딥블루 · 알파고 · GPT 같은 제품이 나올 수 있었다.',
           M, 6.25, CW, 0.4, size=11.5, color=C['muted'], valign='m')
    D.pnum(s, 14)

    # ── 15. 지능 에이전트 ──────────────────────
    s = D.light(p)
    D.head(s, '3차시  ·  교과서 22쪽', '인공지능 시스템의 에이전트 구조',
           '지능 에이전트 — 상대방이나 주변 환경과 반복적으로 상호 작용하면서 지능적인 판단과 행동으로 목표를 달성하는 구조를 가진 시스템')
    D.card(s, M, 2.15, 7.6, 3.35, C['paper'], C['line'])
    D.card(s, M + 0.4, 2.5, 3.5, 2.6, C['charcoal'])
    D.text(s, '지능 에이전트', M + 0.4, 2.65, 3.5, 0.34, size=13, bold=True, color=C['lime'],
           align='c', valign='m')
    D.card(s, M + 0.75, 3.1, 2.8, 1.25, C['slate'])
    D.text(s, '인공지능', M + 0.75, 3.22, 2.8, 0.32, size=13, bold=True, color=C['white'],
           align='c', valign='m')
    D.text(s, '지능적 판단 · 문제 해결\n추론 · 학습 · 인식', M + 0.75, 3.56, 2.8, 0.7, size=10,
           color=C['mutedD'], align='c', ls=1.2)
    D.text(s, '상황 판단        행동 결정', M + 0.4, 4.5, 3.5, 0.35, size=11, bold=True,
           color=C['lime'], align='c', valign='m')
    D.card(s, M + 5.0, 3.1, 2.5, 1.45, C['white'], C['line'])
    D.text(s, '환경 · 인간', M + 5.0, 3.1, 2.5, 1.45, size=14, bold=True, color=C['charcoal'],
           align='c', valign='m')
    D.text(s, '입력 · 인식  ←', M + 3.88, 3.28, 1.2, 0.3, size=9.5, bold=True,
           color=C['limeDeep'], align='c', valign='m')
    D.conn(s, M + 3.95, 3.64, M + 5.0, 3.64, C['limeMid'], 1.5)
    D.text(s, '→  출력 · 행동', M + 3.88, 3.92, 1.2, 0.3, size=9.5, bold=True,
           color=C['limeDeep'], align='c', valign='m')
    D.conn(s, M + 3.95, 4.28, M + 5.0, 4.28, C['limeMid'], 1.5)
    D.text(s, '목표를 달성할 때까지 반복', M + 0.4, 5.16, 7.1, 0.3, size=10, color=C['muted'],
           align='c', valign='m')
    D.card(s, 8.6, 2.15, 4.13, 3.35, C['limeTin2'], C['line'])
    D.text(s, '지능 에이전트의 예', 8.9, 2.35, 3.5, 0.34, size=12.5, bold=True,
           color=C['charcoal'], valign='m')
    for i, t in enumerate(['챗봇 시스템', '로봇 청소기', '맞춤형 도서 추천', '알파고', '자율주행 자동차']):
        D.pill(s, 8.9, 2.82 + i * 0.5, 3.5, 0.42, t, 11, C['white'], C['charcoal'])
    D.card(s, M, 5.68, CW, 0.88, C['charcoal'])
    D.rich(s, [dict(t='예)  ', b=True, color=C['lime']),
               dict(t='챗봇 시스템은 사용자의 대화를 이해하고(인식) → 의도를 파악하여(판단) → 답변을 생성한다(행동). 사용자가 만족하여 대화를 마칠 때까지 이 과정을 반복한다.', color=C['white'])],
           M + 0.42, 5.68, CW - 0.84, 0.88, size=12, valign='m')
    D.pnum(s, 15)

    # ── 16. 일반 SW vs AI SW + 활동 2 ──────────
    s = D.actbg(p)
    D.head(s, '활동 2  ·  조사 · 분석 · 발표  ·  교과서 23~24쪽',
           '일반 소프트웨어와 인공지능 소프트웨어 구분하기',
           '상품에 “인공지능”이라는 이름이 붙었다고 해서 모두 지능적 기능이 있는 것은 아니다.')
    D.card(s, M, 2.15, 6.2, 2.4, C['white'], C['line'])
    colx, colw = [M + 0.25, M + 1.75, M + 3.95], [1.4, 2.1, 2.1]
    rows = [('구분', '일반 소프트웨어', '인공지능 소프트웨어'),
            ('처리하는 일', '단순한 자료 저장, 반복적인\n계산, 고정된 반복과 선택', '판단과 결정, 추론과 학습,\n계획과 예측'),
            ('분야', '대량의 데이터 처리,\n수식 계산 등', '질병 진단, 맞춤형 추천,\n문자와 음성 인식 등')]
    for ri, r in enumerate(rows):
        yy = 2.32 if ri == 0 else 2.32 + 0.45 + (ri - 1) * 0.9
        hh = 0.4 if ri == 0 else 0.85
        for ci, cell in enumerate(r):
            D.text(s, cell, colx[ci], yy, colw[ci], hh, size=11 if ri == 0 else 10.5,
                   bold=(ri == 0 or ci == 0),
                   color=C['limeDeep'] if ri == 0 else C['body'], valign='m', ls=1.2)
        if ri < 2:
            yl = yy + (0.42 if ri == 0 else 0.87)
            D.conn(s, M + 0.25, yl, M + 5.95, yl, C['line'], 0.75)
    D.card(s, M, 4.72, 6.2, 1.55, C['charcoal'])
    D.text(s, '판단 기준', M + 0.3, 4.88, 3, 0.3, size=11, bold=True, color=C['lime'], valign='m')
    D.bullets(s, ['정해진 절차대로만 처리하는가?  →  일반 소프트웨어',
                  '스스로 인식 · 판단 · 학습하는가?  →  인공지능 소프트웨어'],
              M + 0.3, 5.22, 5.6, 0.9, size=12, color=C['white'], sa=6, ls=1.2)
    D.card(s, 7.05, 2.15, 5.68, 4.12, C['white'], C['line'])
    D.text(s, '다음은 어느 쪽일까?', 7.35, 2.35, 4, 0.36, size=14, bold=True,
           color=C['charcoal'], valign='m')
    for i, t in enumerate(['① 회계 소프트웨어에서 입력된 수치로 세금을 계산해 주는 기능',
                           '② 사람이 1시간 이상 방에 없으면 자동으로 꺼지는 에어컨',
                           '③ 카메라로 얼굴을 인식해 성별이나 나이에 따라 다르게 말하는 곰 인형',
                           '④ 버튼을 눌러서 계산하는 전자계산기',
                           '⑤ 리모컨으로만 움직이는 장난감 로봇']):
        y = 2.85 + i * 0.62
        D.card(s, 7.35, y, 5.08, 0.52, C['limeTin2'])
        D.text(s, t, 7.55, y, 4.75, 0.52, size=10.5, color=C['body'], valign='m')
    D.text(s, '② 는 왜 애매할까?  “자동”과 “지능”의 차이를 이야기해 보자.', 7.35, 5.95, 5.1, 0.3,
           size=10.5, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 16)

    # ── 17. AI 시스템의 특성 ───────────────────
    s = D.light(p)
    D.head(s, '3차시  ·  교과서 22~23쪽', '인공지능 시스템의 세 가지 특성',
           '인공지능은 그 자체로 쓰이기보다 컴퓨터 시스템 구조 안에 통합되어 사용된다.')
    items = [('01', '인공지능 기능을 가진 소프트웨어', '소프트웨어 시스템 안에서 인공지능이 지능적인 기능을 담당한다. 온라인 서점의 도서 추천 기능처럼 기존 시스템에 추가되는 형태가 많다.'),
             ('02', '자율적으로 판단하고 행동하는 지능 에이전트', '주어진 목적을 효율적으로 달성하는 방향으로 스스로 판단하고 행동한다. 추론, 학습, 문제 해결 전략, 인식과 이해 등을 포함한다.'),
             ('03', '실수 가능성이 있는 시스템', '기계학습 모델은 개발자도 동작을 완전히 파악하기 어렵다. 작은 오류와 실수를 예상해야 하며, 어느 정도의 오류를 허용하는 곳에서 사용할 수 있다.')]
    cw, gy, ch = 3.93, 2.2, 3.2
    for i, (n, t, d) in enumerate(items):
        x = M + i * (cw + 0.17)
        last = (i == 2)
        D.card(s, x, gy, cw, ch, C['charcoal'] if last else C['paper'], None if last else C['line'])
        D.chip(s, x + 0.32, gy + 0.3, n, 0.44, 13,
               C['lime'] if last else C['charcoal'], C['ink'] if last else C['lime'])
        D.text(s, t, x + 0.32, gy + 0.9, cw - 0.64, 0.9, size=15, bold=True,
               color=C['white'] if last else C['charcoal'], ls=1.2)
        D.text(s, d, x + 0.32, gy + 1.88, cw - 0.64, 1.15, size=11.5,
               color=C['mutedD'] if last else C['body'], ls=1.35)
    D.card(s, M, 5.68, CW, 0.88, C['limeTin2'])
    D.text(s, '생각해 보기 —  인공지능이 실수할 수 있다면, 어떤 분야에는 써도 되고 어떤 분야에는 쓰지 말아야 할까?',
           M + 0.42, 5.68, CW - 0.84, 0.88, size=13, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 17)
