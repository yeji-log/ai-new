# -*- coding: utf-8 -*-
"""Ⅱ단원 슬라이드 12~19 : 01 기계학습과 데이터(후반)"""
import deck as D
from deck import C, F, FN, M, CW, W

ML02 = 'https://yeji-log.github.io/AI_practice/ml-02.html'


def build(p):
    # ── 12. 데이터의 유형 ① 수치형 · 범주형 ────
    s = D.light(p)
    D.head(s, '2차시  ·  01 기계학습과 데이터  ·  교과서 67쪽', '데이터의 유형 ① 속성값에 따른 분류',
           '데이터는 관찰 · 측정하여 수집한 사실이나 값이고, 데이터 속성은 데이터를 구성하는 구체적인 정보 요소다.')
    cw, cy, ch = 5.95, 2.05, 3.1
    # 수치형
    D.card(s, M, cy, cw, ch, C['paper'], C['line'])
    D.text(s, '수치형 데이터', M + 0.34, cy + 0.24, 3.5, 0.4, size=16, bold=True,
           color=C['charcoal'], valign='m')
    D.pill(s, M + cw - 2.35, cy + 0.26, 2.0, 0.34, 'numerical', 9.5, C['white'], C['body'])
    D.text(s, '숫자로 표현되는 데이터', M + 0.34, cy + 0.68, cw - 0.68, 0.3, size=11.5,
           color=C['body'], valign='m')
    sub = [('연속형', '값과 값 사이에 또 다른 값이 존재한다', '시간 · 유연성 측정(cm) · 키 · 몸무게'),
           ('이산형', '값과 값 사이에 다른 값이 없다', '반 인원수 · 팔 굽혀 펴기(횟수)')]
    for i, (t, d, ex) in enumerate(sub):
        y = cy + 1.08 + i * 0.95
        D.card(s, M + 0.34, y, cw - 0.68, 0.85, C['white'], C['line'])
        D.text(s, t, M + 0.58, y + 0.1, 1.3, 0.3, size=12.5, bold=True, color=C['limeDeep'], valign='m')
        D.text(s, d, M + 1.95, y + 0.1, 3.4, 0.3, size=10.5, color=C['body'], valign='m')
        D.text(s, '예)  ' + ex, M + 0.58, y + 0.44, cw - 1.16, 0.3, size=10.5,
               color=C['muted'], valign='m')
    # 범주형
    x2 = M + cw + 0.23
    D.card(s, x2, cy, cw, ch, C['limeTin2'], C['line'])
    D.text(s, '범주형 데이터', x2 + 0.34, cy + 0.24, 3.5, 0.4, size=16, bold=True,
           color=C['charcoal'], valign='m')
    D.pill(s, x2 + cw - 2.35, cy + 0.26, 2.0, 0.34, 'categorical', 9.5, C['lime'], C['ink'])
    D.text(s, '한정된 값 중 하나를 선택하는 데이터', x2 + 0.34, cy + 0.68, cw - 0.68, 0.3,
           size=11.5, color=C['body'], valign='m')
    D.card(s, x2 + 0.34, cy + 1.08, cw - 0.68, 1.8, C['white'], C['line'])
    for i, (t, ex) in enumerate([('성별', '남 / 여'), ('펭귄의 종', '아델리 / 턱끈 / 젠투'),
                                 ('옷 사이즈', 'S / M / L / XL'), ('합격 여부', '합격 / 불합격')]):
        y = cy + 1.24 + i * 0.4
        D.text(s, t, x2 + 0.58, y, 1.8, 0.34, size=11.5, bold=True, color=C['charcoal'], valign='m')
        D.text(s, ex, x2 + 2.5, y, 3.1, 0.34, size=11, color=C['body'], font=FN, valign='m')
    D.card(s, M, 5.4, CW, 1.0, C['charcoal'])
    D.text(s, '학생 건강 체력 평가(PAPS) 데이터로 확인하기', M + 0.4, 5.55, 5.0, 0.34,
           size=12.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '이름 · 성별 → 범주형        팔 굽혀 펴기(횟수) → 이산형        유연성(cm) → 연속형',
           M + 0.4, 5.9, 11.3, 0.34, size=12, color=C['white'], valign='m')
    D.pnum(s, 12)

    # ── 13. 데이터의 유형 ② 정형 · 비정형 ──────
    s = D.light(p)
    D.head(s, '2차시  ·  교과서 68쪽', '데이터의 유형 ② 형식에 따른 분류',
           '같은 붓꽃 데이터라도 표로 정리하면 정형 데이터, 사진으로 남기면 비정형 데이터가 된다.')
    cw, cy, ch = 5.95, 2.05, 3.1
    D.card(s, M, cy, cw, ch, C['paper'], C['line'])
    D.text(s, '정형 데이터', M + 0.34, cy + 0.24, 3.5, 0.4, size=16, bold=True,
           color=C['charcoal'], valign='m')
    D.pill(s, M + cw - 2.35, cy + 0.26, 2.0, 0.34, 'structured', 9.5, C['white'], C['body'])
    D.text(s, '명시적인 속성이 있는 데이터.\n미리 정해진 형식과 구조에 맞게 구성된 데이터.',
           M + 0.34, cy + 0.68, cw - 0.68, 0.6, size=11.5, color=C['body'], ls=1.3)
    # 미니 표
    tx, ty, colw, rowh = M + 0.34, cy + 1.4, 1.3, 0.32
    hdr = ['꽃받침 길이', '꽃받침 너비', '꽃잎 길이', '품종']
    rows = [['5.1', '3.5', '1.4', 'setosa'], ['7.0', '3.2', '4.7', 'versicolor'],
            ['6.3', '3.3', '6.0', 'virginica']]
    for c, h in enumerate(hdr):
        D.rect(s, tx + c * colw, ty, colw, rowh, C['charcoal'], C['slate2'])
        D.text(s, h, tx + c * colw, ty, colw, rowh, size=8.5, bold=True, color=C['white'],
               align='c', valign='m')
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            D.rect(s, tx + c * colw, ty + (r + 1) * rowh, colw, rowh, C['white'], C['line'])
            D.text(s, v, tx + c * colw, ty + (r + 1) * rowh, colw, rowh, size=8.5,
                   color=C['body'], font=FN, align='c', valign='m')
    D.text(s, '행과 열로 정리된 표 형태  —  CSV · 스프레드시트 · 데이터베이스',
           M + 0.34, cy + 2.72, cw - 0.68, 0.3, size=10.5, color=C['muted'], valign='m')
    x2 = M + cw + 0.23
    D.card(s, x2, cy, cw, ch, C['limeTin2'], C['line'])
    D.text(s, '비정형 데이터', x2 + 0.34, cy + 0.24, 3.5, 0.4, size=16, bold=True,
           color=C['charcoal'], valign='m')
    D.pill(s, x2 + cw - 2.35, cy + 0.26, 2.0, 0.34, 'unstructured', 9.5, C['lime'], C['ink'])
    D.text(s, '명시적인 속성이 주어지지 않는 데이터.\n형식과 구조가 복잡하여 정형화되지 않은 데이터.',
           x2 + 0.34, cy + 0.68, cw - 0.68, 0.6, size=11.5, color=C['body'], ls=1.3)
    kinds = [('이미지', '붓꽃 사진'), ('음성', '통화 녹음'), ('텍스트', '뉴스 기사'), ('영상', '유튜브 클립')]
    kw = (cw - 0.68 - 0.36) / 4
    for i, (t, ex) in enumerate(kinds):
        x = x2 + 0.34 + i * (kw + 0.12)
        D.card(s, x, cy + 1.4, kw, 0.96, C['white'], C['line'])
        D.text(s, t, x, cy + 1.55, kw, 0.32, size=12, bold=True, color=C['charcoal'],
               align='c', valign='m')
        D.text(s, ex, x, cy + 1.9, kw, 0.3, size=9.5, color=C['muted'], align='c', valign='m')
    D.text(s, '형식이 정해지지 않아, 컴퓨터가 바로 표로 읽을 수 없다.',
           x2 + 0.34, cy + 2.72, cw - 0.68, 0.3, size=10.5, color=C['muted'], valign='m')
    D.card(s, M, 5.4, CW, 1.0, C['charcoal'])
    D.text(s, '왜 구분할까?', M + 0.4, 5.4, 1.8, 1.0, size=12.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '정형 데이터는 기계학습으로 바로 다룰 수 있지만, 비정형 데이터는 특징을 뽑아내는 과정이 더 필요하다.  이 문제를 잘 푸는 것이 03단원에서 배울 딥러닝이다.',
           M + 2.2, 5.4, 9.5, 1.0, size=12, color=C['white'], valign='m', ls=1.25)
    D.pnum(s, 13)

    # ── 14. 데이터 수집 방법과 고려 사항 ────────
    s = D.light(p)
    D.head(s, '2차시  ·  교과서 69~70쪽', '데이터 수집 방법과 반드시 확인할 것',
           '좋은 모델은 좋은 데이터에서 나온다. 어디서 모으고, 무엇을 확인해야 할까?')
    ways = [('공공 데이터', '국가통계포털(KOSIS) · 공공데이터포털 · 기상자료개방포털 · e-나라지표 등 공공기관이 개방한 데이터',
             'kosis.kr  ·  data.go.kr'),
            ('민간 데이터', '캐글(Kaggle) · AI 허브 · 구글 데이터셋 검색 등 기업과 연구기관이 공개한 데이터셋',
             'kaggle.com  ·  aihub.or.kr'),
            ('직접 수집', '설문 조사 · 센서 측정 · 사진 촬영 · 음성 녹음 등으로 필요한 데이터를 직접 만든다',
             '수행평가에서 사용하는 방법')]
    cw, gy, ch = 3.93, 2.05, 1.72
    for i, (t, d, src) in enumerate(ways):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i == 2 else C['paper'], C['line'])
        D.text(s, t, x + 0.3, gy + 0.2, cw - 0.6, 0.38, size=14.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.3, gy + 0.66, cw - 0.6, 0.66, size=11, color=C['body'], ls=1.25)
        D.text(s, src, x + 0.3, gy + ch - 0.42, cw - 0.6, 0.3, size=9.5, bold=True,
               color=C['limeDeep'], font=FN, valign='m')
    cw2, y2, ch2 = 5.95, 4.05, 2.25
    D.card(s, M, y2, cw2, ch2, C['paper'], C['line'])
    D.text(s, '좋은 데이터의 조건', M + 0.34, y2 + 0.22, 4, 0.36, size=14, bold=True,
           color=C['charcoal'], valign='m')
    D.bullets(s, ['문제 해결에 적합한 속성을 포함하는가',
                  '양이 충분하고 품질이 신뢰할 만한가',
                  '최신 데이터인가',
                  '출처가 분명한가'],
              M + 0.34, y2 + 0.7, cw2 - 0.68, 1.4, size=11.5, sa=7, ls=1.2)
    x2 = M + cw2 + 0.23
    D.card(s, x2, y2, cw2, ch2, C['charcoal'])
    D.text(s, '수집 시 반드시 확인할 것', x2 + 0.34, y2 + 0.22, 4, 0.36, size=14, bold=True,
           color=C['lime'], valign='m')
    for i, (t, d) in enumerate([('편향성', '특정 집단에 치우친 데이터가 아닌가'),
                                ('공정성', '성별 · 인종 등 차별을 만들지 않는가'),
                                ('정당성', '저작권과 개인정보를 침해하지 않는가')]):
        y = y2 + 0.75 + i * 0.47
        D.text(s, t, x2 + 0.34, y, 1.1, 0.36, size=12, bold=True, color=C['lime'], valign='m')
        D.text(s, d, x2 + 1.55, y, 4.1, 0.36, size=11, color=C['mutedD'], valign='m')
    D.text(s, '이 세 가지는 수행평가 보고서의 채점 기준과 직결된다.',
           x2 + 0.34, y2 + ch2 - 0.5, cw2 - 0.68, 0.3, size=10, color=C['dim'], valign='m')
    D.pnum(s, 14)

    # ── 15. 활동 ③ 데이터 수집하기 ─────────────
    s = D.actbg(p)
    D.head(s, 'ACTIVITY 03  ·  교과서 71쪽', '활동 ③ 문제 해결에 필요한 데이터 수집하기',
           '활동 ②에서 정의한 문제를 풀기 위해, 실제로 데이터를 찾아 내려받아 보자.')
    steps = [('1', '포털 접속', '국가통계포털(KOSIS) 또는\n공공데이터포털에 접속한다'),
             ('2', '데이터 검색', '내 문제와 관련 있는 통계 · \n데이터셋을 검색한다'),
             ('3', '내려받기', '[다운로드] 버튼을 눌러\nCSV 파일로 저장한다'),
             ('4', '열어서 확인', '스프레드시트로 열어 속성과\n행 개수를 확인한다')]
    cw, gy, ch = 2.92, 2.15, 1.75
    for i, (n, t, d) in enumerate(steps):
        x = M + i * (cw + 0.15)
        D.card(s, x, gy, cw, ch, C['white'], C['line'])
        D.chip(s, x + 0.28, gy + 0.24, n, 0.4, 13)
        D.text(s, t, x + 0.8, gy + 0.22, cw - 1.05, 0.42, size=13.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.28, gy + 0.8, cw - 0.56, 0.75, size=11, color=C['body'], ls=1.25)
    D.card(s, M, 4.15, 5.95, 2.15, C['white'], C['line'])
    D.text(s, '기록해 볼 것', M + 0.34, 4.35, 3, 0.34, size=13.5, bold=True,
           color=C['limeDeep'], valign='m')
    D.bullets(s, ['어떤 데이터를 수집했는가 — 데이터의 이름과 출처',
                  '어떤 속성으로 이루어져 있는가 — 속성 이름과 자료형',
                  '데이터는 몇 개인가 — 행의 개수',
                  '내 문제를 푸는 데 정말 필요한 속성인가'],
              M + 0.34, 4.78, 5.27, 1.3, size=11.5, sa=6, ls=1.2)
    x2 = M + 6.18
    D.card(s, x2, 4.15, 5.95, 1.82, C['charcoal'])
    D.text(s, '데이터 수집 사이트', x2 + 0.34, 4.35, 3, 0.34, size=13.5, bold=True,
           color=C['lime'], valign='m')
    sites = [('국가통계포털 KOSIS', 'kosis.kr'), ('공공데이터포털', 'www.data.go.kr'),
             ('캐글 Kaggle', 'www.kaggle.com'), ('AI 허브', 'www.aihub.or.kr')]
    for i, (t, u) in enumerate(sites):
        y = 4.72 + i * 0.32
        D.text(s, '·  ' + t, x2 + 0.34, y, 2.9, 0.32, size=11, color=C['white'], valign='m')
        D.text(s, u, x2 + 3.3, y, 2.3, 0.32, size=10, color=C['lime'], font=FN, valign='m')
    D.link_btn(s, x2 + 0.34, 6.05, 2.6, 'KOSIS 열기', 'https://kosis.kr/index/index.do')
    D.link_btn(s, x2 + 3.1, 6.05, 2.6, '캐글 열기', 'https://www.kaggle.com/')
    D.pnum(s, 15)

    # ── 16. 데이터 탐색 ────────────────────────
    s = D.light(p)
    D.head(s, '3차시  ·  교과서 72~75쪽', '데이터 탐색 — 모델을 만들기 전에 먼저 들여다보기',
           '수집한 데이터를 바로 학습시키지 않는다. 살펴보고 → 다듬고 → 골라내는 세 단계를 거친다.')
    phases = [('1', '데이터 살펴보기', '속성 · 개수 · 통계 정보 확인'),
              ('2', '데이터 전처리', '결측치 · 이상치 · 정규화'),
              ('3', '핵심 속성 추출', '모델에 쓸 속성 선택')]
    pw = 3.93
    for i, (n, t, d) in enumerate(phases):
        x = M + i * (pw + 0.17)
        cur = (i == 0)
        D.card(s, x, 2.05, pw, 0.72, C['lime'] if cur else C['paper'], None if cur else C['line'])
        D.chip(s, x + 0.24, 2.21, n, 0.4, 13, C['ink'] if cur else C['lime'],
               C['lime'] if cur else C['ink'])
        D.text(s, t, x + 0.78, 2.14, 2.2, 0.32, size=12.5, bold=True,
               color=C['ink'] if cur else C['charcoal'], valign='m')
        D.text(s, d, x + 0.78, 2.44, pw - 1.0, 0.26, size=9.5,
               color=C['olive'] if cur else C['muted'], valign='m')
    charts = [('막대그래프', 'countplot', '범주별 데이터 개수를 비교한다',
               '종별 데이터가 고르게 있는지 확인'),
              ('산점도', 'scatter plot', '두 속성의 관계와 흩어진 정도를 본다',
               '두 속성이 얼마나 상관 있는지 확인'),
              ('상자그림', 'box plot', '사분위수로 분포를 보고 이상치를 찾는다',
               '정상 범위를 벗어난 값 찾아내기'),
              ('히트맵', 'heatmap', '속성 간 상관계수를 색으로 표현한다',
               '핵심 속성을 고를 때 근거로 사용')]
    cw, gy, ch = 2.92, 3.0, 2.35
    for i, (t, en, d, use) in enumerate(charts):
        x = M + i * (cw + 0.15)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i % 2 else C['paper'], C['line'])
        D.text(s, t, x + 0.28, gy + 0.2, cw - 0.56, 0.38, size=14, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, en, x + 0.28, gy + 0.6, cw - 0.56, 0.28, size=9.5, color=C['muted'],
               font=FN, valign='m')
        D.text(s, d, x + 0.28, gy + 0.98, cw - 0.56, 0.65, size=11, color=C['body'], ls=1.25)
        D.card(s, x + 0.28, gy + ch - 0.72, cw - 0.56, 0.55, C['white'], C['line'])
        D.text(s, use, x + 0.4, gy + ch - 0.72, cw - 0.8, 0.55, size=9.5,
               color=C['limeDeep'], valign='m', ls=1.15)
    D.text(s, '[발문]  “데이터를 그림으로 그려 보면 표로 볼 때와 무엇이 달라 보일까요?”',
           M, 5.6, 8.5, 0.4, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.text(s, '기계학습에서는 이 과정을 탐색적 데이터 분석(EDA)이라고 부른다.',
           M, 6.05, CW, 0.35, size=10.5, color=C['muted'], valign='m')
    D.pnum(s, 16)

    # ── 17. 데이터 전처리 ──────────────────────
    s = D.light(p)
    D.head(s, '3차시  ·  교과서 74~76쪽', '데이터 전처리 — 결측치 · 이상치 · 정규화',
           '빠진 값, 튀는 값, 단위가 다른 값. 이 세 가지를 정리해야 모델이 제대로 배운다.')
    items = [('NA', '결측치', 'missing value', '데이터에 값이 없는 것. NA 또는 NaN으로 표시된다.',
              ['특정값 · 평균값 · 앞뒤 값으로 채우기', '결측치가 있는 행을 삭제하기']),
             ('!', '이상치', 'outlier', '잘못 입력되었거나 정상 범위에서 크게 벗어난 값.',
              ['산점도 · 상자그림으로 확인한다', '제거하거나 다른 값으로 대치한다'])]
    cw, cy, ch = 5.95, 2.05, 2.35
    for i, (icon, t, en, d, hows) in enumerate(items):
        x = M + i * (cw + 0.23)
        D.card(s, x, cy, cw, ch, C['paper'], C['line'])
        D.card(s, x + 0.32, cy + 0.24, 0.52, 0.52, C['charcoal'], None, 0.12)
        D.text(s, icon, x + 0.32, cy + 0.24, 0.52, 0.52, size=13, bold=True, color=C['lime'],
               font=FN, align='c', valign='m')
        D.text(s, t, x + 1.0, cy + 0.24, 2.0, 0.3, size=15, bold=True, color=C['charcoal'], valign='m')
        D.text(s, en, x + 1.0, cy + 0.53, 2.6, 0.24, size=9.5, color=C['muted'], font=FN, valign='m')
        D.text(s, d, x + 0.32, cy + 0.9, cw - 0.64, 0.4, size=11.5, color=C['body'], ls=1.25)
        D.bullets(s, hows, x + 0.32, cy + 1.36, cw - 0.64, 0.8, size=11, sa=5, ls=1.2)
    D.card(s, M, 4.6, CW, 1.05, C['limeTin2'], C['line'])
    D.text(s, '정규화', M + 0.36, 4.6, 1.2, 1.05, size=14, bold=True, color=C['charcoal'], valign='m')
    D.text(s, '변수마다 단위와 범위가 다르면 숫자가 큰 변수만 과도하게 중요하게 취급된다.\n최대-최소 정규화 —  최솟값과 최댓값 사이의 범위를 0과 1 사이로 맞춘다.  (MinMaxScaler)',
           M + 1.75, 4.6, 9.95, 1.05, size=11.5, color=C['body'], valign='m', ls=1.35)
    codes = [('df.isnull().sum()', '결측치 개수 확인'),
             ('df.dropna(axis=0)', '결측치가 있는 행 삭제'),
             ('MinMaxScaler()', '0~1 범위로 정규화')]
    cwc = 3.93
    for i, (code, d) in enumerate(codes):
        x = M + i * (cwc + 0.17)
        D.card(s, x, 5.85, cwc, 0.62, C['charcoal'])
        D.text(s, code, x + 0.28, 5.85, cwc - 0.56, 0.3, size=11, bold=True, color=C['lime'],
               font=FN, valign='b')
        D.text(s, d, x + 0.28, 6.15, cwc - 0.56, 0.28, size=9.5, color=C['mutedD'], valign='m')
    D.pnum(s, 17)

    # ── 18. 핵심 속성 추출 ─────────────────────
    s = D.light(p)
    D.head(s, '3차시  ·  교과서 77~78쪽', '핵심 속성 추출 — 무엇을 학습시킬지 고르기',
           '모델의 학습과 예측 성능에 중요한 영향을 미치는 속성을 핵심 속성이라고 한다.')
    phases = [('1', '데이터 살펴보기', '속성 · 개수 · 통계 정보 확인'),
              ('2', '데이터 전처리', '결측치 · 이상치 · 정규화'),
              ('3', '핵심 속성 추출', '모델에 쓸 속성 선택')]
    pw = 3.93
    for i, (n, t, d) in enumerate(phases):
        x = M + i * (pw + 0.17)
        cur = (i == 2)
        D.card(s, x, 2.05, pw, 0.72, C['lime'] if cur else C['paper'], None if cur else C['line'])
        D.chip(s, x + 0.24, 2.21, n, 0.4, 13, C['ink'] if cur else C['lime'],
               C['lime'] if cur else C['ink'])
        D.text(s, t, x + 0.78, 2.14, 2.2, 0.32, size=12.5, bold=True,
               color=C['ink'] if cur else C['charcoal'], valign='m')
        D.text(s, d, x + 0.78, 2.44, pw - 1.0, 0.26, size=9.5,
               color=C['olive'] if cur else C['muted'], valign='m')
    D.card(s, M, 3.0, 6.55, 2.6, C['paper'], C['line'])
    D.text(s, '핵심 속성을 추출하는 방법', M + 0.34, 3.22, 4, 0.36, size=14, bold=True,
           color=C['charcoal'], valign='m')
    D.bullets(s, ['불필요한 속성 제거 — 이름 · 학번 · 주민등록번호 등',
                  '공정성에 문제가 되는 속성 검토 — 성별 · 인종 등',
                  '중복되는 속성이 없는지 분석',
                  '각 속성의 중요도를 판별 — 상관계수 · 히트맵 활용',
                  '더 필요한 속성은 없는지 검토하여 추가'],
              M + 0.34, 3.7, 5.87, 1.75, size=11.5, sa=7, ls=1.2)
    x2 = M + 6.78
    D.card(s, x2, 3.0, 5.35, 2.6, C['charcoal'])
    D.text(s, '펭귄 데이터로 생각해 보기', x2 + 0.34, 3.22, 4, 0.36, size=14, bold=True,
           color=C['lime'], valign='m')
    rows = [('부리 길이 · 부리 깊이 · 날개 길이', '핵심 속성', True),
            ('체질량', '예측할 값(타깃)', True),
            ('개체 번호 · 관측 일시', '불필요한 속성', False)]
    for i, (t, tag, keep) in enumerate(rows):
        y = 3.75 + i * 0.52
        D.card(s, x2 + 0.34, y, 4.67, 0.44, C['slate'], C['lineD'])
        D.text(s, t, x2 + 0.55, y, 3.1, 0.44, size=10.5, color=C['white'], valign='m')
        D.text(s, tag, x2 + 3.55, y, 1.3, 0.44, size=9.5, bold=True,
               color=C['lime'] if keep else C['muted'], align='r', valign='m')
    D.text(s, '히트맵의 상관계수를 근거로 고른다.  체질량과 상관이 높은 속성이 핵심 속성이다.',
           x2 + 0.34, 5.32, 4.67, 0.3, size=10, color=C['dim'], valign='m')
    D.card(s, M, 5.8, 8.1, 0.68, C['limeTin2'], C['line'])
    D.text(s, '핵심 속성  ·  데이터 분포 · 상관관계 · 중요도를 분석하여 추출한다.',
           M + 0.36, 5.8, 7.4, 0.68, size=12, bold=True, color=C['charcoal'], valign='m')
    D.link_btn(s, 8.95, 5.82, 3.78, '핵심 속성 추출 실습', ML02)
    D.pnum(s, 18)

    # ── 19. 실습 : 판다스로 펭귄 데이터 탐색 ────
    s = D.actbg(p)
    D.head(s, 'LAB  ·  교과서 78~83쪽', '실습 — 판다스로 펭귄 데이터 탐색하기',
           '남극 펭귄 데이터(penguins_size.csv)로 살펴보기 → 전처리 → 핵심 속성 추출을 직접 해 보자.')
    labs = [('①', '데이터 불러오기',
             "import pandas as pd\ndf = pd.read_csv('penguins_size.csv')\ndf.head()"),
            ('②', '속성 · 통계 확인',
             "df.info()        # 속성과 자료형\ndf.describe()    # 평균 · 최솟값 · 최댓값\ndf['species'].unique()"),
            ('③', '시각화로 살펴보기',
             "import seaborn as sns\nsns.countplot(x=df['species'])\nsns.boxplot(data=df, x='culmen_length_mm')"),
            ('④', '전처리하기',
             "df.isnull().sum()       # 결측치 개수\ndf = df.dropna(axis=0)  # 결측치 행 삭제\ndf.shape")]
    cw, gy, ch = 5.95, 2.08, 1.6
    for i, (n, t, code) in enumerate(labs):
        x = M + (i % 2) * (cw + 0.23)
        y = gy + (i // 2) * (ch + 0.16)
        D.card(s, x, y, cw, ch, C['white'], C['line'])
        D.text(s, n, x + 0.3, y + 0.16, 0.4, 0.34, size=14, bold=True, color=C['limeMid'],
               font=FN, valign='m')
        D.text(s, t, x + 0.75, y + 0.16, cw - 1.05, 0.34, size=13.5, bold=True,
               color=C['charcoal'], valign='m')
        D.card(s, x + 0.3, y + 0.54, cw - 0.6, 0.92, C['charcoal'])
        D.text(s, code, x + 0.48, y + 0.54, cw - 0.96, 0.92, size=9, color=C['lime'],
               font=FN, valign='m', ls=1.35)
    D.card(s, M, 5.6, 7.8, 0.78, C['white'], C['line'])
    D.text(s, '데이터', M + 0.34, 5.6, 0.9, 0.78, size=11, bold=True, color=C['limeDeep'], valign='m')
    D.text(s, 'penguins_size.csv (캐글 남극 펭귄 데이터)       도구  ·  구글 코랩 / 주피터 노트북',
           M + 1.35, 5.6, 6.3, 0.78, size=10.5, color=C['body'], valign='m')
    D.link_btn(s, 8.62, 5.66, 3.5, '캐글에서 펭귄 데이터 받기',
               'https://www.kaggle.com/datasets/parulpandey/palmer-archipelago-antarctica-penguin-data')
    D.pnum(s, 19)
