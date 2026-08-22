# -*- coding: utf-8 -*-
"""Ⅳ단원 슬라이드 9~21 : 02 인공지능 프로젝트 — PBL 5단계 · 파이썬 실습(건물 에너지 효율 예측)"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 9. PBL과 인공지능 프로젝트 5단계 ───────
    s = D.light(p)
    D.head(s, '2차시  ·  02 인공지능 프로젝트  ·  교과서 204쪽', '프로젝트 기반 학습(PBL)과 인공지능 프로젝트 5단계',
           '프로젝트 기반 학습(PBL)은 실제 세계의 문제를 해결하기 위해 협력하여 팀으로 작업하는 학습 접근 방식이다. 지속 가능한 발전을 달성하기 위한 인공지능 프로젝트 수행 절차는 다음과 같다.')
    steps = [('1', '문제 정의하기', '인공지능으로 해결할 수 있는 문제를 정의한다.'),
             ('2', '데이터 수집 및\n전처리하기', '데이터를 수집 · 탐색하고 핵심 속성을 추출해 가공한다.'),
             ('3', '모델 생성하기', '기계학습 유형 · 알고리즘을 선정해 모델을 학습시킨다.'),
             ('4', '모델 평가하기', '테스트 데이터로 성능을 평가하고 개선한다.'),
             ('5', '모델 활용 문제\n해결하기', '새 데이터로 예측하고 문제 해결 여부를 해석한다.')]
    cw, gy, ch = 2.31, 2.1, 2.15
    for i, (n, t, d) in enumerate(steps):
        x = M + i * (cw + 0.1)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i in (0, 4) else C['paper'], C['line'])
        D.chip(s, x + 0.2, gy + 0.2, n, 0.4, 13)
        D.text(s, t, x + 0.2, gy + 0.72, cw - 0.4, 0.55, size=11.5, bold=True, color=C['charcoal'], valign='t', ls=1.15)
        D.text(s, d, x + 0.2, gy + 1.35, cw - 0.4, 0.7, size=8.8, color=C['body'], ls=1.25)
        if i < 4:
            D.text(s, '→', x + cw - 0.02, gy, 0.19, ch, size=14, bold=True, color=C['muted'],
                   font=FN, align='c', valign='m')
    D.card(s, M, 4.55, CW, 1.65, C['charcoal'])
    D.text(s, '프로젝트 전 과정에서 잊지 말아야 할 것', M + 0.34, 4.73, 6, 0.3, size=12, bold=True, color=C['lime'], valign='m')
    D.bullets(s, ['협력적 문제 해결 — 전 과정에서 팀원과 협력하여 문제를 해결한다.',
                  '윤리적 · 사회적 영향 고려 — 인공지능이 미칠 수 있는 영향을 고려해야 한다.',
                  '보고서 작성 — 프로젝트를 수행한 후 전 과정을 정리한 보고서를 작성한다.'],
              M + 0.34, 5.08, CW - 0.68, 1.1, size=11, color=C['mutedD'], sa=7, ls=1.28)
    D.pnum(s, 9)

    # ── 10. 프로젝트 소개 · 단계1 문제 발견하기 ─
    s = D.light(p)
    D.head(s, '[프로젝트]  2차시  ·  교과서 205쪽', '건물의 에너지 효율성을 예측하는 인공지능 모델 만들기',
           '지속가능발전목표 중 기후 변화 대응(13) · 모두를 위한 깨끗한 에너지(7) · 육상 생태계 보호(15)와 같은 지구 환경 문제를, 인공지능으로 해결할 수 있는 문제로 정의해 보자.', ts=24)
    D.card(s, M, 2.15, 7.1, 3.35, C['paper'], C['line'])
    D.pill(s, M + 0.3, 2.35, 3.4, 0.34, '단계 1 — (1) 문제 발견하기', 10.5)
    D.text(s, '기후 변화로 지구가 겪고 있는 문제를 살펴보자', M + 0.3, 2.82, 6.5, 0.5, size=12.5, bold=True, color=C['charcoal'], ls=1.2)
    D.bullets(s, ['국립기상과학원 — 온난화로 북극 빙하는 2060년 이후 급격히 감소, 2100년에 거의 소멸 예상',
                  '기상청 기후정보포털 — 최근 10년간 이산화 탄소 등 온실가스 배출량이 점진적으로 증가',
                  '최근 10년간 지구의 온실가스 배출량과 기온이 함께 증가하고 있다'],
              M + 0.3, 3.4, 6.5, 1.9, size=10.5, sa=8, ls=1.3)
    x2 = M + 7.4
    D.card(s, x2, 2.15, 5.33, 3.35, C['charcoal'])
    D.text(s, '활동 방법 — 문제를 질문으로 표현하기', x2 + 0.3, 2.35, 4.7, 0.3, size=12, bold=True, color=C['lime'], valign='m')
    D.bullets(s, ['① 포스트잇에 질문 형태로 문제를 표현한다.',
                  '② 중요성(얼마나 중요한 문제인지)을 평가한다.',
                  '③ 실현 가능성(프로젝트로 실현 가능한 정도)을 평가한다.',
                  '④ 중요성 · 실현 가능성 2차원 평면에 배치하고 토의하여 해결할 문제를 선택한다.'],
              x2 + 0.3, 2.75, 4.7, 2.5, size=10.3, color=C['mutedD'], sa=8, ls=1.3)
    D.pnum(s, 10)

    # ── 11. 단계1 문제 분석 · 아이디어 표현 ────
    s = D.light(p)
    D.head(s, '2차시  ·  교과서 206쪽', '단계 1 — (2) 문제 분석하기, (3) 아이디어 표현하기',
           '문제를 구체적으로 정의하려면 현재 상태와 목표 상태를 인식하고, 기계학습으로 해결할 수 있는 문제인지 판단해야 한다.')
    D.card(s, M, 2.15, 5.95, 3.1, C['paper'], C['line'])
    D.text(s, '(2) 문제 분석하기', M + 0.3, 2.35, 4, 0.32, size=13, bold=True, color=C['charcoal'], valign='m')
    D.card(s, M + 0.3, 2.78, 5.35, 1.0, C['white'])
    D.text(s, '현재 상태', M + 0.5, 2.86, 2.3, 0.24, size=9.5, bold=True, color=C['limeDeep'], valign='m')
    D.text(s, '기후 변화로 지구의 온도가 상승하고, 여름 · 겨울철 에너지 사용량이 급증하고 있다.',
           M + 0.5, 3.1, 4.9, 0.6, size=9.8, color=C['body'], ls=1.25)
    D.card(s, M + 0.3, 3.9, 5.35, 1.0, C['lime'])
    D.text(s, '목표 상태', M + 0.5, 3.98, 2.3, 0.24, size=9.5, bold=True, color=C['olive'], valign='m')
    D.text(s, '건물의 에너지 효율성을 높일 수 있는 구조적 요인을 찾는다.',
           M + 0.5, 4.22, 4.9, 0.6, size=9.8, bold=True, color=C['ink'], ls=1.25)
    x2 = M + 6.18
    D.card(s, x2, 2.15, 5.95, 3.1, C['charcoal'])
    D.text(s, '(3) 아이디어 표현하기', x2 + 0.3, 2.35, 4, 0.32, size=13, bold=True, color=C['lime'], valign='m')
    D.bullets(s, ['① 지속가능발전목표와 관련하여 프로젝트 주제를 작성한다.',
                  '② 문제 해결 아이디어를 제목과 그림으로 표현한다.',
                  '③ 필요한 데이터의 유형과 수집 방법을 작성한다.',
                  '④ 기계학습 모델로 어떻게 문제를 해결할지 실현 방법을 구체적으로 작성한다.'],
              x2 + 0.3, 2.75, 5.35, 2.3, size=10.5, color=C['mutedD'], sa=8, ls=1.3)
    D.text(s, '“어떻게 하면 에너지 사용량을 줄일 수 있을까?” → “에너지 효율이 높은 건물을 지으면 줄일 수 있겠어!”',
           M, 5.5, CW, 0.5, size=11.5, bold=True, color=C['limeDeep'], valign='m', ls=1.25)
    D.pnum(s, 11)

    # ── 12. 인공지능 프로젝트 계획서 ──────────
    s = D.light(p)
    D.head(s, '2차시  ·  교과서 207쪽', '인공지능 프로젝트 계획서 양식',
           '문제 정의부터 역할 분담까지, 프로젝트를 시작하기 전에 아래 여섯 항목을 모둠에서 함께 채워 보자.')
    items = [('1', '문제 정의하기', '문제를 질문으로 표현하고, 현재 상태 · 목표 상태를 적는다.\n예) 에너지 효율성을 높이려면 어떤 형태의 건물을 지어야 할까?'),
             ('2', '지속가능발전목표와의 관련성', '우리가 정의한 문제가 SDGs와 어떤 관련이 있는지 설명한다.'),
             ('3', '아이디어 표현하기', '문제 해결 아이디어를 그림으로 표현한다.'),
             ('4', '탐구 방법', '어떤 자료를 어떻게 수집할지, 어떤 형태인지, 어떤 모델을 적용할지 작성한다.'),
             ('5', '예상되는 결과와 기대 효과', '프로젝트가 완성되면 어떤 결과를 얻을 수 있을지 예상해 본다.\n예) 집의 구조를 알면 에너지 소모량을 예측할 수 있다.'),
             ('6', '협력적 문제 해결 역할 분담', '모둠원별로 역할을 나누어 적는다.')]
    cw, ch = 3.93, 1.6
    for i, (n, t, d) in enumerate(items):
        x = M + (i % 3) * (cw + 0.17)
        y = 2.05 + (i // 3) * (ch + 0.15)
        D.card(s, x, y, cw, ch, C['limeTin2'] if i % 3 == 1 else C['paper'], C['line'])
        D.chip(s, x + 0.22, y + 0.18, n, 0.34, 11)
        D.text(s, t, x + 0.66, y + 0.16, cw - 0.9, 0.36, size=11.5, bold=True, color=C['charcoal'], valign='m', ls=1.1)
        D.text(s, d, x + 0.22, y + 0.58, cw - 0.44, 0.95, size=8.7, color=C['body'], ls=1.22)
    D.link_btn(s, W - M - 3.6, 5.55, 3.6, '계획서 가이드라인 다운로드', 'https://dtqr.kr/3RYDPo3')
    D.pnum(s, 12)

    # ── 13. 단계2 데이터 수집하기 ──────────────
    s = D.light(p)
    D.head(s, '3차시  ·  교과서 207쪽', '단계 2 — (1) 데이터 수집하기',
           '친환경 에너지 소비를 위해 캐글(Kaggle)에서 에너지 효율(energy efficiency) 데이터를 수집한다. 총 768개 데이터, 10개 속성으로 구성되어 있다.')
    rows = [('Relative_Compactness', '조밀도', '건물 공간을 얼마나 효율적 · 밀집되게 사용했는지 나타내는 지표', '비율(0~1)'),
            ('Surface_Area', '표면적', '건물 외부 표면의 총면적', 'm²'),
            ('Wall_Area', '벽 면적', '건물 외벽의 총면적', 'm²'),
            ('Roof_Area', '지붕 면적', '건물 지붕의 면적', 'm²'),
            ('Overall_Height', '전체 높이', '건물의 바닥부터 최상단까지의 높이', 'm'),
            ('Orientation', '방향', '건물이 향하는 방향(2:북 3:동 4:남 5:서)', '범주형'),
            ('Glazing_Area', '유리 면적', '창문 등 유리의 면적(바닥 대비 백분율)', '비율(0~1)'),
            ('Glazing_Area_Distribution', '유리 면적 분포', '유리 면적 분포(0:없음 1:균일 2~5:방향)', '범주형'),
            ('Heating_Load', '난방 부하 ★종속변수', '난방에 필요한 에너지의 양', 'kWh/m²'),
            ('Cooling_Load', '냉방 부하', '냉방에 필요한 에너지의 양', 'kWh/m²')]
    D.text(s, '속성명', M, 2.1, 3.0, 0.26, size=9.5, bold=True, color=C['muted'], valign='m')
    D.text(s, '용어 · 의미', M + 3.1, 2.1, 7.2, 0.26, size=9.5, bold=True, color=C['muted'], valign='m')
    D.text(s, '단위', M + 10.6, 2.1, 1.5, 0.26, size=9.5, bold=True, color=C['muted'], valign='m')
    for i, (en, kr, mean, unit) in enumerate(rows):
        y = 2.42 + i * 0.365
        D.rect(s, M, y + 0.33, CW, 0.006, C['line'])
        D.text(s, en, M, y, 3.0, 0.32, size=8.8, font=FN, bold=True, color=C['charcoal'], valign='m')
        D.text(s, kr + '  —  ' + mean, M + 3.1, y, 7.2, 0.32, size=8.8, color=C['body'], valign='m')
        D.text(s, unit, M + 10.6, y, 1.5, 0.32, size=8.8, font=FN, color=C['limeDeep'], bold=True, valign='m')
    D.text(s, '캐글  kaggle.com/datasets/ujjwalchowdhury/energy-efficiency-data-set  ·  파일명 energy_efficiency_data.csv',
           M, 6.35, CW, 0.3, size=9, font=FN, color=C['muted'], valign='m')
    D.pnum(s, 13)

    # ── 14. 단계2 탐색적 데이터 분석 ──────────
    s = D.light(p)
    D.head(s, '3차시  ·  교과서 208쪽 [파이썬]', '단계 2 — (2) 탐색적 데이터 분석과 전처리 ①',
           '구글 코랩에 데이터를 불러와 판다스 데이터 프레임에 저장하고, 데이터의 구조와 통계 정보를 확인한다.')
    D.card(s, M, 2.15, 6.9, 3.9, C['charcoal'])
    code = ("import pandas as pd\n"
            "df = pd.read_csv('energy_efficiency_data.csv')\n"
            "df.head()\n\n"
            "df.info()\n"
            "# 768개 데이터, 10개 속성, 결측치 없음, 모두 수치형\n\n"
            "df.describe()\n"
            "# 데이터 분포 · 크기 확인")
    D.text(s, code, M + 0.32, 2.4, 6.3, 3.5, size=10.5, color=C['lime'], font=FN, ls=1.4)
    x2 = M + 7.15
    D.card(s, x2, 2.15, 5.18, 3.9, C['paper'], C['line'])
    D.text(s, '해석', x2 + 0.3, 2.35, 3, 0.3, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.bullets(s, ['전체 데이터는 768개, 총 10개의 속성으로 구성되어 있다.',
                  '결측치는 없고, 데이터 유형은 모두 수치형이다.',
                  '상대 조밀도(Relative_Compactness)의 평균값은 0.76으로 매우 작다.',
                  '표면적(Surface_Area)의 평균값은 671.70으로, 속성값들의 차이가 큰 것을 알 수 있다.'],
              x2 + 0.3, 2.75, 4.6, 2.9, size=10.8, sa=10, ls=1.3)
    D.pnum(s, 14)

    # ── 15. 단계2 정규화와 핵심 속성 추출 ─────
    s = D.light(p)
    D.head(s, '3차시  ·  교과서 209쪽 [파이썬]', '단계 2 — (2) 탐색적 데이터 분석과 전처리 ②',
           '속성값의 차이가 크므로 MinMaxScaler로 모든 값을 0~1 사이로 정규화하고, 핵심 속성과 난방 부하의 상관관계를 산점도로 확인한다.')
    D.card(s, M, 2.15, 6.9, 3.9, C['charcoal'])
    code = ("from sklearn.preprocessing import MinMaxScaler\n"
            "scaler = MinMaxScaler(feature_range=(0, 1))\n"
            "scaled_data = scaler.fit_transform(df)\n"
            "df2 = pd.DataFrame(scaled_data, columns=df.columns)\n\n"
            "import seaborn as sns\n"
            "sns.scatterplot(data=df2, x='Relative_Compactness',\n"
            "                 y='Heating_Load')\n"
            "sns.regplot(data=df2, x='Roof_Area', y='Heating_Load')")
    D.text(s, code, M + 0.32, 2.4, 6.3, 3.5, size=10.5, color=C['lime'], font=FN, ls=1.4)
    x2 = M + 7.15
    D.card(s, x2, 2.15, 5.18, 3.9, C['paper'], C['line'])
    D.text(s, '핵심 속성 추출', x2 + 0.3, 2.35, 4, 0.3, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.bullets(s, ['데이터의 크기가 0~1 사이의 값으로 변환되었다.',
                  '‘조밀도(Relative_Compactness)’와 ‘지붕 면적(Roof_Area)’이 ‘난방 부하(Heating_Load)’라는 에너지 효율 지표와 어떤 상관관계가 있는지 살펴본다.',
                  '산점도와 회귀선으로 두 속성이 난방 부하와 관련 있는지 시각적으로 확인한다.'],
              x2 + 0.3, 2.75, 4.6, 2.9, size=10.8, sa=10, ls=1.3)
    D.pnum(s, 15)

    # ── 16. 이상치 확인과 데이터 분할 ─────────
    s = D.light(p)
    D.head(s, '3차시  ·  교과서 210쪽 [더 알아보기 · 파이썬]', '이상치 확인하기, 훈련 · 테스트 데이터 분할하기',
           '상자그림(box plot)으로 이상치가 있는지 확인하고, 모델 학습을 위해 전체 데이터를 훈련 · 테스트 데이터로 나눈다.')
    D.card(s, M, 2.15, 5.95, 3.35, C['paper'], C['line'])
    D.text(s, '상자그림으로 이상치 확인하기', M + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['상자그림(box plot)을 이용하면 데이터값의 분포를 한눈에 확인할 수 있다.',
                  '모든 속성에 이상치는 없으나, 속성 간 데이터 크기의 차이가 큰 것을 알 수 있다.'],
              M + 0.3, 2.78, 5.4, 1.0, size=11, sa=8, ls=1.3)
    D.card(s, M + 0.3, 3.9, 5.4, 1.4, C['charcoal'])
    D.text(s, "sns.boxplot(data=df)", M + 0.55, 4.05, 4.9, 0.35, size=10.5, color=C['lime'], font=FN)
    D.text(s, '모든 속성을 한 그림에 그려 분포와 이상치를 함께 비교한다.', M + 0.55, 4.5, 4.9, 0.6, size=9.5, color=C['mutedD'], ls=1.25)
    x2 = M + 6.18
    D.card(s, x2, 2.15, 5.95, 3.35, C['charcoal'])
    D.text(s, '데이터 분할과 변수 설정', x2 + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['lime'], valign='m')
    code = ("import numpy as np\n"
            "X = np.array(df2.iloc[:,3])  # 지붕 면적 → 독립 변수\n"
            "y = df2.iloc[:,8]            # 난방 부하 → 종속 변수\n"
            "X = X.reshape(-1,1)\n\n"
            "from sklearn.model_selection import train_test_split\n"
            "X_train, X_test, y_train, y_test = train_test_split(\n"
            "    X, y, test_size=0.3, random_state=42)  # 7:3 분할")
    D.text(s, code, x2 + 0.3, 2.75, 5.4, 2.5, size=9.8, color=C['mutedD'], font=FN, ls=1.35)
    D.pnum(s, 16)

    # ── 17. 단계3 모델 생성 준비 ──────────────
    s = D.light(p)
    D.head(s, '3차시  ·  교과서 210쪽', '단계 3 — (1) 기계학습 유형과 알고리즘 선정하기',
           '건물 특성에 대한 수치 데이터로 난방 부하의 수치를 예측하는 문제이므로, 선형 회귀 알고리즘으로 해결한다.')
    D.card(s, M, 2.15, CW, 3.9, C['charcoal'])
    D.text(s, '[그림 Ⅳ-2]  건물 에너지 효율성 예측 모델', M + 0.34, 2.35, 8, 0.3, size=12.5, bold=True, color=C['lime'], valign='m')
    feats = ['조밀도', '표면적', '벽 면적', '지붕 면적', '전체 높이', '방향', '유리 면적', '유리 면적 분포']
    fw = 1.42
    for i, ft in enumerate(feats):
        x = M + 0.4 + (i % 4) * (fw + 0.08)
        y = 2.8 + (i // 4) * 0.5
        D.card(s, x, y, fw, 0.42, C['slate'], C['lineD'])
        D.text(s, ft, x, y, fw, 0.42, size=9, color=C['mutedD'], align='c', valign='m')
    D.text(s, '독립 변수 (건물 특성)', M + 0.4, 3.85, 6, 0.24, size=9, color=C['dim'], valign='m')
    D.text(s, '↓  훈련 7 : 테스트 3', 5.0, 4.15, 3.3, 0.24, size=9.5, bold=True, color=C['lime'], align='c', valign='m')
    D.card(s, M + 3.3, 4.45, 3.9, 0.6, C['lime'])
    D.text(s, '기계학습 모델 (선형 회귀)', M + 3.3, 4.45, 3.9, 0.6, size=12, bold=True, color=C['ink'], align='c', valign='m')
    D.text(s, '↓', 5.0, 5.1, 3.3, 0.25, size=13, bold=True, color=C['lime'], align='c', valign='m')
    D.card(s, M + 3.3, 5.4, 3.9, 0.5, C['white'])
    D.text(s, '종속 변수 — 난방 부하(Heating_Load)  →  건물 에너지 효율성 예측', M + 3.3, 5.4, 3.9, 0.5,
           size=9.5, bold=True, color=C['charcoal'], align='c', valign='m', ls=1.15)
    D.pnum(s, 17)

    # ── 18. 상관관계 분석과 모델 학습 ─────────
    s = D.light(p)
    D.head(s, '3차시  ·  교과서 211쪽 [파이썬]', '단계 3 — 상관관계 분석과 모델 학습하기',
           '히트맵으로 난방 부하와 상관이 높은 속성을 확인한 뒤, 선형 회귀 알고리즘으로 모델을 학습시킨다.')
    D.card(s, M, 2.15, 5.95, 3.9, C['paper'], C['line'])
    D.text(s, '히트맵으로 상관관계 확인하기', M + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['난방 부하(Heating_Load)는 전체 높이와 가장 상관이 높고(r=0.89)',
                  '지붕 면적과는 음의 상관관계가 높으며(r=-0.86)',
                  '방향이나 유리 면적 분포와는 거의 상관이 없다'],
              M + 0.3, 2.8, 5.4, 1.15, size=11, sa=8, ls=1.28)
    D.card(s, M + 0.3, 4.1, 5.4, 1.75, C['charcoal'])
    D.text(s, "sns.heatmap(df2.corr(), annot=True,\n            cmap='Greens', fmt='.2f')", M + 0.5, 4.25, 4.9, 0.7,
           size=10, color=C['lime'], font=FN, ls=1.35)
    D.text(s, '난방 부하는 건물의 상대 조밀도 · 표면적 · 지붕 면적 · 전체 높이 속성과 상관이 높다.', M + 0.5, 5.05, 4.9, 0.7, size=9.3, color=C['mutedD'], ls=1.25)
    x2 = M + 6.18
    D.card(s, x2, 2.15, 5.95, 3.9, C['charcoal'])
    D.text(s, '모델 학습하기', x2 + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['lime'], valign='m')
    code = ("from sklearn.linear_model import LinearRegression\n"
            "model = LinearRegression()\n"
            "model.fit(X_train, y_train)\n\n"
            "print(model.score(X_train, y_train))  # 훈련 R2\n"
            "print(model.coef_, model.intercept_)  # 회귀계수 · 절편")
    D.text(s, code, x2 + 0.3, 2.75, 5.4, 2.3, size=10.3, color=C['mutedD'], font=FN, ls=1.4)
    D.text(s, '지붕 면적을 입력하면 난방 부하를 예측하는 단순 선형 회귀식이 완성된다.', x2 + 0.3, 5.25, 5.4, 0.6, size=9.5, color=C['mutedD'], ls=1.25)
    D.pnum(s, 18)

    # ── 19. 단계4 모델 평가 — 단순 선형 회귀 ──
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 211~212쪽 [파이썬]', '단계 4 — 모델 성능 평가하기',
           '생성한 모델에 테스트 데이터를 입력해 성능을 평가한다.')
    D.card(s, M, 2.15, 6.9, 3.35, C['charcoal'])
    code = ("print('R2 score(Test data):', end=' ')\n"
            "print(model.score(X_test, y_test))")
    D.text(s, code, M + 0.32, 2.4, 6.3, 0.7, size=11, color=C['lime'], font=FN, ls=1.4)
    D.card(s, M + 0.32, 3.15, 6.26, 1.9, C['slate'], C['lineD'])
    D.text(s, 'R² score (Test data) = 0.733', M + 0.55, 3.3, 5.8, 0.4, size=17, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, '‘지붕 면적’ 하나만으로 ‘난방 부하’를 예측하는 단순 선형 회귀 모델이 실제 데이터를 0.733 정도 설명할 수 있다는 뜻으로, 성능이 우수한 편이다.',
           M + 0.55, 3.85, 5.8, 1.0, size=10.5, color=C['mutedD'], ls=1.3)
    x2 = M + 7.15
    D.card(s, x2, 2.15, 5.18, 3.35, C['paper'], C['line'])
    D.text(s, '결과 해석 시 주의할 점', x2 + 0.3, 2.35, 4.6, 0.3, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.bullets(s, ['선형 회귀 결괏값은 0~1 사이로 정규화된 수칫값으로 나온다.',
                  '‘난방 부하’를 target으로 예측하므로, 결괏값이 작을수록 에너지 효율이 높다는 의미다.',
                  '지붕 면적 하나만으로는 설명하지 못하는 부분이 있어, 성능을 더 높일 여지가 있다.'],
              x2 + 0.3, 2.78, 4.6, 2.4, size=10.5, sa=9, ls=1.3)
    D.pnum(s, 19)

    # ── 20. 단계4 모델 성능 개선 — 다중 회귀 ──
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 212쪽 [파이썬]', '단계 4 — 모델 성능 개선하기(다중 선형 회귀)',
           '지붕 면적 1개 속성만으로는 부족할 수 있으니, 히트맵에서 상관이 높았던 속성을 추가해 다중 선형 회귀로 성능을 개선해 보자.')
    D.card(s, M, 2.15, 6.9, 3.5, C['charcoal'])
    code = ("X2 = df2.iloc[:,[0,1,3,4]]  # 조밀도·표면적·지붕면적·전체높이\n"
            "y2 = df2.iloc[:,8]          # 난방 부하\n"
            "X_train, X_test, y_train, y_test = train_test_split(\n"
            "    X2, y2, test_size=0.3, random_state=42)\n\n"
            "model2 = LinearRegression()\n"
            "model2.fit(X_train, y_train)\n"
            "print(model2.score(X_test, y_test))")
    D.text(s, code, M + 0.32, 2.4, 6.3, 3.0, size=10, color=C['lime'], font=FN, ls=1.4)
    x2 = M + 7.15
    D.card(s, x2, 2.15, 5.18, 1.5, C['paper'], C['line'])
    D.text(s, '완성된 다중 선형 회귀 모델', x2 + 0.3, 2.32, 4.6, 0.28, size=11, bold=True, color=C['charcoal'], valign='m')
    D.text(s, 'y = -0.774x₁ - 0.353x₂ - 0.409x₃ + 0.353x₄ + 1.007',
           x2 + 0.3, 2.65, 4.6, 0.4, size=10.5, bold=True, font=FN, color=C['limeDeep'])
    D.text(s, '(x₁ 조밀도, x₂ 표면적, x₃ 지붕 면적, x₄ 전체 높이)', x2 + 0.3, 3.05, 4.6, 0.4, size=9, color=C['muted'])
    D.card(s, x2, 3.85, 5.18, 2.2, C['charcoal'])
    D.text(s, '단순 회귀 vs 다중 회귀', x2 + 0.3, 4.0, 4.6, 0.28, size=11, bold=True, color=C['lime'], valign='m')
    for i, (k, v, hl) in enumerate([('단순 선형 회귀 R²', '0.733', False), ('다중 선형 회귀 R²', '0.84', True)]):
        y = 4.4 + i * 0.6
        D.text(s, k, x2 + 0.3, y, 3.0, 0.4, size=10.5, color=C['mutedD'], valign='m')
        D.text(s, v, x2 + 3.5, y, 1.4, 0.4, size=15, bold=True, font=FN,
               color=C['lime'] if hl else C['mutedD'], align='r', valign='m')
    D.text(s, '다중 선형 회귀 모델이 결정계수가 더 높아 예측 정확도가 높다.', x2 + 0.3, 5.55, 4.6, 0.4, size=9.5, color=C['mutedD'], ls=1.2)
    D.pnum(s, 20)

    # ── 21. 단계5 모델 활용 문제 해결 ─────────
    s = D.light(p)
    D.head(s, '4차시  ·  교과서 212~213쪽 [파이썬]', '단계 5 — 모델 활용 문제 해결하기',
           '내가 건축가가 되었다고 가정하고, 에너지 효율이 높아지도록 건물의 구조적 특성을 설계해 모델에 입력해 보자.')
    D.card(s, M, 2.15, 7.1, 3.35, C['paper'], C['line'])
    D.text(s, '새로운 데이터 만들기', M + 0.3, 2.35, 5, 0.3, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['각 속성의 최솟값 · 최댓값을 확인하여 적절한 값을 대입한다.',
                  '난방 · 냉방 부하는 예측 대상이므로 기본값 0으로 둔다.',
                  'new_data.csv로 저장해 불러온 뒤, 기존 데이터와 같은 방식으로 정규화한다.',
                  'model2.predict()로 내가 설계한 건물의 난방 부하를 예측한다.'],
              M + 0.3, 2.78, 6.5, 2.5, size=11, sa=8, ls=1.3)
    x2 = M + 7.4
    D.card(s, x2, 2.15, 5.33, 3.35, C['charcoal'])
    D.text(s, '결과 해석', x2 + 0.3, 2.35, 4.7, 0.3, size=12.5, bold=True, color=C['lime'], valign='m')
    D.bullets(s, ['건물의 표면적과 지붕 면적이 넓을수록, 전체 높이가 낮을수록 난방 부하가 낮게 나타났다.',
                  '즉, 지붕 면적이 넓고 건물 높이가 낮은 집이 에너지 효율이 좋다.',
                  '다중 회귀는 여러 속성이 상호 연결되어 있으므로, 한 속성의 영향력만 독립적으로 해석하는 것은 주의가 필요하다.'],
              x2 + 0.3, 2.75, 4.7, 2.5, size=10.3, color=C['mutedD'], sa=8, ls=1.3)
    D.text(s, '[토의]  “내가 설계한 건물 구조와 친구가 설계한 구조, 모델이 예측한 결과는 어떻게 다를까?”', M, 5.7, CW, 0.4,
           size=11.5, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 21)
