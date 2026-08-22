# -*- coding: utf-8 -*-
"""Ⅱ단원 슬라이드 30~37 : 02 기계학습 알고리즘(후반) — 회귀 · 분류 · 군집"""
import deck as D
from deck import C, F, FN, M, CW, W

LINREG = 'https://yeji-log.github.io/AI_practice/LinearRegression.html'
MLCLS = 'https://yeji-log.github.io/AI_practice/ml-classification.html'
MLCLU = 'https://yeji-log.github.io/AI_practice/ml-cluster.html'


def build(p):
    # ── 30. 회귀 ① 선형 회귀 모델 ──────────────
    s = D.light(p)
    D.head(s, '6차시  ·  02 기계학습 알고리즘  ·  교과서 96쪽', '회귀 ① 선형 회귀 모델',
           '지도학습에서 연속적인 수치를 예측하는 모델. 정답이 있는 데이터로 값을 예측한다.')
    cw, cy, ch = 5.95, 2.05, 1.72
    kinds = [('단순 선형 회귀', '1개의 독립 변수로 종속 변수를 예측',
              '허리둘레 = 2.8324 × 목둘레 − 24.7212', C['paper']),
             ('다중 선형 회귀', '2개 이상의 독립 변수로 종속 변수를 예측',
              '허리둘레 = a₁ × 목둘레 + a₂ × 체중 + b', C['limeTin2'])]
    for i, (t, d, eq, fill) in enumerate(kinds):
        x = M + i * (cw + 0.23)
        D.card(s, x, cy, cw, ch, fill, C['line'])
        D.text(s, t, x + 0.34, cy + 0.2, cw - 0.68, 0.38, size=15, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.34, cy + 0.6, cw - 0.68, 0.3, size=11, color=C['body'], valign='m')
        D.card(s, x + 0.34, cy + 0.96, cw - 0.68, 0.55, C['charcoal'])
        D.text(s, eq, x + 0.34, cy + 0.96, cw - 0.68, 0.55, size=11.5, bold=True,
               color=C['lime'], font=FN, align='c', valign='m')
    D.card(s, M, 4.05, CW, 0.62, C['lime'])
    D.text(s, 'y = a₁x₁ + a₂x₂ + … + b', M, 4.05, CW, 0.62, size=17, bold=True,
           color=C['ink'], font=FN, align='c', valign='m')
    terms = [('독립 변수  x', '예측에 사용하는 입력 변수', '목둘레 · 체중'),
             ('종속 변수  y', '예측하려는 결과 변수', '허리둘레'),
             ('회귀계수  a', '독립 변수 변화에 따른 y의 평균 변화량', '절댓값이 클수록 영향력이 큼'),
             ('절편  b', '독립 변수가 모두 0일 때 y의 예측값', '직선이 y축과 만나는 점')]
    tw = 2.92
    for i, (t, d, ex) in enumerate(terms):
        x = M + i * (tw + 0.15)
        D.card(s, x, 4.87, tw, 1.28, C['paper'], C['line'])
        D.text(s, t, x + 0.26, 5.02, tw - 0.52, 0.32, size=12.5, bold=True,
               color=C['limeDeep'], font=FN, valign='m')
        D.text(s, d, x + 0.26, 5.38, tw - 0.52, 0.45, size=10, color=C['body'], ls=1.25)
        D.text(s, ex, x + 0.26, 5.83, tw - 0.52, 0.26, size=9.5, color=C['muted'], valign='m')
    D.text(s, '최적의 회귀 모델 = 예측을 가장 잘하는 회귀계수와 절편을 찾는 것',
           M, 6.3, 7.8, 0.36, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.link_btn(s, 8.95, 6.22, 3.78, '선형 회귀 실습', LINREG)
    D.pnum(s, 30)

    # ── 31. 회귀 ② 오차 함수 ───────────────────
    s = D.light(p)
    D.head(s, '6차시  ·  교과서 97쪽', '회귀 ② 성능 평가 — 오차 함수',
           '오차 = 실젯값 − 예측값. 실젯값과 예측값의 차이를 구하는 함수를 오차 함수(손실함수 · 비용 함수)라고 한다.')
    # 왼쪽 : 실젯값 · 예측값 · 오차 그림
    D.card(s, M, 2.1, 5.35, 3.3, C['paper'], C['line'])
    D.text(s, '실젯값 · 예측값 · 오차', M + 0.32, 2.3, 4, 0.34, size=13.5, bold=True,
           color=C['charcoal'], valign='m')
    ox, oy, ow, oh = M + 0.55, 2.78, 4.5, 2.1
    D.conn(s, ox, oy + oh, ox + ow, oy + oh, C['slate2'], 1.2)          # x축
    D.conn(s, ox, oy, ox, oy + oh, C['slate2'], 1.2)                     # y축
    D.conn(s, ox + 0.15, oy + oh - 0.25, ox + ow - 0.2, oy + 0.15, C['limeMid'], 2.0)
    pts = [(0.55, 0.30), (1.35, 0.95), (2.10, 0.90), (2.85, 1.45), (3.60, 1.55)]
    for i, (dx, dy) in enumerate(pts):
        px, py = ox + 0.35 + dx, oy + oh - 0.3 - dy
        line_y = oy + oh - 0.25 - (dx + 0.2) * ((oh - 0.4) / (ow - 0.35))
        D.conn(s, px, py, px, line_y, C['amber'], 1.0, dash=True)
        D.oval(s, px, py, 0.065, '', C['amber'], C['amber'])
    D.text(s, '회귀 모델', ox + ow - 1.5, oy + 0.02, 1.4, 0.26, size=9.5, bold=True,
           color=C['limeDeep'], align='r', valign='m')
    D.text(s, '실젯값', ox + 0.9, oy + oh - 0.28, 0.9, 0.26, size=9.5, bold=True,
           color=C['amber'], valign='m')
    D.text(s, '점선 = 오차', ox + 2.6, oy + oh - 0.28, 1.5, 0.26, size=9.5, color=C['muted'], valign='m')
    # 오른쪽 : 세 오차 함수
    x2 = M + 5.58
    fns = [('MSE', 'mean squared error', '평균제곱오차', 'MSE = (1/n) Σ (y − ŷ)²',
            '차이를 제곱하여 평균 낸 값 — 큰 오차에 더 큰 벌점'),
           ('MAE', 'mean absolute error', '평균절대오차', 'MAE = (1/n) Σ | y − ŷ |',
            '차이의 절댓값을 평균 낸 값 — 해석이 직관적'),
           ('RMSE', 'root mean squared error', '평균제곱근오차', 'RMSE = √MSE',
            'MSE에 제곱근을 씌운 값 — 원래 단위로 해석 가능')]
    for i, (abbr, en, ko, eq, d) in enumerate(fns):
        y = 2.1 + i * 1.13
        D.card(s, x2, y, 6.55, 1.02, C['limeTin2'] if i == 0 else C['paper'], C['line'])
        D.text(s, abbr, x2 + 0.28, y + 0.12, 1.1, 0.36, size=15, bold=True,
               color=C['charcoal'], font=FN, valign='m')
        D.text(s, ko, x2 + 1.45, y + 0.14, 1.6, 0.32, size=11.5, bold=True,
               color=C['limeDeep'], valign='m')
        D.text(s, en, x2 + 3.1, y + 0.16, 3.2, 0.28, size=9, color=C['muted'],
               font=FN, align='r', valign='m')
        D.card(s, x2 + 0.28, y + 0.52, 2.75, 0.36, C['charcoal'])
        D.text(s, eq, x2 + 0.28, y + 0.52, 2.75, 0.36, size=10, bold=True, color=C['lime'],
               font=FN, align='c', valign='m')
        D.text(s, d, x2 + 3.15, y + 0.52, 3.15, 0.36, size=9.5, color=C['body'], valign='m')
    D.card(s, M, 5.6, CW, 0.85, C['charcoal'])
    D.text(s, '기호 읽기', M + 0.36, 5.6, 1.2, 0.85, size=11.5, bold=True, color=C['lime'], valign='m')
    D.text(s, 'y = 실젯값,   ŷ = 예측값,   n = 데이터의 개수,   Σ = 모든 데이터에 대해 더하기       →   (y − ŷ) 는 곧 「실젯값 − 예측값」',
           M + 1.7, 5.6, 10.0, 0.85, size=11.5, color=C['white'], valign='m')
    D.text(s, '오차 함수의 값이 작을수록 회귀 모델의 성능이 우수하다.', M, 6.55, CW, 0.32,
           size=11.5, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 31)

    # ── 32. 회귀 ③ 결정계수 R² ─────────────────
    s = D.light(p)
    D.head(s, '6차시  ·  교과서 98쪽', '회귀 ③ 결정계수(R²) — 모델이 데이터를 얼마나 잘 설명하는가',
           '값의 범위는 0~1. 1에 가까울수록 선형 회귀 모델이 데이터를 매우 잘 설명한다는 뜻이다.')
    D.card(s, M, 2.05, CW, 0.62, C['lime'])
    D.text(s, 'R² = Σ(ŷ − ȳ)² / Σ(y − ȳ)²      =      SSR / SST', M, 2.05, CW, 0.62,
           size=16, bold=True, color=C['ink'], font=FN, align='c', valign='m')
    # 두 산점도 비교
    cw2 = 5.95
    for i, (ttl, d, spread, fill) in enumerate([
            ('R² = 0.2  —  설명력이 낮은 모델', '점들이 직선에서 멀리 흩어져 있다  →  오차가 크다', 0.5, C['paper']),
            ('R² = 0.9  —  설명력이 높은 모델', '점들이 직선 가까이 모여 있다  →  오차가 작다', 0.11, C['limeTin2'])]):
        x = M + i * (cw2 + 0.23)
        D.card(s, x, 2.85, cw2, 2.5, fill, C['line'])
        D.text(s, ttl, x + 0.32, 3.02, cw2 - 0.64, 0.34, size=13.5, bold=True,
               color=C['charcoal'], valign='m')
        gx, gy2, gw, gh = x + 0.9, 3.5, 4.15, 1.35
        D.conn(s, gx, gy2 + gh, gx + gw, gy2 + gh, C['slate2'], 1.0)
        D.conn(s, gx, gy2, gx, gy2 + gh, C['slate2'], 1.0)
        D.conn(s, gx + 0.15, gy2 + gh - 0.14, gx + gw - 0.15, gy2 + 0.14, C['limeMid'], 2.0)
        offs = [0.85, -0.7, 0.45, -1.0, 0.75, -0.35, 0.15, -0.8]
        for j, o in enumerate(offs):
            t = (j + 0.5) / len(offs)
            px = gx + 0.15 + t * (gw - 0.3)
            py = gy2 + gh - 0.14 - t * (gh - 0.28) + o * spread
            py = min(max(py, gy2 + 0.06), gy2 + gh - 0.06)
            D.oval(s, px, py, 0.07, '', C['amber'], C['amber'])
        D.text(s, d, x + 0.32, 5.0, cw2 - 0.64, 0.3, size=10.5, color=C['body'], valign='m')
    # 해석 표
    D.text(s, '결정계수 해석하기', M, 5.5, 4, 0.3, size=12.5, bold=True,
           color=C['limeDeep'], valign='m')
    grades = [('0.0 ~ 0.3', '약한 설명력'), ('0.3 ~ 0.5', '어느 정도 설명'),
              ('0.5 ~ 0.7', '설명력 있음'), ('0.7 이상', '설명력 높음')]
    gw2 = 2.92
    for i, (rng, lbl) in enumerate(grades):
        x = M + i * (gw2 + 0.15)
        D.card(s, x, 5.86, gw2, 0.62, C['paper'] if i < 3 else C['lime'],
               C['line'] if i < 3 else None)
        D.text(s, rng, x + 0.24, 5.86, 1.3, 0.62, size=11.5, bold=True,
               color=C['charcoal'], font=FN, valign='m')
        D.text(s, lbl, x + 1.55, 5.86, gw2 - 1.8, 0.62, size=11,
               color=C['ink'] if i == 3 else C['body'], valign='m')
    D.text(s, '예)  R² = 0.681  →  이 모델은 데이터의 약 68.1%를 설명한다고 해석한다.',
           M, 6.58, CW, 0.3, size=11, bold=True, color=C['charcoal'], valign='m')
    D.pnum(s, 32)

    # ── 33. 회귀 ④ 결정계수 계산 원리 ──────────
    s = D.light(p)
    D.head(s, '6차시  ·  교과서 98쪽', '회귀 ④ 결정계수(R²) — 어떻게 계산할까?',
           '한 점에서 세 개의 거리를 재면 된다. 실젯값 · 회귀 직선 위의 값 · y의 평균, 이 셋의 관계가 전부다.')
    # ── 왼쪽 : 분해 그림 ──
    D.card(s, M, 2.05, 6.55, 4.15, C['white'], C['line'])
    gx, gy, gw, gh = M + 0.78, 2.4, 5.25, 3.3
    D.conn(s, gx, gy, gx, gy + gh, C['slate2'], 1.1)                 # y축
    D.conn(s, gx, gy + gh, gx + gw, gy + gh, C['slate2'], 1.1)       # x축
    # 회귀 직선
    lx1, ly1, lx2, ly2 = gx + 0.25, gy + gh - 0.35, gx + gw - 0.35, gy + 0.3
    D.conn(s, lx1, ly1, lx2, ly2, C['charcoal'], 2.0)
    D.text(s, '회귀 직선', lx2 - 1.35, ly2 - 0.32, 1.35, 0.28, size=10.5, bold=True,
           color=C['charcoal'], align='r', valign='m')
    # y의 평균선
    ybar = 4.72
    D.conn(s, gx, ybar, gx + gw - 0.55, ybar, C['muted'], 1.0, dash=True)
    D.text(s, 'ȳ', gx - 0.42, ybar - 0.14, 0.34, 0.28, size=11, bold=True,
           color=C['muted'], font=FN, align='c', valign='m')
    # 한 점에서의 세 값
    px = gx + 2.42
    yhat = ly1 + (px - lx1) * (ly2 - ly1) / (lx2 - lx1)
    yact = yhat - 0.62
    for x0, y0, y1, col, tag in [
            (px,       yact, yhat, C['amber'],   '①'),
            (px,       yhat, ybar, C['limeMid'], '②'),
            (px - 0.6, yact, ybar, C['slate2'],  '③')]:
        D.conn(s, x0, y0, x0, y1, col, 3.4)
        D.text(s, tag, x0 - 0.36, (y0 + y1) / 2 - 0.14, 0.3, 0.28, size=11, bold=True,
               color=col, font=FN, align='c', valign='m')
    for y0, lbl in [(yact, '[1] 실제 y값'), (yhat, '[2] 회귀 직선 위의 값 ŷ'), (ybar, '[3] y의 평균 ȳ')]:
        D.oval(s, px, y0, 0.075, '', C['ink'], C['ink'])
        D.text(s, lbl, px + 0.2, y0 - 0.15, 2.5, 0.3, size=10, bold=True,
               color=C['charcoal'], valign='m')
    # ── 오른쪽 : 세 변동량 ──
    x2 = M + 6.78
    parts = [('① SSE', 'Σ (y − ŷ)²', '실젯값과 예측값의 차이  —  x로 설명할 수 없는 부분(오차)', C['amber']),
             ('② SSR', 'Σ (ŷ − ȳ)²', '예측값과 평균의 차이  —  x로 설명할 수 있는 부분', C['limeMid']),
             ('③ SST', 'Σ (y − ȳ)²', '실젯값과 평균의 차이  —  전체 변동량', C['slate2'])]
    for i, (t, eq, d, col) in enumerate(parts):
        y = 2.05 + i * 1.07
        D.card(s, x2, y, 5.35, 0.95, C['paper'], C['line'])
        D.text(s, t, x2 + 0.3, y + 0.12, 1.1, 0.34, size=13, bold=True, color=col,
               font=FN, valign='m')
        D.text(s, eq, x2 + 1.65, y + 0.12, 2.0, 0.34, size=12.5, bold=True,
               color=C['charcoal'], font=FN, valign='m')
        D.text(s, d, x2 + 0.3, y + 0.52, 4.75, 0.34, size=10, color=C['body'], valign='m')
    D.card(s, x2, 5.22, 5.35, 0.98, C['charcoal'])
    D.text(s, 'SST = SSR + SSE', x2 + 0.3, 5.3, 2.3, 0.32, size=13, bold=True,
           color=C['lime'], font=FN, valign='m')
    D.text(s, 'R² = SSR / SST', x2 + 3.0, 5.3, 2.05, 0.32, size=13, bold=True,
           color=C['lime'], font=FN, valign='m')
    D.text(s, 'R² = 1  →  오차가 0. 모든 점이 회귀 직선 위에 있다.\nR² = 0  →  SSR = 0. 지금의 x는 y 예측에 도움이 안 된다.',
           x2 + 0.3, 5.66, 4.75, 0.48, size=8.5, color=C['mutedD'], ls=1.35)
    D.text(s, '※  결정계수는 전체 변동(SST) 중에서 모델이 설명해 낸 변동(SSR)의 비율이다.',
           M, 6.35, CW, 0.34, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 33)

    # ── 34. 분류 알고리즘 세 가지 ──────────────
    s = D.light(p)
    D.head(s, '7차시  ·  교과서 106~112쪽', '분류 알고리즘 세 가지',
           '분류는 입력 데이터를 미리 정의된 여러 클래스 중 하나로 할당하는 것이다.')
    algs = [('결정트리', 'decision tree',
             ['트리 구조로 데이터를 분할한다', '각 분기마다 분할 기준(질문)을 만든다', '분할 기준 — 지니 계수 등', '결과를 눈으로 해석하기 쉽다']),
            ('로지스틱 회귀', 'logistic regression',
             ['확률을 계산해 범주를 판단한다', '0.5를 기준값으로 분류한다', '이름은 회귀지만 분류 알고리즘', '스팸 판별 등에 널리 사용']),
            ('최근접 이웃 kNN', 'k-nearest neighbors',
             ['새 데이터에서 가까운 k개를 확인한다', '이웃의 다수 범주로 분류한다', 'k 값에 따라 결과가 달라진다', '분류 · 회귀 모두 사용 가능'])]
    cw, gy, ch = 3.93, 2.1, 2.7
    for i, (t, en, its) in enumerate(algs):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i == 1 else C['paper'], C['line'])
        D.text(s, t, x + 0.3, gy + 0.2, cw - 0.6, 0.4, size=16, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, en, x + 0.3, gy + 0.62, cw - 0.6, 0.28, size=9.5, color=C['muted'],
               font=FN, valign='m')
        D.bullets(s, its, x + 0.3, gy + 1.0, cw - 0.6, 1.5, size=11, sa=6, ls=1.2)
    D.card(s, M, 5.0, 8.1, 1.42, C['charcoal'])
    D.text(s, '펭귄 종 분류 예', M + 0.36, 5.2, 3, 0.34, size=13, bold=True, color=C['lime'], valign='m')
    D.text(s, '부리 길이 · 부리 깊이 · 날개 길이 등 특징값으로 아델리 / 턱끈 / 젠투 펭귄을 분류한다.\n여러 결정트리를 합친 랜덤 포레스트로 성능을 더 높일 수도 있다.',
           M + 0.36, 5.58, 7.4, 0.7, size=11.5, color=C['white'], ls=1.35)
    D.link_btn(s, 8.95, 5.15, 3.78, '분류 알고리즘 실습', MLCLS)
    D.text(s, '분류  ·  입력 데이터를 미리 정의된 여러 클래스 중 하나로 할당하는 것',
           8.95, 5.95, 3.78, 0.4, size=9.5, color=C['muted'], align='c', valign='m', ls=1.2)
    D.pnum(s, 34)

    # ── 35. 분류 성능 평가 — 혼동 행렬 ─────────
    s = D.light(p)
    D.head(s, '7차시  ·  교과서 113~115쪽', '분류 성능 평가 — 혼동 행렬',
           '모델이 전체 데이터 중에서 어떤 레이블을 얼마나 맞히고 틀렸는지 표시한 행렬이다.')
    # 혼동 행렬
    D.card(s, M, 2.1, 5.05, 3.05, C['paper'], C['line'])
    D.text(s, '혼동 행렬  (confusion matrix)', M + 0.3, 2.28, 4, 0.34, size=13, bold=True,
           color=C['charcoal'], valign='m')
    cell = 0.98
    cx, cyy = M + 1.95, 3.02
    D.text(s, '예측값', cx, 2.62, cell * 2, 0.26, size=10.5, bold=True, color=C['limeDeep'],
           align='c', valign='m')
    D.text(s, '실젯값', M + 0.3, cyy, 0.6, cell * 2, size=10.5, bold=True, color=C['limeDeep'],
           align='c', valign='m')
    for j, lbl in enumerate(['Yes(1)', 'No(0)']):
        D.text(s, lbl, cx + j * cell, 2.88, cell, 0.24, size=9, color=C['muted'],
               font=FN, align='c', valign='m')
        D.text(s, lbl, M + 0.98, cyy + (j + 0.5) * cell - 0.12, 0.75, 0.24, size=9,
               color=C['muted'], font=FN, align='r', valign='m')
    mat = [('TP', '참 긍정', True), ('FN', '거짓 부정', False),
           ('FP', '거짓 긍정', False), ('TN', '참 부정', True)]
    for i, (abbr, ko, good) in enumerate(mat):
        r, c = divmod(i, 2)
        x, y = cx + c * cell, cyy + r * cell
        D.rect(s, x, y, cell, cell, C['lime'] if good else C['white'], C['slate2'])
        D.text(s, abbr, x, y + 0.18, cell, 0.4, size=15, bold=True,
               color=C['ink'] if good else C['charcoal'], font=FN, align='c', valign='m')
        D.text(s, ko, x, y + 0.6, cell, 0.28, size=9.5, color=C['olive'] if good else C['muted'],
               align='c', valign='m')
    # 지표
    x2 = M + 5.28
    metrics = [('정확도', 'accuracy', '전체 데이터 중 예측값과 실젯값이 같은 데이터의 비율',
                '(TP + TN) / (TP + TN + FN + FP)'),
               ('정밀도', 'precision', '모델이 참이라고 분류한 것 중 실제 참인 것의 비율',
                'TP / (TP + FP)'),
               ('재현율', 'recall', '실제 참인 것 중 모델이 참이라고 예측한 것의 비율',
                'TP / (TP + FN)')]
    for i, (t, en, d, eq) in enumerate(metrics):
        y = 2.1 + i * 1.05
        D.card(s, x2, y, 6.85, 0.95, C['limeTin2'] if i else C['paper'], C['line'])
        D.text(s, t, x2 + 0.28, y + 0.1, 1.2, 0.34, size=13.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, en, x2 + 1.5, y + 0.13, 1.6, 0.3, size=9.5, color=C['muted'],
               font=FN, valign='m')
        D.text(s, d, x2 + 0.28, y + 0.5, 4.0, 0.36, size=10, color=C['body'], valign='m')
        D.card(s, x2 + 4.35, y + 0.2, 2.2, 0.55, C['charcoal'])
        D.text(s, eq, x2 + 4.4, y + 0.2, 2.1, 0.55, size=9, bold=True, color=C['lime'],
               font=FN, align='c', valign='m')
    D.card(s, M, 5.4, CW, 1.05, C['charcoal'])
    D.text(s, '왜 정확도만 보면 안 될까?', M + 0.4, 5.55, 4, 0.34, size=13, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '100명 중 1명만 환자인 불균형 데이터에서 AI가 무조건 “모두 정상”이라고 답해도 99명을 맞혔으므로 정확도는 99%다.  데이터가 한쪽으로 치우칠수록 정밀도 · 재현율을 함께 확인해야 한다.',
           M + 0.4, 5.9, 11.3, 0.42, size=11.5, color=C['white'], valign='m')
    D.pnum(s, 35)

    # ── 36. 군집 — k-평균 군집화 ───────────────
    s = D.light(p)
    D.head(s, '7차시  ·  교과서 118~119쪽', '군집 — k-평균 군집화 알고리즘',
           '주어진 데이터를 k개의 군집으로 묶는 알고리즘. k는 군집의 개수, 평균(means)은 각 군집의 중심점을 뜻한다.')
    steps = [('①', '군집의 수 k를 결정한다'),
             ('②', 'k개의 초기 중심점을 무작위로 정한다'),
             ('③', '각 데이터를 가장 가까운 중심점에 할당한다'),
             ('④', '중심점을 군집에 속한 데이터의 평균 위치로 옮긴다'),
             ('⑤', '③~④를 반복한다'),
             ('⑥', '중심점이 더 이상 움직이지 않으면 종료')]
    cw, ch = 5.95, 0.6
    for i, (n, d) in enumerate(steps):
        x = M + (i % 2) * (cw + 0.23)
        y = 2.1 + (i // 2) * (ch + 0.14)
        D.card(s, x, y, cw, ch, C['limeTin2'] if i in (4, 5) else C['paper'], C['line'])
        D.text(s, n, x + 0.28, y, 0.45, ch, size=14, bold=True, color=C['limeMid'],
               font=FN, valign='m')
        D.text(s, d, x + 0.85, y, cw - 1.15, ch, size=12, color=C['charcoal'], valign='m')
    D.card(s, M, 4.4, 5.95, 1.05, C['charcoal'])
    D.text(s, '거리 계산', M + 0.34, 4.4, 1.5, 1.05, size=12, bold=True, color=C['lime'], valign='m')
    D.text(s, '중심점과 데이터 사이의 거리는 주로\n유클리디언 거리를 사용한다.',
           M + 1.95, 4.4, 4.2, 1.05, size=11, color=C['white'], valign='m', ls=1.3)
    D.card(s, M + 6.18, 4.4, 5.95, 1.05, C['paper'], C['line'])
    D.text(s, '군집으로 해결하는 문제', M + 6.52, 4.55, 4, 0.3, size=12, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '고객 세분화 · 제품 세분화 · 이상치 탐지 · 질병 진단 · 소셜 네트워크 분석 · 음악 취향 분류',
           M + 6.52, 4.85, 5.27, 0.5, size=10.5, color=C['body'], ls=1.25)
    D.text(s, '비지도학습이므로 정답이 없다.  “몇 개로 묶을 것인가(k)”를 사람이 정해야 한다.',
           M, 5.65, 7.8, 0.4, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.link_btn(s, 8.95, 5.6, 3.78, '군집 실습', MLCLU)
    D.pnum(s, 36)

    # ── 37. 활동 ⑤ · ⑥ 시뮬레이터 체험 ─────────
    s = D.actbg(p)
    D.head(s, 'ACTIVITY 05 · 06  ·  교과서 106 · 119쪽', '활동 ⑤ · ⑥ 분류 경계와 군집을 눈으로 확인하기',
           '알고리즘이 데이터를 어떻게 나누는지, 시뮬레이터로 직접 점을 찍어 가며 확인해 보자.')
    acts = [('활동 ⑤', '분류 모델의 클래스 영역을 나누는 경계 확인하기',
             ['Machine Learning Playground 사이트에 접속한다.',
              '빨간색 · 보라색 버튼으로 캔버스에 데이터를 찍는다.',
              'kNN · 결정트리 · 로지스틱 회귀를 바꿔 가며 [Train] 한다.',
              '알고리즘마다 경계선 모양이 어떻게 달라지는지 비교한다.'],
             'ml-playground.com', 'https://ml-playground.com/#'),
            ('활동 ⑥', 'k-평균 군집화 시뮬레이션하기',
             ['k-means 시뮬레이션 사이트에 접속한다.',
              '데이터를 배치하고 k 값을 바꿔 가며 실행한다.',
              '중심점이 옮겨 가는 과정을 한 단계씩 관찰한다.',
              'k를 바꾸면 결과가 어떻게 달라지는지 확인한다.'],
             'bit.ly/k-means-simulation', 'https://bit.ly/k-means-simulation')]
    cw, cy, ch = 5.95, 2.1, 3.68
    for i, (tag, t, its, label, url) in enumerate(acts):
        x = M + i * (cw + 0.23)
        D.card(s, x, cy, cw, ch, C['white'], C['line'])
        D.pill(s, x + 0.32, cy + 0.22, 1.15, 0.34, tag, 10, C['lime'], C['ink'])
        D.text(s, t, x + 0.32, cy + 0.66, cw - 0.64, 0.45, size=14, bold=True,
               color=C['charcoal'], valign='m')
        D.bullets(s, its, x + 0.32, cy + 1.2, cw - 0.64, 1.45, size=11, sa=7, ls=1.2)
        D.link_btn(s, x + 0.32, cy + ch - 0.98, cw - 0.64, label, url)
    D.card(s, M, 5.95, CW, 0.7, C['charcoal'])
    D.text(s, '정리 발문', M + 0.36, 5.95, 1.4, 0.7, size=11.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '“분류와 군집, 두 화면의 가장 큰 차이는 무엇이었나요?”  —  분류는 내가 정답(색)을 알려 주었고, 군집은 알려 주지 않았다.',
           M + 1.85, 5.95, 9.9, 0.7, size=11.5, color=C['white'], valign='m')
    D.pnum(s, 37)
