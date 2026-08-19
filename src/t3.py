# -*- coding: utf-8 -*-
"""Ⅱ단원 슬라이드 20~29 : 02 기계학습 알고리즘(전반)"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 20. 섹션 02 ────────────────────────────
    s = D.dark(p)
    D.text(s, '02', M, 1.75, 3, 1.6, size=96, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, '기계학습 알고리즘', M, 3.35, 8, 0.85, size=38, bold=True, color=C['white'], valign='m')
    D.text(s, '교과서 88~125쪽  ·  4~7차시', M, 4.25, 6, 0.35, size=12, color=C['dim'], valign='m')
    D.bullets(s, ['기계학습의 세 가지 유형 — 지도 · 비지도 · 강화 학습',
                  '모델 구현 4단계와 데이터 분할 · 교차 검증',
                  '회귀 — 선형 회귀 · 오차 함수 · 결정계수 R²',
                  '분류와 군집 — 결정트리 · 로지스틱 회귀 · kNN · k-평균'],
              7.3, 2.4, 5.4, 2.6, size=13, color=C['mutedD'], bullet='▪', sa=12, ls=1.2, valign='m')
    D.text(s, '학습 목표  ·  문제 해결에 적합한 기계학습의 유형과 알고리즘을 선정하고, 훈련 데이터로 학습을 진행한 뒤 테스트 데이터로 성능을 평가할 수 있다.',
           M, 5.45, CW, 0.5, size=11.5, color=C['lime'], valign='m')
    D.pnum(s, 20, True)

    # ── 21. 기계학습의 세 가지 유형 ────────────
    s = D.light(p)
    D.head(s, '4차시  ·  02 기계학습 알고리즘  ·  교과서 89~91쪽', '기계학습의 세 가지 유형',
           '무엇을 가지고 학습하는가 — 정답이 있는가, 없는가, 아니면 보상으로 배우는가.')
    types = [('지도학습', 'supervised', '정답(레이블)이 있는 데이터',
              ['데이터와 정답을 함께 학습한다', '데이터와 레이블의 관계를 이해한다', '분류 · 회귀 문제에 사용'],
              '선형 회귀 · 로지스틱 회귀 · 결정트리 · kNN'),
             ('비지도학습', 'unsupervised', '정답이 없는 데이터',
              ['데이터 속 패턴 · 구조를 스스로 발견', '비슷한 것끼리 묶거나 특징을 추출', '군집 · 연관 규칙 문제에 사용'],
              'k-평균 군집화 · DBSCAN'),
             ('강화 학습', 'reinforcement', '보상을 통한 시행착오',
              ['에이전트가 환경과 상호 작용한다', '보상을 최대화하는 행동을 학습', '게임 · 로봇 제어 · 금융 전략'],
              '알파고 · 벽돌깨기 게임')]
    cw, gy, ch = 3.93, 2.15, 3.55
    for i, (t, en, sub, its, algo) in enumerate(types):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i == 1 else C['paper'], C['line'])
        D.text(s, t, x + 0.3, gy + 0.22, cw - 0.6, 0.42, size=17, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, en, x + 0.3, gy + 0.66, cw - 0.6, 0.28, size=9.5, color=C['muted'],
               font=FN, valign='m')
        D.card(s, x + 0.3, gy + 1.02, cw - 0.6, 0.46, C['white'], C['line'])
        D.text(s, sub, x + 0.3, gy + 1.02, cw - 0.6, 0.46, size=11, bold=True,
               color=C['limeDeep'], align='c', valign='m')
        D.bullets(s, its, x + 0.3, gy + 1.62, cw - 0.6, 1.2, size=11, sa=6, ls=1.2)
        D.card(s, x + 0.3, gy + ch - 0.78, cw - 0.6, 0.6, C['charcoal'])
        D.text(s, algo, x + 0.45, gy + ch - 0.78, cw - 0.9, 0.6, size=9.5, color=C['lime'],
               valign='m', ls=1.2)
    D.text(s, '[발문]  “스팸 메일을 걸러 내는 AI는 셋 중 어느 유형일까요? 왜 그렇게 생각했나요?”',
           M, 6.0, CW, 0.4, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 21)

    # ── 22. 지도학습 — 분류와 회귀 ─────────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 89~90쪽', '지도학습 — 분류와 회귀',
           '정답이 있는 데이터로 배운다. 정답이 “어느 범주인가”면 분류, “얼마인가”면 회귀다.')
    cw, cy, ch = 5.95, 2.1, 3.1
    boxes = [('분류', 'classification', '정답이 어느 범주(클래스)에 속하는지 알아낼 때',
              ['꽃 품종 분류 · 스팸 메일 판별', '식용 버섯과 독버섯 구분', '펭귄 종 분류 — 아델리 / 턱끈 / 젠투'],
              '출력  →  정해진 클래스 중 하나', C['paper']),
             ('회귀', 'regression', '연속적인 수치를 예측할 때',
              ['강수량 · 온도에 따른 배춧값 예측', '광고 투자에 따른 판매량 예측', '연도에 따른 해수면 높이 예측'],
              '출력  →  연속적인 숫자값', C['limeTin2'])]
    for i, (t, en, sub, its, out, fill) in enumerate(boxes):
        x = M + i * (cw + 0.23)
        D.card(s, x, cy, cw, ch, fill, C['line'])
        D.text(s, t, x + 0.34, cy + 0.24, 2.5, 0.44, size=19, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, en, x + cw - 3.0, cy + 0.28, 2.65, 0.34, size=10.5, color=C['muted'],
               font=FN, align='r', valign='m')
        D.card(s, x + 0.34, cy + 0.8, cw - 0.68, 0.5, C['white'], C['line'])
        D.text(s, sub, x + 0.34, cy + 0.8, cw - 0.68, 0.5, size=11.5, bold=True,
               color=C['limeDeep'], align='c', valign='m')
        D.bullets(s, its, x + 0.34, cy + 1.48, cw - 0.68, 1.05, size=11.5, sa=7, ls=1.2)
        D.card(s, x + 0.34, cy + ch - 0.68, cw - 0.68, 0.52, C['charcoal'])
        D.text(s, out, x + 0.34, cy + ch - 0.68, cw - 0.68, 0.52, size=11, bold=True,
               color=C['lime'], align='c', valign='m')
    D.card(s, M, 5.45, CW, 1.0, C['paper'], C['line'])
    D.text(s, '헷갈릴 때 구분하는 법', M + 0.4, 5.62, 3.5, 0.34, size=12.5, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '예측 결과를 말로 쓸 수 있으면 분류(“아델리 펭귄이다”),  숫자로 쓸 수 있으면 회귀(“체질량 4,200g이다”).',
           M + 0.4, 5.96, 11.3, 0.34, size=12, color=C['body'], valign='m')
    D.pnum(s, 22)

    # ── 23. 비지도학습 — 군집과 연관 규칙 ──────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 90쪽', '비지도학습 — 군집과 연관 규칙',
           '정답이 없다. 데이터 속에 숨어 있는 구조를 스스로 찾아내는 것이 비지도학습이다.')
    cw, cy, ch = 5.95, 2.1, 3.15
    # 군집
    D.card(s, M, cy, cw, ch, C['paper'], C['line'])
    D.card(s, M + 0.32, cy + 0.24, 0.5, 0.5, C['charcoal'], None, 0.12)
    D.text(s, 'C', M + 0.32, cy + 0.24, 0.5, 0.5, size=15, bold=True, color=C['lime'],
           font=FN, align='c', valign='m')
    D.text(s, '군집', M + 1.0, cy + 0.24, 1.6, 0.5, size=17, bold=True, color=C['charcoal'], valign='m')
    D.text(s, 'clustering', M + cw - 2.5, cy + 0.3, 2.15, 0.38, size=10.5, color=C['muted'],
           font=FN, align='r', valign='m')
    D.text(s, '특징이 유사한 데이터끼리 같은 군집으로 묶는 방법',
           M + 0.32, cy + 0.86, cw - 0.64, 0.32, size=11.5, color=C['body'], valign='m')
    groups = ['쇼핑을 즐기는 고객', '외식이 잦은 고객', '교통비가 많은 고객', '여행을 자주 가는 고객']
    gw = (cw - 0.64 - 0.18) / 2
    for i, g in enumerate(groups):
        x = M + 0.32 + (i % 2) * (gw + 0.18)
        y = cy + 1.28 + (i // 2) * 0.55
        D.card(s, x, y, gw, 0.45, C['limeTin2'])
        D.text(s, g, x, y, gw, 0.45, size=11, bold=True, color=C['limeDeep'],
               align='c', valign='m')
    D.text(s, '활용  ·  고객 맞춤형 상품 제공 · 마케팅 전략 · 고객 세분화 · 이상치 탐지',
           M + 0.32, cy + 2.48, cw - 0.64, 0.3, size=10.5, color=C['body'], valign='m')
    D.text(s, '대표 알고리즘  ·  k-평균 군집화 · 밀도 기반 군집화(DBSCAN)',
           M + 0.32, cy + 2.78, cw - 0.64, 0.3, size=10.5, bold=True, color=C['limeDeep'], valign='m')
    # 연관 규칙
    x2 = M + cw + 0.23
    D.card(s, x2, cy, cw, ch, C['limeTin2'], C['line'])
    D.card(s, x2 + 0.32, cy + 0.24, 0.5, 0.5, C['charcoal'], None, 0.12)
    D.text(s, 'A', x2 + 0.32, cy + 0.24, 0.5, 0.5, size=15, bold=True, color=C['lime'],
           font=FN, align='c', valign='m')
    D.text(s, '연관 규칙', x2 + 1.0, cy + 0.24, 2.2, 0.5, size=17, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, 'association', x2 + cw - 2.5, cy + 0.3, 2.15, 0.38, size=10.5, color=C['muted'],
           font=FN, align='r', valign='m')
    D.text(s, '속성들의 상호 관련성을 분석해 함께 등장하는 규칙을 발견',
           x2 + 0.32, cy + 0.86, cw - 0.64, 0.32, size=11.5, color=C['body'], valign='m')
    bars = [('우유 + 빵', 70), ('우유 + 달걀', 40), ('우유 + 휴지', 20)]
    for i, (t, pct) in enumerate(bars):
        y = cy + 1.28 + i * 0.42
        D.text(s, t, x2 + 0.32, y, 1.7, 0.34, size=11, bold=True, color=C['charcoal'], valign='m')
        D.rect(s, x2 + 2.1, y + 0.06, 2.8, 0.22, C['white'], C['line'])
        D.rect(s, x2 + 2.1, y + 0.06, 2.8 * pct / 100.0, 0.22, C['lime'])
        D.text(s, str(pct) + '%', x2 + 5.0, y, 0.6, 0.34, size=11, bold=True,
               color=C['limeDeep'], font=FN, valign='m')
    D.card(s, x2 + 0.32, cy + 2.42, cw - 0.64, 0.42, C['charcoal'])
    D.text(s, '우유를 산 영수증의 70%에 빵이 있다 → 우유 옆에 빵을 배치',
           x2 + 0.32, cy + 2.42, cw - 0.64, 0.42, size=10.5, bold=True, color=C['lime'],
           align='c', valign='m')
    D.text(s, '활용  ·  1+1 마케팅 · 상품 추천 · 재고 관리 · 신상품 개발',
           x2 + 0.32, cy + 2.86, cw - 0.64, 0.28, size=10.5, color=C['body'], valign='m')
    D.card(s, M, 5.5, CW, 0.95, C['charcoal'])
    D.text(s, '지도학습과 무엇이 다를까?', M + 0.4, 5.5, 4.0, 0.95, size=12.5, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '지도학습은 “이건 아델리 펭귄이야”라고 정답을 알려 주고 배우게 한다.  비지도학습은 정답 없이 “비슷한 것끼리 묶어 봐”라고만 시킨다.',
           M + 4.3, 5.5, 7.4, 0.95, size=12, color=C['white'], valign='m')
    D.text(s, '[발문]  “편의점 사장님이라면 이 규칙으로 무엇을 바꾸시겠어요?”',
           M, 6.6, CW, 0.34, size=11.5, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 23)

    # ── 24. 강화 학습 ──────────────────────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 91쪽', '강화 학습 — 시행착오와 보상으로 배우기',
           '에이전트는 환경과 상호 작용하며, 보상을 최대화하는 행동을 스스로 배운다.')
    # 순환 다이어그램
    D.card(s, M, 2.1, 6.55, 2.35, C['paper'], C['line'])
    D.card(s, M + 0.5, 2.75, 2.1, 0.85, C['charcoal'])
    D.text(s, '에이전트', M + 0.5, 2.75, 2.1, 0.85, size=14, bold=True, color=C['lime'],
           align='c', valign='m')
    D.card(s, M + 3.95, 2.75, 2.1, 0.85, C['lime'])
    D.text(s, '환경', M + 3.95, 2.75, 2.1, 0.85, size=14, bold=True, color=C['ink'],
           align='c', valign='m')
    D.conn(s, M + 2.6, 2.98, M + 3.95, 2.98, C['limeMid'], 1.6)
    D.text(s, '행동', M + 2.6, 2.68, 1.35, 0.3, size=11, bold=True, color=C['limeDeep'],
           align='c', valign='m')
    D.conn(s, M + 3.95, 3.38, M + 2.6, 3.38, C['muted'], 1.6)
    D.text(s, '보상', M + 2.6, 3.4, 1.35, 0.3, size=11, bold=True, color=C['body'],
           align='c', valign='m')
    D.text(s, '보상을 반영해 다음 행동 전략을 수정한다  (반복 학습)', M + 0.5, 3.75, 5.55, 0.32,
           size=11, color=C['body'], align='c', valign='m')
    D.text(s, '에이전트  ·  환경과 상호 작용하여 목표를 달성하기 위해 행동하는 소프트웨어나 하드웨어',
           M, 4.55, 6.55, 0.3, size=10, color=C['muted'], valign='m')
    x2 = M + 6.78
    cases = [('알파고', '수백만 번의 연습 대국을 스스로 진행하며 승리(보상)를 최대화하는 수를 학습해 인간 챔피언에게 4:1로 승리했다.'),
             ('벽돌깨기 게임', '제자리 · 왼쪽 · 오른쪽 세 가지 행동만으로 점수를 높이는 전략을 스스로 발견한다.')]
    for i, (t, d) in enumerate(cases):
        y = 2.1 + i * 1.22
        D.card(s, x2, y, 5.35, 1.1, C['limeTin2'], C['line'])
        D.text(s, t, x2 + 0.3, y + 0.14, 4.75, 0.32, size=13, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x2 + 0.3, y + 0.48, 4.75, 0.55, size=10.5, color=C['body'], ls=1.25)
    D.card(s, M, 5.0, CW, 1.35, C['charcoal'])
    D.text(s, '일상 비유 — 자전거 타기', M + 0.4, 5.2, 4, 0.34, size=13, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '넘어지고(부정적 보상) 앞으로 나아가며(긍정적 보상) 시행착오를 거듭할수록 점점 잘 타게 된다.\n강화 학습은 사전 지식 없이 스스로 학습하므로 로봇 자율 제어 · 게임 · 금융 거래 전략에 활용된다.',
           M + 0.4, 5.55, 11.3, 0.7, size=12, color=C['white'], ls=1.35)
    D.pnum(s, 24)

    # ── 25. 모델 구현 4단계 ────────────────────
    s = D.light(p)
    D.head(s, '5차시  ·  교과서 92쪽', '기계학습 모델 구현 과정 4단계',
           '이 네 단계가 앞으로의 모든 실습과 수행평가의 뼈대가 된다.')
    steps = [('단계 1', '문제 정의하기',
              ['기계학습으로 해결 가능한가?', '지도학습인가 비지도학습인가?', '목표를 명확히 설정한다']),
             ('단계 2', '데이터 수집 · 전처리',
              ['데이터 수집 — 양과 품질 확인', '탐색적 데이터 분석(EDA)', '전처리 후 핵심 속성 추출']),
             ('단계 3', '모델 생성하기',
              ['기계학습 유형과 알고리즘 선정', '결정트리 · 로지스틱 회귀 · k-평균 등', '훈련 데이터로 모델을 학습시킨다']),
             ('단계 4', '모델 평가하기',
              ['테스트 데이터로 성능을 평가', '필요하면 단계 3으로 돌아가 수정', '최종 모델 완성'])]
    cw, gy, ch = 2.92, 2.2, 2.85
    for i, (n, t, its) in enumerate(steps):
        x = M + i * (cw + 0.15)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i in (0, 3) else C['paper'], C['line'])
        D.pill(s, x + 0.28, gy + 0.24, 1.2, 0.34, n, 10, C['lime'], C['ink'])
        D.text(s, t, x + 0.28, gy + 0.72, cw - 0.56, 0.42, size=14.5, bold=True,
               color=C['charcoal'], valign='m')
        D.bullets(s, its, x + 0.28, gy + 1.24, cw - 0.56, 1.4, size=10.5, sa=6, ls=1.2)
        if i < 3:
            D.text(s, '→', x + cw - 0.02, gy, 0.19, ch, size=15, bold=True, color=C['muted'],
                   font=FN, align='c', valign='m')
    # 되돌아가는 화살표
    D.conn(s, M + cw * 3 + 0.45 * 3, gy + ch + 0.18, M + cw * 1.5, gy + ch + 0.18,
           C['amber'], 1.4, dash=True)
    D.text(s, '성능이 부족하면 모델을 수정해 다시 학습한다', M, gy + ch + 0.26, CW, 0.32,
           size=11.5, bold=True, color=C['amber'], align='c', valign='m')
    D.card(s, M, 5.85, CW, 0.72, C['charcoal'])
    D.text(s, '수행평가도 똑같다  —  문제 정의 → 데이터 수집 · 학습 → 테스트 → 오류 분석 및 개선.  보고서의 네 문항이 곧 이 네 단계다.',
           M + 0.4, 5.85, 11.3, 0.72, size=12, bold=True, color=C['white'], valign='m')
    D.pnum(s, 25)

    # ── 26. 활동 ④ 생수병 분류 모델 ────────────
    s = D.actbg(p)
    D.head(s, 'ACTIVITY 04  ·  교과서 93쪽', '활동 ④ 티처블 머신으로 분류 모델 만들기',
           '재활용 자판기가 페트병을 라벨 있는 것과 없는 것으로 구분하지 못한다. 분류 모델을 만들어 보자.')
    steps = [('단계 1', '문제 정의', '생수병의 라벨(label) / 무라벨(labeless)을\n분류하는 모델 만들기  —  지도학습(분류) 문제'),
             ('단계 2', '데이터 수집 · 전처리', '라벨 · 무라벨 생수병 이미지를 모으고\n훈련 데이터와 테스트 데이터로 분할한다'),
             ('단계 3', '모델 생성', '티처블 머신 → [이미지 프로젝트] → 클래스명 입력\n→ 이미지 업로드 → [모델 학습시키기]'),
             ('단계 4', '모델 평가', '웹캠이나 테스트 이미지로 예측을 수행하고 정확도 확인\n— 틀리면 데이터를 보완해 다시 학습한다')]
    cw, gy, ch = 12.133, 0.82, 0.82
    for i, (n, t, d) in enumerate(steps):
        y = 2.15 + i * (ch + 0.14)
        D.card(s, M, y, CW, ch, C['white'], C['line'])
        D.pill(s, M + 0.28, y + 0.24, 1.15, 0.34, n, 10, C['lime'], C['ink'])
        D.text(s, t, M + 1.65, y, 2.6, ch, size=14, bold=True, color=C['charcoal'], valign='m')
        D.text(s, d, M + 4.4, y, 7.4, ch, size=11, color=C['body'], valign='m', ls=1.3)
    D.card(s, M, 6.0, 8.1, 0.72, C['charcoal'])
    D.text(s, '클래스(class)', M + 0.36, 6.0, 1.9, 0.72, size=11.5, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '지도학습에서 예측하려는 값의 범주.  여기서는 label과 labeless 두 개다.',
           M + 2.35, 6.0, 5.6, 0.72, size=11, color=C['white'], valign='m')
    D.link_btn(s, 8.95, 6.03, 3.78, '티처블 머신 열기',
               'https://teachablemachine.withgoogle.com/')
    D.pnum(s, 26)

    # ── 27. 모델의 학습과 데이터 분할 ──────────
    s = D.light(p)
    D.head(s, '5차시  ·  교과서 94쪽', '모델의 학습 — 데이터를 어떻게 나눌까',
           '학습이란 선정된 모델을 데이터에 최적화시키는 과정, 즉 매개 변수(계수) 값을 조정하는 과정이다.')
    cw, cy, ch = 5.95, 2.1, 2.6
    # 2분할
    D.card(s, M, cy, cw, ch, C['paper'], C['line'])
    D.text(s, '① 훈련 · 테스트 2분할', M + 0.34, cy + 0.24, 4, 0.4, size=15, bold=True,
           color=C['charcoal'], valign='m')
    D.pill(s, M + cw - 2.7, cy + 0.26, 2.35, 0.34, '데이터가 적을 때', 9.5, C['white'], C['body'])
    bx, by, bh = M + 0.34, cy + 0.82, 0.6
    D.rect(s, bx, by, (cw - 0.68) * 0.7, bh, C['lime'])
    D.text(s, '훈련(train) 데이터  70%', bx, by, (cw - 0.68) * 0.7, bh, size=11, bold=True,
           color=C['ink'], align='c', valign='m')
    D.rect(s, bx + (cw - 0.68) * 0.7, by, (cw - 0.68) * 0.3, bh, C['slate'])
    D.text(s, '테스트  30%', bx + (cw - 0.68) * 0.7, by, (cw - 0.68) * 0.3, bh, size=10,
           bold=True, color=C['white'], align='c', valign='m')
    D.text(s, '모델 학습', bx, by + bh + 0.06, (cw - 0.68) * 0.7, 0.28, size=10,
           color=C['muted'], align='c', valign='m')
    D.text(s, '모델 평가', bx + (cw - 0.68) * 0.7, by + bh + 0.06, (cw - 0.68) * 0.3, 0.28,
           size=10, color=C['muted'], align='c', valign='m')
    D.text(s, '학습에 쓴 데이터로 평가하면 성능이 부풀려지므로,\n테스트 데이터는 반드시 따로 남겨 둔다.',
           M + 0.34, cy + 1.82, cw - 0.68, 0.6, size=11, color=C['body'], ls=1.3)
    # 3분할
    x2 = M + cw + 0.23
    D.card(s, x2, cy, cw, ch, C['limeTin2'], C['line'])
    D.text(s, '② 훈련 · 검증 · 테스트 3분할', x2 + 0.34, cy + 0.24, 4.3, 0.4, size=15,
           bold=True, color=C['charcoal'], valign='m')
    D.pill(s, x2 + cw - 2.4, cy + 0.26, 2.05, 0.34, '권장', 9.5, C['lime'], C['ink'])
    bx2 = x2 + 0.34
    for frac, off, t, fill, tc in [(0.6, 0.0, '훈련  60%', C['lime'], C['ink']),
                                   (0.2, 0.6, '검증  20%', C['limeMid'], C['white']),
                                   (0.2, 0.8, '테스트  20%', C['slate'], C['white'])]:
        D.rect(s, bx2 + (cw - 0.68) * off, by, (cw - 0.68) * frac, bh, fill)
        D.text(s, t, bx2 + (cw - 0.68) * off, by, (cw - 0.68) * frac, bh, size=10, bold=True,
               color=tc, align='c', valign='m')
    D.text(s, '검증(validation) 데이터  ·  모델을 만드는 과정에서 성능을 점검하는 데이터.\n최종 성능은 반드시 테스트 데이터로 평가한다.',
           x2 + 0.34, cy + 1.82, cw - 0.68, 0.6, size=11, color=C['body'], ls=1.3)
    D.card(s, M, 5.0, CW, 0.75, C['charcoal'])
    D.text(s, '데이터가 매우 작을 때는 교차 검증의 성능 추정치를 평갓값으로 사용하기도 한다.',
           M + 0.4, 5.0, 11.3, 0.75, size=12, bold=True, color=C['white'], valign='m')
    D.text(s, '[비유]  훈련 데이터 = 공부할 때 푼 기출문제 · 검증 데이터 = 모의고사 · 테스트 데이터 = 실전 수능.',
           M, 5.95, CW, 0.4, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 27)

    # ── 28. 과소적합 · 최적화 · 과적합 ──────────
    s = D.light(p)
    D.head(s, '5차시  ·  교과서 94~95쪽', '과소적합 · 최적화 · 과적합',
           '훈련 데이터와 테스트 데이터에서의 정확도를 함께 보면 모델의 상태를 알 수 있다.')
    states = [('과소적합', 'underfitting', '모델이 너무 단순하거나 학습이 부족해 훈련 데이터의 패턴조차 학습하지 못한 상태',
               55, 50, ['훈련 · 테스트 정확도가 모두 낮음', '학습 횟수(에포크)가 부족한 경우', '속성이 적거나 모델이 단순한 경우'], C['paper']),
              ('최적화', 'optimization', '모델이 데이터를 가장 잘 이해하고 예측할 수 있도록 오류를 최소화한 상태',
               92, 90, ['훈련 · 테스트 정확도가 모두 높음', '우리가 목표로 하는 상태', '새로운 데이터에도 잘 작동함'], C['limeTin2']),
              ('과적합', 'overfitting', '훈련 데이터에서만 좋은 성능을 보이고 그 밖의 데이터에서는 성능이 낮아지는 상태',
               99, 62, ['훈련은 높고 테스트는 낮음', '예시 데이터를 단순 암기해 버린 경우', '해결 — 데이터 다양화 · 교차 검증'], C['paper'])]
    cw, gy, ch = 3.93, 2.1, 3.55
    for i, (t, en, d, tr, te, its, fill) in enumerate(states):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, fill, C['line'])
        D.text(s, t, x + 0.3, gy + 0.2, 2.2, 0.4, size=17, bold=True, color=C['charcoal'], valign='m')
        D.text(s, en, x + cw - 2.0, gy + 0.24, 1.7, 0.32, size=9.5, color=C['muted'],
               font=FN, align='r', valign='m')
        D.text(s, d, x + 0.3, gy + 0.66, cw - 0.6, 0.7, size=10.5, color=C['body'], ls=1.25)
        for j, (lbl, v) in enumerate([('훈련 데이터', tr), ('테스트 데이터', te)]):
            y = gy + 1.42 + j * 0.5
            D.text(s, lbl, x + 0.3, y, 1.5, 0.34, size=10, color=C['muted'], valign='m')
            D.rect(s, x + 1.75, y + 0.08, 1.4, 0.18, C['white'], C['line'])
            D.rect(s, x + 1.75, y + 0.08, 1.4 * v / 100.0, 0.18,
                   C['lime'] if v >= 85 else (C['amber'] if v >= 62 else C['muted']))
            D.text(s, str(v) + '%', x + 3.25, y, 0.5, 0.34, size=11, bold=True,
                   color=C['charcoal'], font=FN, valign='m')
        D.bullets(s, its, x + 0.3, gy + 2.5, cw - 0.6, 0.95, size=10, sa=5, ls=1.2)
    D.card(s, M, 5.85, CW, 0.72, C['charcoal'])
    D.text(s, '비유', M + 0.4, 5.85, 0.7, 0.72, size=11.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '문제집의 답만 통째로 외운 학생(과적합) / 아직 공부를 시작하지 않은 학생(과소적합) / 원리를 이해한 학생(최적화)',
           M + 1.25, 5.85, 10.4, 0.72, size=12, color=C['white'], valign='m')
    D.text(s, '* 정확도 수치는 이해를 돕기 위한 예시입니다.', M, 6.62, 6, 0.26, size=9,
           color=C['muted'], valign='m')
    D.pnum(s, 28)

    # ── 29. 교차 검증 ──────────────────────────
    s = D.light(p)
    D.head(s, '5차시  ·  교과서 95쪽', '교차 검증 — 과적합을 피하는 대표적인 방법',
           '훈련 데이터를 여러 개로 나누어, 그중 하나는 검증 데이터로, 나머지는 훈련 데이터로 쓰기를 반복한다.')
    D.card(s, M, 2.1, 7.35, 3.15, C['paper'], C['line'])
    D.text(s, 'k-폴드 교차 검증  (k = 5 예시)', M + 0.34, 2.3, 4.5, 0.36, size=14, bold=True,
           color=C['charcoal'], valign='m')
    fx, fy, fw, fh = M + 1.35, 2.78, 1.13, 0.36
    for r in range(5):
        y = fy + r * 0.44
        D.text(s, '회차 ' + str(r + 1), M + 0.34, y, 0.95, fh, size=10.5, color=C['body'],
               valign='m')
        for c in range(5):
            val = (c == r)
            D.rect(s, fx + c * (fw + 0.05), y, fw, fh, C['lime'] if val else C['white'],
                   C['line'])
            D.text(s, '검증' if val else '훈련', fx + c * (fw + 0.05), y, fw, fh, size=9,
                   bold=val, color=C['ink'] if val else C['muted'], align='c', valign='m')
    D.text(s, '라임색 = 검증 데이터  ·  k번 반복한 평갓값의 평균으로 성능을 추정한다.',
           M + 0.34, 5.0, 7.0, 0.3, size=10.5, color=C['muted'], valign='m')
    x2 = M + 7.58
    D.card(s, x2, 2.1, 4.55, 1.42, C['limeTin2'], C['line'])
    D.text(s, '과적합 여부 확인하기', x2 + 0.3, 2.28, 3.5, 0.34, size=13, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '훈련 데이터로 학습시키고 검증 데이터로 평가했을 때, 모델이 검증 데이터에 잘 작동하지 않으면 과적합을 의심할 수 있다.',
           x2 + 0.3, 2.68, 3.95, 0.72, size=10.5, color=C['body'], ls=1.3)
    D.card(s, x2, 3.68, 4.55, 1.57, C['charcoal'])
    D.text(s, '최종 성능은 무엇으로 평가할까?', x2 + 0.3, 3.86, 3.9, 0.34, size=13, bold=True,
           color=C['lime'], valign='m')
    D.bullets(s, ['데이터가 충분하면 → 검증으로 점검 후 테스트로 최종 평가',
                  '데이터가 작으면 → 훈련 · 테스트로만 분할',
                  '데이터가 매우 작으면 → 교차 검증 추정치를 사용'],
              x2 + 0.3, 4.26, 3.95, 0.85, size=9.5, color=C['mutedD'], sa=4, ls=1.2)
    D.card(s, M, 5.5, CW, 0.95, C['limeTin2'], C['line'])
    D.text(s, '핵심', M + 0.4, 5.5, 0.8, 0.95, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.text(s, '교차 검증은 데이터를 아껴 쓰면서도 “이 모델이 새로운 데이터에 잘 작동할까?”를 여러 번 확인하는 방법이다.',
           M + 1.35, 5.5, 10.3, 0.95, size=12.5, color=C['charcoal'], valign='m')
    D.pnum(s, 29)
