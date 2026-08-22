# -*- coding: utf-8 -*-
"""Ⅳ단원 슬라이드 22~34 : 오렌지 실습 · 분류 확장 · 보고서 · 창의융합 프로젝트 · 마무리"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 22. 오렌지로도 풀 수 있다 ──────────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 214쪽', '코드 없이도 — 오렌지(Orange)로 같은 프로젝트 풀어 보기',
           '오렌지는 위젯을 선으로 연결해 데이터를 분석하는 노코드 시각적 데이터 분석 도구다. 같은 건물 에너지 효율성 예측 프로젝트를, 이번에는 오렌지로 다시 풀어 보자.')
    flow = ['File\n(데이터 불러오기)', 'Feature Statistics\n(통계 정보 확인)', 'Preprocess\n(정규화)',
            'Scatter Plot\n(핵심 속성 확인)', 'Data Sampler\n(데이터 분할)', 'Linear Regression\n(모델 생성)', 'Test and Score\n(성능 평가)']
    fw = 1.66
    for i, t in enumerate(flow):
        x = M + i * (fw + 0.09)
        D.card(s, x, 2.25, fw, 1.35, C['lime'] if i in (5, 6) else C['paper'], None if i in (5, 6) else C['line'])
        D.text(s, t, x + 0.08, 2.25, fw - 0.16, 1.35, size=8.8, bold=True,
               color=C['ink'] if i in (5, 6) else C['charcoal'], align='c', valign='m', ls=1.2)
        if i < len(flow) - 1:
            D.text(s, '→', x + fw - 0.02, 2.25, 0.18, 1.35, size=13, bold=True, color=C['muted'],
                   font=FN, align='c', valign='m')
    D.card(s, M, 3.95, CW, 2.15, C['charcoal'])
    D.text(s, '오렌지, 이렇게 씁니다', M + 0.34, 4.15, 5, 0.3, size=12.5, bold=True, color=C['lime'], valign='m')
    D.bullets(s, ['왼쪽 위젯 상자에서 필요한 위젯을 캔버스로 끌어다 놓는다.',
                  '위젯의 출력(오른쪽)과 다음 위젯의 입력(왼쪽)을 선으로 연결하면 데이터가 순서대로 흘러간다.',
                  '코드를 몰라도 마우스 클릭과 드래그만으로 파이썬과 같은 데이터 분석 · 모델링 과정을 수행할 수 있다.'],
              M + 0.34, 4.5, CW - 0.68, 1.5, size=11, color=C['mutedD'], sa=8, ls=1.3)
    D.pnum(s, 22)

    # ── 23. 오렌지 — 탐색과 전처리 ─────────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 214~215쪽 [오렌지]', '오렌지 — 데이터 불러오기부터 핵심 속성 확인까지',
           '위젯을 연결해 데이터를 불러오고, 정규화한 뒤 산점도로 핵심 속성과 난방 부하의 상관관계를 확인한다.')
    D.card(s, M, 2.15, 5.95, 3.9, C['paper'], C['line'])
    D.text(s, '위젯 연결 순서', M + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['① File — energy_efficiency_data.csv 불러오기 (768개, 10개 속성, 결측치 없음)',
                  '② File – Feature Statistics 연결 — 통계 정보 확인',
                  '③ File – Preprocess 연결 — Normalize Features(0~1)로 정규화',
                  '④ Preprocess – Scatter Plot 연결 — x축 Relative_Compactness · Roof_Area, y축 Heating_Load'],
              M + 0.3, 2.78, 5.4, 2.9, size=10.5, sa=9, ls=1.3)
    x2 = M + 6.18
    D.card(s, x2, 2.15, 5.95, 3.9, C['charcoal'])
    D.text(s, '산점도 해석', x2 + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['lime'], valign='m')
    D.bullets(s, ['건물 조밀도가 증가할수록 난방 부하도 증가하는 경향 — 양(+)의 상관관계',
                  '지붕 면적이 증가할수록 난방 부하는 줄어드는 경향 — 음(-)의 상관관계',
                  '표면적, 벽 면적, 지붕 면적은 매우 큰 값, 유리 면적 분포 등은 매우 작은 값이라 정규화가 필요했다'],
              x2 + 0.3, 2.78, 5.4, 2.5, size=10.5, color=C['mutedD'], sa=10, ls=1.3)
    D.text(s, '[협력적 문제 해결]  다른 속성들도 시각화하여 난방 부하를 예측하는 핵심 속성이 무엇인지 친구들과 찾아보자.',
           x2 + 0.3, 5.3, 5.4, 0.6, size=9.3, bold=True, color=C['lime'], ls=1.25)
    D.pnum(s, 23)

    # ── 24. 오렌지 — 모델 생성과 평가 ──────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 215~216쪽 [오렌지]', '오렌지 — 독립 · 종속 변수 설정, 모델 생성과 평가',
           'Select Columns로 독립 · 종속 변수를 정하고, Data Sampler로 나눈 데이터를 Linear Regression에 연결해 학습 · 평가한다.')
    steps = [('①', 'Select Columns', 'Features = Roof_Area(지붕 면적)\nTarget = Heating_Load(난방 부하)'),
             ('②', 'Data Sampler', '훈련 데이터 70% · 테스트 데이터 30%로 분할'),
             ('③', 'Linear Regression', 'Data Sampler → Data(훈련 데이터)를 연결해 모델 학습'),
             ('④', 'Test and Score', '교차 검증 및 Remaining Data(테스트 데이터)로 성능 평가')]
    cw, ch = 2.92, 2.3
    for i, (n, t, d) in enumerate(steps):
        x = M + i * (cw + 0.15)
        D.card(s, x, 2.15, cw, ch, C['limeTin2'] if i % 2 else C['paper'], C['line'])
        D.text(s, n, x + 0.22, 2.3, 0.5, 0.4, size=16, bold=True, color=C['limeMid'], font=FN, valign='m')
        D.text(s, t, x + 0.22, 2.72, cw - 0.44, 0.34, size=12, bold=True, color=C['charcoal'], valign='m', font=FN)
        D.text(s, d, x + 0.22, 3.12, cw - 0.44, 1.15, size=9.5, color=C['body'], ls=1.28)
    D.card(s, M, 4.7, CW, 1.4, C['charcoal'])
    D.text(s, 'R² score (Test data) = 0.736', M + 0.34, 4.86, 6, 0.4, size=17, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, 'Predictions 위젯으로 확인한 단순 선형 회귀 모델의 결정계수는 R²=0.736으로, 테스트 데이터에 대한 설명력이 높은 편이다. 파이썬으로 만든 모델과 거의 같은 결과다.',
           M + 0.34, 5.35, CW - 0.68, 0.65, size=10.5, color=C['mutedD'], ls=1.28)
    D.pnum(s, 24)

    # ── 25. 오렌지 — 모델 성능 개선 ───────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 217쪽 [오렌지]', '오렌지 — 다중 선형 회귀로 모델 성능 개선하기',
           '종속 변수에 많은 영향을 미치는 지붕 면적 · 표면적 · 전체 높이 · 조밀도를 독립 변수로 추가해 다중 선형 회귀로 다시 학습해 보자.')
    D.card(s, M, 2.15, 6.9, 3.5, C['paper'], C['line'])
    D.text(s, 'Select Columns 수정하기', M + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['Features에 Roof_Area · Surface_Area · Overall_Height · Relative_Compactness를 추가한다.',
                  'Target은 그대로 Heating_Load(난방 부하)로 둔다.',
                  '변경 후 Predictions 위젯에서 성능이 어떻게 달라졌는지 다시 확인한다.'],
              M + 0.3, 2.78, 6.3, 1.6, size=11, sa=10, ls=1.3)
    D.text(s, '[협력적 문제 해결]  독립 변수를 추가하거나 알고리즘을 변경해 성능을 높이는 방법을 친구들과 찾아 비교 · 분석해 최적의 모델을 선택해 보자.',
           M + 0.3, 4.55, 6.3, 0.9, size=10, bold=True, color=C['limeDeep'], ls=1.3)
    x2 = M + 7.15
    D.card(s, x2, 2.15, 5.18, 3.5, C['charcoal'])
    D.text(s, '회귀계수로 보는 영향력', x2 + 0.3, 2.35, 4.6, 0.3, size=12, bold=True, color=C['lime'], valign='m')
    D.text(s, 'Linear Regression에 Data Table을 연결하면 완성한 모델의 속성별 회귀계수와 절편을 수치로 확인할 수 있다.',
           x2 + 0.3, 2.72, 4.6, 0.7, size=10, color=C['mutedD'], ls=1.28)
    D.text(s, '독립 변수  ·  Roof_Area(지붕 면적) · Surface_Area(표면적) · Overall_Height(전체 높이) · Relative_Compactness(조밀도)',
           x2 + 0.3, 3.5, 4.6, 0.6, size=9.3, color=C['mutedD'], ls=1.25)
    D.card(s, x2 + 0.3, 4.2, 4.6, 1.1, C['slate'], C['lineD'])
    D.text(s, 'R² score (Test data) = 0.835', x2 + 0.5, 4.35, 4.2, 0.4, size=15, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, '테스트 데이터로 평가한 결과, 성능이 0.736 → 0.835로 개선되었다.', x2 + 0.5, 4.78, 4.2, 0.4, size=9.5, color=C['mutedD'], ls=1.2)
    D.pnum(s, 25)

    # ── 26. 오렌지 — 활용과 윤리적 영향력 평가 ─
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 217~218쪽 [오렌지]', '오렌지 — 모델 활용하기, 그리고 윤리적 · 사회적 영향력 평가하기',
           '완성된 모델이 편향되지 않고 정확한 예측을 하는지 확인하려면, 모델의 작동 원리를 이해하고 투명성을 검토해야 한다.')
    D.card(s, M, 2.15, 5.95, 3.4, C['paper'], C['line'])
    D.text(s, '모델 활용 문제 해결하기', M + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['건축가가 되어 설계한 건물 구조 데이터를 new_data.csv로 만든다.',
                  'File 위젯으로 new_data.csv를 불러온다.',
                  'new_data – Predictions를 연결해 난방 부하 값을 예측한다.',
                  '건물의 구조적 특성에 따라 난방 부하가 어떻게 달라지는지 해석한다.'],
              M + 0.3, 2.78, 5.4, 2.5, size=10.5, sa=9, ls=1.3)
    x2 = M + 6.18
    D.card(s, x2, 2.15, 5.95, 3.4, C['charcoal'])
    D.text(s, '더 알아보기 — 모델의 한계', x2 + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '정규화한 지붕 면적이 0.111인 건물의 실제 난방 부하는 0.804였지만, 모델은 0.730으로 예측했다. 지붕 면적이 1.0인 두 건물의 실제 난방 부하가 각각 0.352와 0.169로 다른데도, 모델은 둘 다 0.212로 같게 예측했다.',
           x2 + 0.3, 2.75, 5.4, 1.7, size=10, color=C['mutedD'], ls=1.3)
    D.text(s, '→  지붕 면적 하나만 같아도 실제 난방 부하는 건물마다 다를 수 있다. 속성 하나만으로 만든 모델은 건물의 에너지 효율을 정확히 예측하지 못할 가능성이 크다.',
           x2 + 0.3, 4.5, 5.4, 0.9, size=9.8, bold=True, color=C['lime'], ls=1.28)
    D.text(s, '모델의 작동 원리를 명확히 이해하고, 투명성을 검토하며, 어떤 기준으로 결정을 내리는지 설명할 수 있어야 한다.', M, 5.75, CW, 0.4,
           size=11, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 26)

    # ── 27. 더 알아보기 — 분류 모델로 등급 예측 ─
    s = D.light(p)
    D.head(s, '5차시  ·  교과서 219쪽 [더 알아보기]', '분류 모델로 에너지 효율성 등급을 예측할 수 있어요',
           '로지스틱 회귀 모델을 이용하면, 난방 부하라는 수칫값 예측 문제를 3등급으로 나누는 분류 문제로도 풀 수 있다.')
    steps = [('1', '분류 기준 선정', '‘이산화(discretization)’ 과정으로 연속된 종속 변수 Heating_Load를 1 · 2 · 3등급 3개의 분륫값으로 변환한다.'),
             ('2', '사용할 속성 구분', '등급 분류에 사용할 속성(독립 변수)을 정한다. 예) 지붕 면적 · 표면적 · 전체 높이 · 조밀도.'),
             ('3', '분류 모델 선정', '주어진 속성값에 따라 세 분륫값에 포함될 확률을 계산하는 로지스틱 회귀 모델을 사용한다.'),
             ('4', '결과 분석', '모델을 학습시킨 뒤 혼동 행렬을 구하고 분류 정확도를 평가한다.')]
    cw, ch = 2.92, 2.85
    for i, (n, t, d) in enumerate(steps):
        x = M + i * (cw + 0.15)
        D.card(s, x, 2.15, cw, ch, C['limeTin2'] if i % 2 else C['paper'], C['line'])
        D.text(s, n, x + 0.22, 2.3, 0.5, 0.4, size=17, bold=True, color=C['limeMid'], font=FN, valign='m')
        D.text(s, t, x + 0.22, 2.75, cw - 0.44, 0.5, size=12.5, bold=True, color=C['charcoal'], ls=1.15)
        D.text(s, d, x + 0.22, 3.28, cw - 0.44, 1.5, size=9.6, color=C['body'], ls=1.3)
    D.text(s, '같은 데이터라도, 수칫값을 그대로 예측(회귀)할 수도 있고 구간으로 나누어 분류할 수도 있다는 것을 보여 주는 사례다.', M, 5.3, CW, 0.4,
           size=11, bold=True, color=C['limeDeep'], valign='m', ls=1.2)
    D.pnum(s, 27)

    # ── 28. 프로젝트 보고서 작성 방법 ─────────
    s = D.light(p)
    D.head(s, '5차시  ·  교과서 220~221쪽', '인공지능 프로젝트 보고서 작성 방법',
           '프로젝트 보고서는 프로젝트 수행의 모든 과정을 정리한 최종 결과물이다. 아래 여섯 항목을 포함하는 것이 좋다.')
    items = [('탐구 주제(제목)', '전체 탐구 내용을 포함해, 주제만 보고도 어떤 탐구를 수행했는지 짐작할 수 있도록 표현한다.'),
             ('1. 문제 정의', '주제를 선정한 이유와 해결하고자 하는 문제를 구체적으로 작성하고, 인공지능으로 해결 가능한지 검토한다.'),
             ('2. 데이터 수집과 전처리', '데이터 수집 방법을 소개하고, 결측치 · 이상치 등 전처리 과정과 핵심 속성 추출 과정을 작성한다.'),
             ('3. 모델 생성', '학습에 사용한 기계학습 알고리즘을 설명하고, 훈련 데이터로 학습한 결과를 작성한다.'),
             ('4. 모델 평가', '테스트 데이터로 평가한 성능을 기술하고, 모델이 윤리적 · 사회적으로 미칠 영향을 설명한다.'),
             ('5. 모델 활용 문제 해결 · 6. 참고 문헌', '새 데이터의 예측 결과로 문제 해결을 설명하고, 책 · 논문 · 사이트 등 참고 문헌을 정리한다.')]
    cw, ch = 3.93, 1.42
    for i, (t, d) in enumerate(items):
        x = M + (i % 3) * (cw + 0.17)
        y = 2.05 + (i // 3) * (ch + 0.16)
        D.card(s, x, y, cw, ch, C['limeTin2'] if i % 3 == 1 else C['paper'], C['line'])
        D.text(s, t, x + 0.24, y + 0.16, cw - 0.48, 0.36, size=11.5, bold=True, color=C['charcoal'], ls=1.1)
        D.text(s, d, x + 0.24, y + 0.56, cw - 0.48, 0.8, size=9.3, color=C['body'], ls=1.25)
    D.link_btn(s, M, 5.3, 3.6, '학생 보고서 작성 예', 'https://dtqr.kr/4XvGzBU')
    D.link_btn(s, M + 3.85, 5.3, 3.6, '보고서 작성 가이드', 'https://dtqr.kr/32FzfVD')
    D.pnum(s, 28)

    # ── 29. 프로젝트 평가 기준 ─────────────────
    s = D.actbg(p)
    D.head(s, '5차시  ·  교과서 221쪽', '프로젝트 평가 기준',
           '지속가능발전목표 인공지능 프로젝트의 수행 과정을, 아래 네 영역으로 평가해 보자.')
    rows = [('1. 주제의 적절성', '인공지능으로 해결하기에 적합한 SDGs 문제를 정의하였는가?'),
            ('2. 문제 해결 방식의 창의성', '인공지능을 적용하여 문제를 해결하는 방법이 창의적인가?'),
            ('3. 인공지능 소프트웨어의 완성도', '성능과 사회적 영향력을 평가하고, 완성한 모델로 문제를 해결하였는가?'),
            ('4. 다른 사람과의 협업 능력', '프로젝트 전 과정에서 팀원과 협력하여 문제를 해결하였는가?')]
    for i, (t, d) in enumerate(rows):
        y = 2.15 + i * 1.02
        D.card(s, M, y, CW, 0.9, C['white'], C['line'])
        D.chip(s, M + 0.28, y + 0.25, str(i + 1), 0.4)
        D.text(s, t, M + 0.85, y + 0.16, 3.6, 0.6, size=12, bold=True, color=C['charcoal'], valign='m', ls=1.15)
        D.text(s, d, M + 4.65, y + 0.16, CW - 4.9, 0.6, size=10.8, color=C['body'], valign='m', ls=1.25)
    D.pnum(s, 29)

    # ── 30. 창의융합코딩 ① 문제 정의하기 ──────
    s = D.actbg(p)
    D.head(s, '5차시  ·  창의 · 융합 · 코딩 프로젝트  ·  교과서 222~223쪽', '우리만의 프로젝트 ① — 문제 정의하기',
           '인공지능으로 지속가능발전목표를 해결하는, 우리 모둠만의 프로젝트를 지금부터 직접 만들어 보자.')
    D.card(s, M, 2.15, 5.95, 3.35, C['white'], C['line'])
    D.text(s, '(1) 문제 발견하기', M + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['우리 인류가 겪고 있는 문제에 공감하며 문제를 발견한다.',
                  '발견한 문제를 포스트잇에 작성하고, 중요성 · 실현 가능성 2차원 평면에 붙인다.',
                  '모둠원이 스티커로 투표해, 가장 많은 지지를 받은 주제를 선택한다.',
                  '모둠이 협력해 문제 해결 아이디어를 그림으로 도식화한다.'],
              M + 0.3, 2.78, 5.4, 2.6, size=10.5, sa=8, ls=1.28)
    x2 = M + 6.18
    D.card(s, x2, 2.15, 5.95, 3.35, C['white'], C['line'])
    D.text(s, '(2) 문제 분석하기', x2 + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['charcoal'], valign='m')
    tbl = [('문제 상황', '(예시) 현재 겪고 있는 어려움을 적는다'), ('목표', '(예시) 도달하고 싶은 상태를 적는다'),
           ('해결할 문제', '(예시) 질문 형태로 표현한다'), ('지속가능발전목표 관련성', '(예시) 관련된 SDGs 번호와 이유를 적는다')]
    for i, (k, v) in enumerate(tbl):
        y = 2.78 + i * 0.72
        D.card(s, x2 + 0.3, y, 5.35, 0.6, C['paper'])
        D.text(s, k, x2 + 0.48, y, 1.9, 0.6, size=10, bold=True, color=C['limeDeep'], valign='m')
        D.text(s, v, x2 + 2.4, y, 3.15, 0.6, size=9.3, color=C['muted'], valign='m', ls=1.15)
    D.text(s, '아이디어 표현 — ① 목표(주제) 관련 단어  ② 아이디어 제목과 그림  ③ 데이터 수집 · 처리 방법  ④ 구체적인 해결 방법',
           M, 5.7, CW, 0.4, size=10.5, color=C['muted'], valign='m')
    D.pnum(s, 30)

    # ── 31. 창의융합코딩 ② 데이터~모델 생성 ───
    s = D.actbg(p)
    D.head(s, '5차시  ·  교과서 224쪽', '우리만의 프로젝트 ② — 데이터 수집 · 전처리, 모델 생성하기',
           '문제를 정의했다면, 이제 데이터를 모으고 다듬어 모델을 만들 차례다.')
    D.card(s, M, 2.15, 3.93, 3.35, C['white'], C['line'])
    D.text(s, '단계 2  데이터 수집 · 전처리', M + 0.26, 2.35, 3.5, 0.55, size=11.5, bold=True, color=C['charcoal'], ls=1.15)
    D.bullets(s, ['어떤 유형(정형 · 비정형)의 데이터를 어떻게 수집할 것인가?',
                  '수집한 데이터는 어떤 속성 · 유형으로 이루어져 있는가?',
                  '결측치 · 이상치가 있는가? 시각화 · 상관관계로 핵심 속성을 추출한다.',
                  '정규화 등 기계학습에 필요한 형태로 전처리하고, 훈련 · 테스트 데이터로 분할한다.'],
              M + 0.26, 2.82, 3.5, 2.55, size=9.5, sa=8, ls=1.28)
    x2 = M + 4.16
    D.card(s, x2, 2.15, 3.93, 3.35, C['white'], C['line'])
    D.text(s, '단계 3  모델 생성하기', x2 + 0.26, 2.35, 3.5, 0.55, size=11.5, bold=True, color=C['charcoal'], ls=1.15)
    D.bullets(s, ['어떤 기계학습 유형(지도 · 비지도 · 강화)으로 해결할 수 있는가?',
                  '문제 해결에 적합한 알고리즘을 선택해 그림으로 표현한다.',
                  '기계학습 모델을 생성하여 훈련 데이터로 학습을 수행한다.',
                  '학습을 반복하며 검증 데이터로 성능이 어떻게 달라지는지 확인한다.'],
              x2 + 0.26, 2.82, 3.5, 2.55, size=9.5, sa=8, ls=1.28)
    x3 = M + 8.32
    D.card(s, x3, 2.15, 3.81, 3.35, C['charcoal'])
    D.text(s, '기록해 둘 것', x3 + 0.26, 2.35, 3.3, 0.3, size=11.5, bold=True, color=C['lime'], valign='m')
    D.bullets(s, ['수집 데이터의 속성 1, 속성 2 …',
                  '전처리 전 · 후 데이터의 변화',
                  '선택한 기계학습 유형과 알고리즘',
                  '학습 결과(그래프 · 수치)'],
              x3 + 0.26, 2.75, 3.3, 2.2, size=9.5, color=C['mutedD'], sa=8, ls=1.28)
    D.pnum(s, 31)

    # ── 32. 창의융합코딩 ③ 평가 · 활용 · 공유 ──
    s = D.actbg(p)
    D.head(s, '5차시  ·  교과서 224~225쪽', '우리만의 프로젝트 ③ — 모델 평가, 활용, 그리고 공유하기',
           '완성한 모델을 평가 · 개선하고, 새로운 데이터로 문제를 해결한 뒤 보고서로 공유한다.')
    steps = [('4', '모델 평가하기', '테스트 데이터로 예측 결과를 확인하고 성능 지표를 계산한다. 윤리적 문제 · 사회적 영향이 있는지 토의하고, 필요하면 데이터나 알고리즘을 바꿔 개선한다.'),
             ('5', '모델 활용 문제 해결하기', '새로운 데이터를 입력해 예측 결과를 확인한다. 이 결과로 처음 설정한 문제와 SDGs를 어떻게 해결할 수 있는지 해석한다.'),
             ('6', '보고서 및 결과 공유하기', '모둠원이 공유 문서로 협력하여 보고서를 작성한다(221쪽 참고). 완성한 보고서는 발표나 갤러리 워크로 공유한다.')]
    cw = 3.93
    for i, (n, t, d) in enumerate(steps):
        x = M + i * (cw + 0.17)
        D.card(s, x, 2.15, cw, 2.5, C['white'], C['line'])
        D.chip(s, x + 0.26, 2.32, n, 0.4, 13)
        D.text(s, t, x + 0.8, 2.3, cw - 1.05, 0.5, size=13, bold=True, color=C['charcoal'], ls=1.15, valign='m')
        D.text(s, d, x + 0.26, 2.92, cw - 0.52, 1.6, size=9.8, color=C['body'], ls=1.3)
    D.card(s, M, 4.85, CW, 1.5, C['charcoal'])
    D.text(s, '평가 기준(225쪽)', M + 0.34, 5.03, 3, 0.3, size=11.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '1 문제 정의 — 현재 · 목표 상태 분석, 질문 형태의 문제, 아이디어 도식화   ·   2 데이터 수집과 전처리 — 수집 방법, 전처리, 핵심 속성 추출\n3 모델 생성 — 유형 · 알고리즘 설명, 학습 결과   ·   4 모델 평가 — 성능 평가와 해석, 개선 결과   ·   5 모델 활용 — 예측 결과로 문제 해결 가능성 기술   ·   6 참고 문헌',
           M + 0.34, 5.35, CW - 0.68, 0.9, size=9.3, color=C['mutedD'], ls=1.3)
    D.pnum(s, 32)

    # ── 33. 개념 정리 ──────────────────────────
    s = D.light(p)
    D.head(s, '대단원 마무리', '개념 정리 — 한 장으로 다시 보기',
           '두 개의 중단원에서 배운 핵심 개념을 정리해 보자.')
    secs = [('01', '지속가능발전목표와 인공지능',
             ['SDGs — 사람 · 번영 · 지구 환경 · 평화(협력)를 위한 17개 목표, 169개 세부 목표',
              '기후 변화 · 폐기물 · 재생 에너지 등 인류가 직면한 문제를 통계로 확인했다',
              '재활용 로봇 · 탄소 관리 · 교통량 분석 · 스마트 농업 등 인공지능으로 해결한 사례가 있다']),
            ('02', '인공지능 프로젝트',
             ['인공지능 프로젝트 5단계 — 문제 정의 · 데이터 수집·전처리 · 모델 생성 · 모델 평가 · 모델 활용',
              '건물 에너지 효율성 예측 모델을 선형 회귀로 만들고, 파이썬 · 오렌지 두 가지 방법으로 실습했다',
              '모델의 윤리적 · 사회적 영향력을 평가하고, 보고서로 프로젝트 전 과정을 정리한다'])]
    cw, gy, ch = 5.95, 2.15, 3.9
    for i, (n, t, its) in enumerate(secs):
        x = M + i * (cw + 0.23)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i == 1 else C['paper'], C['line'])
        D.chip(s, x + 0.32, gy + 0.3, n, 0.44, 13)
        D.text(s, t, x + 0.88, gy + 0.27, cw - 1.2, 0.5, size=16, bold=True,
               color=C['charcoal'], valign='m')
        D.bullets(s, its, x + 0.32, gy + 0.95, cw - 0.64, 2.8, size=11, sa=12, ls=1.35)
    D.text(s, '두 흐름은 하나로 이어진다 —  세상의 문제를 SDGs로 발견한 뒤(01) → 그 문제를 인공지능 프로젝트로 직접 해결한다(02).',
           M, 6.25, CW, 0.4, size=11.5, color=C['muted'], valign='m')
    D.pnum(s, 33)

    # ── 34. 마무리 · 진로 ──────────────────────
    s = D.dark(p)
    D.head(s, '정리하며', '인공지능으로, 세상의 문제를 풀어 보자',
           '스스로 점검하고, 이 분야가 어떤 진로로 이어지는지도 살펴보자.', dk=True)
    D.card(s, M, 2.2, 7.5, 3.35, C['charcoal'], C['lineD'])
    D.text(s, '스스로 점검하기', M + 0.32, 2.4, 4, 0.34, size=13.5, bold=True, color=C['lime'], valign='m')
    chk = [('지속가능발전목표를 해결하기 위해 인공지능을 적용할 수 있는 방안을 탐색하고, 프로젝트 주제를 도출할 수 있는가?', '200쪽'),
           ('인공지능 문제 해결 과정에 기반하여 프로젝트 수행 계획을 구안할 수 있는가?', '204쪽'),
           ('프로젝트를 수행하는 과정에서 협력적인 문제 해결 자세로 인공지능 소프트웨어를 개발할 수 있는가?', '204쪽'),
           ('인공지능의 사회적 영향을 고려하여 소프트웨어를 개발하고, 평가 결과를 반영해 성능을 개선할 수 있는가?', '204쪽')]
    for i, (t, pg) in enumerate(chk):
        y = 2.85 + i * 0.62
        D.card(s, M + 0.32, y + 0.09, 0.26, 0.26, C['slate'], C['gray'], 0.05)
        D.text(s, t, M + 0.72, y, 5.85, 0.55, size=9.8, color=C['mutedD'], valign='m', ls=1.18)
        D.text(s, pg, M + 6.6, y, 0.7, 0.42, size=9.5, font=FN, color=C['lime'], align='r', valign='m')
    D.card(s, 8.4, 2.2, 4.33, 3.35, C['lime'])
    D.text(s, '나의 꿈 · 나의 미래', 8.72, 2.4, 3.7, 0.34, size=13.5, bold=True, color=C['ink'], valign='m')
    for i, (job, d) in enumerate([('데이터 사이언티스트', '데이터를 수집 · 분석하여 사회 문제를 해결하는 인공지능 모델을 설계 · 개발한다.'),
                                  ('ESG · 지속가능성 분석가', 'SDGs와 연계한 데이터를 분석해 기업 · 사회의 지속 가능한 전략을 제시한다.')]):
        y = 2.82 + i * 1.15
        D.text(s, job, 8.72, y, 3.7, 0.34, size=12.5, bold=True, color=C['ink'], valign='m')
        D.text(s, d, 8.72, y + 0.34, 3.7, 0.7, size=10, color=C['olive'], ls=1.25)
    D.text(s, '필요한 역량  ·  데이터 분석 · 문제 정의 능력 · 협업 · 사회적 감수성',
           8.72, 5.08, 3.7, 0.34, size=9.5, bold=True, color=C['olive'], valign='m')
    D.link_btn(s, M, 5.85, 3.4, '커리어넷에서 직업 찾아보기', 'https://www.career.go.kr/', dk=True)
    D.text(s, '인공지능 기초, 여기서 끝이 아니다.\n이제 여러분이 발견한 문제를, 직접 만든 모델로 풀어 볼 시간이다.',
           4.3, 5.85, 8.43, 0.6, size=12, bold=True, color=C['lime'], valign='m', ls=1.25)
    D.pnum(s, 34, True)
