# -*- coding: utf-8 -*-
"""Ⅱ단원 슬라이드 1~11 : 도입 + 01 기계학습과 데이터(전반)"""
import deck as D
from deck import C, F, FN, M, CW, W

ML01 = 'https://yeji-log.github.io/AI_practice/ml-01.html'


def build(p):
    # ── 1. 타이틀 ──────────────────────────────
    s = D.dark(p)
    D.text(s, '고등학교 인공지능 기초  ·  Ⅱ단원', M, 1.55, CW, 0.3, size=13, bold=True,
           color=C['lime'], valign='m', spc=1.2)
    D.text(s, '인공지능과 학습', M, 1.95, 9.5, 1.15, size=52, bold=True, color=C['white'], valign='m')
    D.text(s, '사람이 규칙을 짜 주던 시대에서, 데이터가 스스로 규칙을 만들어 내는 시대로',
           M, 3.15, 10.5, 0.4, size=14.5, color=C['mutedD'], valign='m')
    for i, (n, t, sub) in enumerate([
            ('01', '기계학습과 데이터', '문제 정의 · 데이터 수집 · 전처리 · 핵심 속성'),
            ('02', '기계학습 알고리즘', '지도 · 비지도 · 강화 · 회귀 · 분류 · 군집'),
            ('03', '인공 신경망과 딥러닝', '퍼셉트론 · 역전파 · 컴퓨터 비전 · 자연어 처리')]):
        x, w = M + i * 4.11, 3.85
        D.card(s, x, 4.15, w, 1.5, C['charcoal'], C['lineD'], 0.1)
        D.chip(s, x + 0.32, 4.45, n, 0.4, 13)
        D.text(s, t, x + 0.85, 4.42, w - 1.1, 0.4, size=15, bold=True, color=C['white'], valign='m')
        D.text(s, sub, x + 0.32, 4.98, w - 0.64, 0.5, size=10.5, color=C['mutedD'], ls=1.2)
    D.text(s, '교과서 58~166쪽  ·  총 12차시 구성  ·  수행평가 포함', M, 6.15, CW, 0.32,
           size=11, color=C['dim'], valign='m')

    # ── 2. 생각에 날개 달기 ────────────────────
    s = D.light(p)
    D.head(s, '생각에 날개 달기  ·  교과서 58쪽', '이 문제, 어떤 방법으로 풀어야 할까?',
           '“우리 가게 월 평균 매출액을 예측해 볼 수 있을까?” — 주어진 문제를 해결할 방법부터 찾아보자.')
    # 좌 : 두 갈래 비교
    cw, cy, ch = 5.95, 2.05, 2.9
    cols = [('전통적 프로그래밍', '사람이 규칙을 만든다', C['paper'],
             ['해결 방법을 사람이 직접 프로그램으로 만든다.',
              '규칙을 명시적으로 표현할 수 있을 때 쓴다.',
              '예)  평균 = (국어 + 수학) / 2',
              '예)  급여 계산, 성적 정렬, 계산기']),
            ('기계학습', '데이터가 규칙을 만든다', C['limeTin2'],
             ['해결 방법을 사람이 만들기 힘든 경우에 쓴다.',
              '데이터를 학습해 모델로 대신 만들어 낸다.',
              '예)  개와 고양이 사진 구분하기',
              '예)  얼굴 사진으로 감정 상태 파악하기'])]
    for i, (t, tag, fill, items) in enumerate(cols):
        x = M + i * (cw + 0.23)
        D.card(s, x, cy, cw, ch, fill, C['line'])
        D.text(s, t, x + 0.34, cy + 0.24, 3.2, 0.38, size=17, bold=True, color=C['charcoal'], valign='m')
        D.pill(s, x + cw - 2.55, cy + 0.26, 2.2, 0.34, tag, 9.5,
               C['lime'] if i else C['white'], C['ink'] if i else C['body'])
        D.bullets(s, items, x + 0.34, cy + 0.82, cw - 0.68, ch - 1.05, size=11.5, sa=7, ls=1.2)
    # 하단 : 판단 흐름
    fy = 5.15
    D.card(s, M, fy, CW, 0.72, C['paper'], C['line'])
    flow = [('주어진 문제', C['white']), ('전통적 프로그래밍으로\n해결 가능한가?', C['white']),
            ('기계학습으로\n해결 가능한가?', C['limeTin2']), ('데이터가 충분한가?', C['limeTin2']),
            ('모델 학습 · 생성', C['lime'])]
    bw = 2.18
    for i, (t, fill) in enumerate(flow):
        x = M + 0.18 + i * (bw + 0.22)
        D.card(s, x, fy + 0.1, bw, 0.52, fill, C['line'] if fill != C['lime'] else None)
        D.text(s, t, x + 0.06, fy + 0.1, bw - 0.12, 0.52, size=9, bold=True, color=C['charcoal'],
               align='c', valign='m', ls=1.05)
        if i < len(flow) - 1:
            D.text(s, '→', x + bw + 0.02, fy + 0.1, 0.2, 0.52, size=12, bold=True,
                   color=C['muted'], font=FN, align='c', valign='m')
    D.text(s, '[발문]  “월 평균 매출액을 예측하려면 둘 중 어느 방법이 좋을까?”', M, 6.05, 7.5, 0.4,
           size=12, bold=True, color=C['limeDeep'], valign='m')
    D.link_btn(s, W - M - 3.1, 6.03, 3.1, '도입 동영상 보기', 'https://dtqr.kr/v0U3jUb')
    D.pnum(s, 2)

    # ── 3. 미리 보는 AI ────────────────────────
    s = D.light(p)
    D.head(s, '미리 보는 AI  ·  교과서 59쪽', '모델 구현 과정 — 이 단원의 전체 지도',
           '문제를 정의하고, 데이터를 모으고, 모델을 만들어 평가한다. 이 네 단계가 Ⅱ단원 전체의 뼈대다.')
    steps = [('1', '문제 정의하기', '지도학습 또는 비지도학습으로\n해결 가능한가?', '60쪽'),
             ('2', '데이터 수집 · 전처리', '적절한 데이터가 있는가?\n결측치 · 이상치 · 정규화', '67쪽'),
             ('3', '모델 생성하기', '어떤 모델과 알고리즘을\n사용할 것인가?', '92쪽'),
             ('4', '모델 평가하기', '성능이 부족하면\n단계 3으로 되돌아간다', '94쪽')]
    cw, gy, ch = 2.92, 2.1, 1.95
    for i, (n, t, d, pg) in enumerate(steps):
        x = M + i * (cw + 0.15)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i in (0, 3) else C['paper'], C['line'])
        D.chip(s, x + 0.28, gy + 0.26, n, 0.4, 13)
        D.text(s, t, x + 0.8, gy + 0.24, cw - 1.05, 0.42, size=13.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.28, gy + 0.82, cw - 0.56, 0.75, size=11, color=C['body'], ls=1.25)
        D.text(s, '교과서 ' + pg, x + 0.28, gy + ch - 0.45, cw - 0.56, 0.3, size=9.5,
               color=C['muted'], valign='m')
        if i < 3:
            D.text(s, '→', x + cw - 0.02, gy, 0.19, ch, size=15, bold=True, color=C['muted'],
                   font=FN, align='c', valign='m')
    D.text(s, '어떤 모델과 알고리즘을 쓸까?', M, 4.4, 5, 0.32, size=12, bold=True,
           color=C['limeDeep'], valign='m')
    algos = [('수칫값 예측', '선형 회귀 등', '교과서 96쪽', '02'),
             ('분류', 'kNN · 결정트리 · 신경망 · 딥러닝', '교과서 106쪽', '02'),
             ('군집', 'k-평균 등', '교과서 118쪽', '02')]
    aw = 3.93
    for i, (t, d, pg, sec) in enumerate(algos):
        x = M + i * (aw + 0.17)
        D.card(s, x, 4.78, aw, 1.05, C['charcoal'])
        D.text(s, t, x + 0.3, 4.92, aw - 0.6, 0.34, size=13.5, bold=True, color=C['lime'], valign='m')
        D.text(s, d, x + 0.3, 5.26, aw - 0.6, 0.3, size=10.5, color=C['mutedD'], valign='m')
        D.text(s, pg, x + aw - 1.5, 5.26, 1.2, 0.3, size=9.5, color=C['dim'],
               align='r', valign='m')
    D.text(s, '최종 모델이 완성되면 →  모델을 탑재한 인공지능 시스템으로 문제를 해결한다.',
           M, 6.05, CW, 0.4, size=12, bold=True, color=C['charcoal'], valign='m')
    D.pnum(s, 3)

    # ── 4. 단원 지도 ───────────────────────────
    s = D.light(p)
    D.head(s, 'OVERVIEW', '이 단원에서 무엇을 배울까?',
           '기계학습을 활용하여 해결할 수 있는 문제를 정의하고, 문제 해결 과정에서 필요한 데이터와 모델을 활용하여 문제를 효과적으로 해결하는 능력을 기른다.')
    secs = [('01', '기계학습과 데이터', '60~87쪽',
             ['기계학습의 개념과 문제 정의', '데이터의 유형 — 정형 · 비정형',
              '데이터 수집 방법과 고려 사항', '전처리와 핵심 속성 추출']),
            ('02', '기계학습 알고리즘', '88~125쪽',
             ['지도 · 비지도 · 강화 학습', '모델의 학습과 성능 평가',
              '회귀 — 선형 회귀 · 오차 함수 · R²', '분류와 군집 — kNN · 결정트리 · k-평균']),
            ('03', '인공 신경망과 딥러닝', '126~161쪽',
             ['퍼셉트론과 다층 신경망', '순전파 · 역전파 · 활성화 함수',
              '컴퓨터 비전과 합성곱 신경망', '음성 인식 · 자연어 처리 · 생성형 AI'])]
    cw, gy, ch = 3.93, 2.2, 2.75
    for i, (n, t, pg, its) in enumerate(secs):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, C['paper'], C['line'])
        D.chip(s, x + 0.3, gy + 0.28, n)
        D.text(s, t, x + 0.85, gy + 0.25, cw - 1.15, 0.48, size=15, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, '교과서 ' + pg, x + 0.3, gy + 0.78, cw - 0.6, 0.26, size=9.5,
               color=C['muted'], valign='m')
        D.bullets(s, its, x + 0.3, gy + 1.12, cw - 0.6, 1.5, size=11, sa=5, ls=1.15)
    D.text(s, '차시 흐름', M, 5.15, 2, 0.3, size=11, bold=True, color=C['limeDeep'], valign='m')
    steps = ['1차시\n기계학습이란', '2차시\n데이터의 유형·수집', '3차시\n전처리·핵심 속성',
             '4차시\n기계학습의 유형', '5차시\n모델 학습과 평가', '6차시\n회귀 모델',
             '7차시\n분류와 군집', '8차시\n인공 신경망', '9차시\n딥러닝 활용', '10~12차시\n수행평가']
    sw = 1.15
    for i, t in enumerate(steps):
        x = M + i * (sw + 0.09)
        D.card(s, x, 5.5, sw, 0.85, C['limeTin2'] if i >= 9 else (C['paper'] if i % 2 else C['white']),
               C['line'])
        D.text(s, t, x + 0.05, 5.5, sw - 0.1, 0.85, size=8.5, color=C['charcoal'],
               align='c', valign='m', ls=1.2)
    D.text(s, '성취기준  ·  기계학습을 적용할 문제를 정의하고 데이터를 수집·가공하여 핵심 속성을 추출하며, 적합한 알고리즘으로 모델을 학습·평가할 수 있다.',
           M, 6.55, CW, 0.35, size=10.5, color=C['muted'], valign='m')
    D.pnum(s, 4)

    # ── 5. 섹션 01 ─────────────────────────────
    s = D.dark(p)
    D.text(s, '01', M, 1.75, 3, 1.6, size=96, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, '기계학습과 데이터', M, 3.35, 8, 0.85, size=38, bold=True, color=C['white'], valign='m')
    D.text(s, '교과서 60~87쪽  ·  1~3차시', M, 4.25, 6, 0.35, size=12, color=C['dim'], valign='m')
    D.bullets(s, ['왜 기계학습이 필요한가 — 전통적 프로그래밍과의 차이',
                  '기계학습으로 해결할 수 있는 문제 유형 여섯 가지',
                  '데이터의 유형 — 수치형 · 범주형 / 정형 · 비정형',
                  '데이터 수집 · 탐색 · 전처리 · 핵심 속성 추출'],
              7.3, 2.4, 5.4, 2.6, size=13, color=C['mutedD'], bullet='▪', sa=12, ls=1.2, valign='m')
    D.text(s, '학습 목표  ·  기계학습을 적용할 문제를 정의하고 문제 해결에 필요한 데이터를 선정·수집하며, 수집한 데이터를 가공하여 핵심 속성을 추출할 수 있다.',
           M, 5.45, CW, 0.5, size=11.5, color=C['lime'], valign='m')
    D.pnum(s, 5, True)

    # ── 6. 왜 기계학습이 필요할까 ──────────────
    s = D.light(p)
    D.head(s, '1차시  ·  01 기계학습과 데이터  ·  교과서 61쪽', '왜 기계학습이 필요할까?',
           '모든 문제가 명시적인 규칙으로 표현되는 것은 아니다. 규칙을 쓸 수 없을 때 무엇을 해야 할까?')
    cw, cy, ch = 5.95, 2.05, 3.15
    D.card(s, M, cy, cw, ch, C['paper'], C['line'])
    D.text(s, '전통적 프로그래밍으로 해결 가능', M + 0.34, cy + 0.24, cw - 0.68, 0.4,
           size=15.5, bold=True, color=C['charcoal'], valign='m')
    D.card(s, M + 0.34, cy + 0.78, cw - 0.68, 0.62, C['white'], C['line'])
    D.text(s, '입력   →   규칙(프로그램)   →   출력', M + 0.34, cy + 0.78, cw - 0.68, 0.62,
           size=12.5, bold=True, color=C['charcoal'], align='c', valign='m')
    D.card(s, M + 0.34, cy + 1.5, cw - 0.68, 0.5, C['limeTin2'])
    D.text(s, '평균 = (국어 + 수학) / 2', M + 0.34, cy + 1.5, cw - 0.68, 0.5, size=12,
           bold=True, color=C['limeDeep'], font=FN, align='c', valign='m')
    D.bullets(s, ['규칙을 명시적으로 표현할 수 있다',
                  '사람이 직접 프로그램을 작성한다',
                  '예)  성적 평균 계산 · 급여 계산 · 정렬'],
              M + 0.34, cy + 2.12, cw - 0.68, 0.9, size=11.5, sa=5, ls=1.2)
    x2 = M + cw + 0.23
    D.card(s, x2, cy, cw, ch, C['limeTin2'], C['line'])
    D.text(s, '전통적 프로그래밍으로 해결하기 어려움', x2 + 0.34, cy + 0.24, cw - 0.68, 0.4,
           size=15.5, bold=True, color=C['charcoal'], valign='m')
    D.card(s, x2 + 0.34, cy + 0.78, cw - 0.68, 0.62, C['white'], C['line'])
    D.text(s, '데이터   →   학습   →   모델   →   출력', x2 + 0.34, cy + 0.78, cw - 0.68, 0.62,
           size=12.5, bold=True, color=C['charcoal'], align='c', valign='m')
    D.card(s, x2 + 0.34, cy + 1.5, cw - 0.68, 0.5, C['lime'])
    D.text(s, '개 · 고양이 사진 수천 장으로 특징을 스스로 찾음', x2 + 0.34, cy + 1.5, cw - 0.68, 0.5,
           size=11.5, bold=True, color=C['ink'], align='c', valign='m')
    D.bullets(s, ['규칙을 명시적으로 쓰기 어려운 지능적 문제',
                  '개 · 고양이 구분 · 얼굴로 감정 파악',
                  '대출 가능 범위 판단 · 대화 응답 생성'],
              x2 + 0.34, cy + 2.12, cw - 0.68, 0.9, size=11.5, sa=5, ls=1.2)
    D.card(s, M, 5.45, CW, 1.0, C['charcoal'])
    D.text(s, '기계학습', M + 0.4, 5.6, 1.5, 0.34, size=13.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '데이터 속에 숨겨진 패턴을 찾아 새로운 데이터에 대해 예측 · 판단하는 방법.  즉, 명시적인 프로그래밍 없이 컴퓨터가 학습하는 능력을 갖추게 하는 분야.',
           M + 2.0, 5.45, 9.7, 1.0, size=12.5, color=C['white'], valign='m', ls=1.25)
    D.pnum(s, 6)

    # ── 7. 데이터로 학습하기 ───────────────────
    s = D.light(p)
    D.head(s, '1차시  ·  교과서 62쪽', '데이터로 학습하기 — 사람의 학습과 무엇이 닮았을까',
           '인간이 다양한 경험으로 개념을 학습하듯, 기계학습도 데이터를 학습하여 스스로 모델을 만들어 낸다.')
    steps = [('1', '데이터 수집', '개 · 고양이 사진을\n충분히 모은다'),
             ('2', '패턴 학습', '구분하는 특징을\n스스로 찾는다'),
             ('3', '모델 생성', '분류 모델이\n만들어진다'),
             ('4', '예측 · 판단', '새 사진을 보고\n스스로 판단한다')]
    cw, gy, ch = 2.92, 2.05, 1.6
    for i, (n, t, d) in enumerate(steps):
        x = M + i * (cw + 0.15)
        D.card(s, x, gy, cw, ch, C['paper'], C['line'])
        D.chip(s, x + 0.28, gy + 0.24, n, 0.4, 13)
        D.text(s, t, x + 0.8, gy + 0.22, cw - 1.05, 0.42, size=13.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.28, gy + 0.78, cw - 0.56, 0.65, size=11, color=C['body'], ls=1.25)
        if i < 3:
            D.text(s, '→', x + cw - 0.02, gy, 0.19, ch, size=15, bold=True, color=C['muted'],
                   font=FN, align='c', valign='m')
    D.text(s, '어떤 데이터로 어떤 모델이 만들어질까?', M, 3.95, 6, 0.34, size=13.5, bold=True,
           color=C['limeDeep'], valign='m')
    cases = [('집값 데이터', '위치 · 크기 · 주변 환경 등 속성값을 학습해\n새로운 집의 가격을 예측하는 모델'),
             ('편의점 영수증 데이터', '어떤 계절 · 요일 · 날씨에 어떤 물건이\n함께 팔리는지 규칙을 스스로 발견'),
             ('책 · 신문 · 웹 문서', '언어 이해 모델과 생성 모델 →\n지능형 검색 · 요약 · 번역 · 질의응답')]
    cw2 = 3.93
    for i, (t, d) in enumerate(cases):
        x = M + i * (cw2 + 0.17)
        D.card(s, x, 4.4, cw2, 1.5, C['limeTin2'], C['line'])
        D.text(s, t, x + 0.32, 4.6, cw2 - 0.64, 0.36, size=13, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.32, 5.02, cw2 - 0.64, 0.75, size=11, color=C['body'], ls=1.3)
    D.text(s, '[발문]  “여러분이 매일 쓰는 서비스 중에, 데이터를 학습해서 똑똑해진 것은 무엇이 있을까요?”',
           M, 6.1, CW, 0.4, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 7)

    # ── 8. 문제 유형 6가지 ─────────────────────
    s = D.light(p)
    D.head(s, '1차시  ·  교과서 64쪽', '기계학습으로 해결할 수 있는 문제 유형',
           '기계학습이 모델을 만들어 해결하는 문제는 크게 여섯 가지 유형으로 나뉜다.')
    kinds = [('분류', 'classification', '미리 정의된 여러 그룹 중 하나로 나누기', '스팸 메일 / 정상 메일'),
             ('예측', 'prediction', '미래의 값이나 알려지지 않은 값 추정하기', '주택 속성에 따른 집값'),
             ('군집', 'clustering', '비슷한 특성의 데이터를 같은 그룹으로 묶기', '성향이 비슷한 고객 묶기'),
             ('인식', 'recognition', '이미지 · 음성 · 텍스트를 인식하고 이해하기', '얼굴 표정으로 감정 파악'),
             ('자연어 처리', 'NLP', '사람의 언어를 이해하고 처리하기', '자동 번역 · 감정 추론'),
             ('생성', 'generation', '새로운 데이터나 콘텐츠를 만들어 내기', '텍스트 · 이미지 · 음성 생성')]
    cw, ch = 3.93, 1.42
    for i, (t, en, d, ex) in enumerate(kinds):
        x = M + (i % 3) * (cw + 0.17)
        y = 2.05 + (i // 3) * (ch + 0.16)
        D.card(s, x, y, cw, ch, C['limeTin2'] if i % 3 == 1 else C['paper'], C['line'])
        D.text(s, t, x + 0.3, y + 0.16, 2.2, 0.36, size=15, bold=True, color=C['charcoal'], valign='m')
        D.text(s, en, x + cw - 1.85, y + 0.18, 1.55, 0.32, size=9.5, color=C['muted'],
               font=FN, align='r', valign='m')
        D.text(s, d, x + 0.3, y + 0.56, cw - 0.6, 0.4, size=11, color=C['body'], ls=1.2)
        D.text(s, '예)  ' + ex, x + 0.3, y + ch - 0.44, cw - 0.6, 0.32, size=10.5,
               bold=True, color=C['limeDeep'], valign='m')
    D.card(s, M, 5.35, 8.1, 0.95, C['charcoal'])
    D.text(s, '기계학습은 사람이 규칙을 찾기 힘든 경우에, 인간의 경험이 반영된 데이터로 최적화된 모델을 만들어 문제를 해결한다.',
           M + 0.4, 5.35, 7.3, 0.95, size=12, color=C['white'], valign='m', ls=1.25)
    D.link_btn(s, 8.95, 5.42, 3.78, '문제 유형 비교 실습', ML01)
    D.pnum(s, 8)

    # ── 9. 활동 ① 손 글씨 인식 ─────────────────
    s = D.actbg(p)
    D.head(s, 'ACTIVITY 01  ·  교과서 63쪽', '활동 ① 인공지능의 손 글씨 인식 체험하기',
           'Tensorspace.js 사이트에서 인공지능이 손 글씨 숫자를 어떻게 인식하는지 직접 체험해 보자.')
    D.card(s, M, 2.15, 7.1, 3.2, C['white'], C['line'])
    D.text(s, '활동 안내', M + 0.34, 2.38, 3, 0.34, size=14, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['Tensorspace.js 사이트에 접속해  [PlayGround] – [LeNet]  모델을 선택한다.',
                  '손 글씨 숫자를 직접 입력하고 인식 결과를 확인한다.',
                  '숫자의 크기 · 기울기 · 두께를 바꿔 가며 여러 번 실험한다.',
                  '층을 하나씩 눌러 이미지가 어떤 특징으로 바뀌어 가는지 살펴본다.'],
              M + 0.34, 2.82, 6.45, 1.5, size=11.5, sa=8, ls=1.25)
    D.card(s, M + 0.34, 4.38, 6.45, 0.78, C['limeTin2'])
    D.text(s, 'LeNet', M + 0.6, 4.5, 1.2, 0.3, size=11.5, bold=True, color=C['limeDeep'],
           font=FN, valign='m')
    D.text(s, '1998년 얀 르쿤 연구 팀이 CNN을 적용해 개발한 손 글씨 숫자 인식 모델',
           M + 1.75, 4.38, 4.9, 0.78, size=11, color=C['body'], valign='m')
    x2 = M + 7.3
    D.card(s, x2, 2.15, 4.83, 3.2, C['charcoal'])
    D.text(s, '기계학습으로 손 글씨를 인식하는 과정', x2 + 0.32, 2.38, 4.2, 0.34, size=13,
           bold=True, color=C['lime'], valign='m')
    fl = [('손 글씨 숫자 데이터셋', '① 학습'), ('분류 모델', '② 예측'), ('새로운 손 글씨 → 숫자', None)]
    for i, (t, tag) in enumerate(fl):
        y = 2.8 + i * 0.72
        D.card(s, x2 + 0.32, y, 4.19, 0.5, C['slate'], C['lineD'])
        D.text(s, t, x2 + 0.32, y, 4.19, 0.5, size=11.5, bold=True, color=C['white'],
               align='c', valign='m')
        if tag:
            D.text(s, '↓   ' + tag, x2 + 0.32, y + 0.5, 4.19, 0.24, size=9.5, bold=True,
                   color=C['lime'], align='c', valign='m')
    D.text(s, '숫자의 방향 · 크기 · 두께가 달라져도\n특징을 찾아내면 해결할 수 있는 문제다.',
           x2 + 0.32, 4.85, 4.19, 0.45, size=9.5, color=C['dim'], align='c', valign='m', ls=1.25)
    D.card(s, M, 5.55, 7.1, 0.85, C['white'], C['line'])
    D.text(s, '정리할 것', M + 0.34, 5.55, 1.3, 0.85, size=11.5, bold=True,
           color=C['limeDeep'], valign='m')
    D.text(s, '① 어떤 경우에 인식이 잘되고, 잘되지 않았는가?    ② 인식하지 못한 이유는 무엇일까?',
           M + 1.6, 5.55, 5.35, 0.85, size=11, color=C['body'], valign='m', ls=1.25)
    D.link_btn(s, x2, 5.55, 4.83, 'tensorspace.org 접속', 'https://tensorspace.org/')
    D.pnum(s, 9)

    # ── 10. 생활 속 적용 사례 ──────────────────
    s = D.light(p)
    D.head(s, '1차시  ·  교과서 65쪽', '생활 속 기계학습 적용 사례',
           '다양한 분야의 문제에 기계학습이 어떻게 적용되었는지, 어떤 유형인지 함께 짚어 보자.')
    cases = [('1', '추천 시스템', '과거에 본 영화 · 클릭한 광고를 학습해 좋아할 만한 콘텐츠를 추천', '분류 · 예측'),
             ('2', '이미지 인식', '수많은 이미지를 학습해 사물 · 얼굴 · 장면을 인식하고 분류', '인식'),
             ('3', '기계 번역', '두 언어 간 번역된 대량 텍스트를 학습해 새로운 문장을 번역', '자연어 처리'),
             ('4', '의료 진단', 'MRI · X-ray 영상을 학습해 질병의 특성을 자동으로 탐지', '분류 · 인식'),
             ('5', '금융 · 주식 예측', '과거 금융 데이터로 신용 점수와 주가 변동을 예측', '예측'),
             ('6', '농업 · 기후 대응', '드론 · 위성 이미지로 병충해와 물 부족을 조기에 탐지', '예측 · 인식')]
    cw, ch = 3.93, 1.42
    for i, (n, t, d, kind) in enumerate(cases):
        x = M + (i % 3) * (cw + 0.17)
        y = 2.05 + (i // 3) * (ch + 0.16)
        D.card(s, x, y, cw, ch, C['paper'], C['line'])
        D.chip(s, x + 0.28, y + 0.2, n, 0.36, 11.5)
        D.text(s, t, x + 0.75, y + 0.17, cw - 1.05, 0.42, size=14, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.28, y + 0.64, cw - 0.56, 0.45, size=11, color=C['body'], ls=1.25)
        D.text(s, kind, x + 0.28, y + ch - 0.42, cw - 0.56, 0.3, size=10, bold=True,
               color=C['limeDeep'], valign='m')
    D.card(s, M, 5.35, CW, 0.95, C['limeTin2'], C['line'])
    D.text(s, 'SDG 연계', M + 0.4, 5.35, 1.4, 0.95, size=11.5, bold=True, color=C['limeDeep'], valign='m')
    D.text(s, '농업 · 기후 대응 사례는 SDG 2(기아 종식), SDG 13(기후 변화 대응)과 연결된다.  기계학습은 산업뿐 아니라 지구적 과제를 푸는 데도 쓰인다.',
           M + 1.85, 5.35, 9.85, 0.95, size=12, color=C['body'], valign='m', ls=1.25)
    D.pnum(s, 10)

    # ── 11. 활동 ② 문제 정의하기 ───────────────
    s = D.actbg(p)
    D.head(s, 'ACTIVITY 02  ·  교과서 66쪽', '활동 ② 기계학습으로 해결 가능한 문제 정의하기',
           '기계학습으로 해결할 수 있는 문제를 찾아, 인공지능 시스템이 그 문제를 어떻게 푸는지 설계해 보자.')
    steps = [('①', '문제 정하기', '기계학습으로 해결 가능한 문제에\n제목을 붙이고 간단한 그림을 그린다.'),
             ('②', '데이터 정하기', '문제를 해결하려면 어떤 데이터를\n수집해야 하는지 적어 본다.'),
             ('③', '동작 방식 쓰기', '인공지능 시스템이 그 데이터로\n어떻게 문제를 푸는지 구체적으로 적는다.')]
    cw, gy, ch = 3.93, 2.15, 1.9
    for i, (n, t, d) in enumerate(steps):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, C['white'], C['line'])
        D.text(s, n, x + 0.3, gy + 0.22, 0.5, 0.4, size=17, bold=True, color=C['limeMid'],
               font=FN, valign='m')
        D.text(s, t, x + 0.85, gy + 0.22, cw - 1.15, 0.4, size=14, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.3, gy + 0.78, cw - 0.6, 0.85, size=11.5, color=C['body'], ls=1.3)
    D.card(s, M, 4.3, CW, 1.55, C['white'], C['line'])
    D.text(s, '아이디어 예시', M + 0.34, 4.5, 2.5, 0.34, size=13, bold=True,
           color=C['limeDeep'], valign='m')
    ex = [('급식 잔반 줄이기', '메뉴별 잔반량 · 날씨 · 요일 데이터', '다음 주 잔반량을 예측해 배식량 조절'),
          ('교실 분실물 찾기', '분실물 사진 데이터', '사진을 찍으면 종류를 자동 분류해 게시'),
          ('학습 도우미', '문제 풀이 기록 · 오답 데이터', '취약 단원을 군집해 맞춤 문제 추천')]
    ew = 3.83
    for i, (t, d, how) in enumerate(ex):
        x = M + 0.34 + i * (ew + 0.16)
        D.card(s, x, 4.92, ew, 0.8, C['limeTin2'])
        D.text(s, t, x + 0.22, 4.98, ew - 0.44, 0.28, size=11.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, '데이터 — ' + d, x + 0.22, 5.26, ew - 0.44, 0.22, size=9, color=C['body'], valign='m')
        D.text(s, '해결 — ' + how, x + 0.22, 5.48, ew - 0.44, 0.22, size=9, color=C['body'], valign='m')
    D.text(s, '진행 방법 —  학생 개인별로 작성한 뒤 모둠에서 함께 토론하고, 모둠별 대표 아이디어를 발표한다.',
           M, 6.1, CW, 0.4, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 11)
