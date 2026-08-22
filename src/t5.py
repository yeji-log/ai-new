# -*- coding: utf-8 -*-
"""Ⅱ단원 슬라이드 38~52 : 03 인공 신경망과 딥러닝"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 38. 섹션 03 ────────────────────────────
    s = D.dark(p)
    D.text(s, '03', M, 1.75, 3, 1.6, size=96, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, '인공 신경망과 딥러닝', M, 3.35, 9, 0.85, size=38, bold=True, color=C['white'], valign='m')
    D.text(s, '교과서 126~161쪽  ·  8~9차시', M, 4.25, 6, 0.35, size=12, color=C['dim'], valign='m')
    D.bullets(s, ['인공 신경망의 구조 — 퍼셉트론 · 은닉층 · 활성화 함수',
                  '신경망은 어떻게 학습하는가 — 순전파 · 역전파 · 손실함수',
                  '컴퓨터 비전과 합성곱 신경망(CNN)',
                  '음성 인식 · 자연어 처리 · 생성형 AI'],
              7.3, 2.4, 5.4, 2.6, size=13, color=C['mutedD'], bullet='▪', sa=12, ls=1.2, valign='m')
    D.text(s, '학습 목표  ·  인공 신경망과 딥러닝의 특성을 이해하여 활용 분야를 탐색하고, 딥러닝으로 실생활 및 다양한 학문 분야의 문제를 해결하고 성능을 평가할 수 있다.',
           M, 5.45, CW, 0.5, size=11.5, color=C['lime'], valign='m')
    D.pnum(s, 38, True)

    # ── 39. 기계학습과 딥러닝의 차이 ───────────
    s = D.light(p)
    D.head(s, '8차시  ·  03 인공 신경망과 딥러닝  ·  교과서 127쪽', '기계학습과 딥러닝은 무엇이 다를까?',
           '가장 큰 차이 — 문제 해결에 사용할 “특징(속성)”을 누가 정하는가?')
    rows = [('기계학습', '사람이 핵심 속성을 결정한다',
             ['원본 데이터', '사람이 특징 추출', '분류 알고리즘', '판단(출력)'], C['paper'], 1),
            ('딥러닝', '컴퓨터가 특징을 스스로 찾아낸다',
             ['원본 데이터', '심층 신경망이 특징을 스스로 학습', '판단(출력)'], C['limeTin2'], 1)]
    for i, (t, sub, chain, fill, _) in enumerate(rows):
        y = 2.1 + i * 1.75
        D.card(s, M, y, CW, 1.6, fill, C['line'])
        D.text(s, t, M + 0.34, y + 0.22, 2.2, 0.42, size=17, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, sub, M + 0.34, y + 0.7, 3.3, 0.34, size=11, color=C['body'], valign='m')
        bx, bw = M + 3.95, (CW - 4.3 - 0.3 * (len(chain) - 1)) / len(chain)
        for j, c in enumerate(chain):
            x = bx + j * (bw + 0.3)
            hl = (i == 1 and j == 1)
            D.card(s, x, y + 0.42, bw, 0.75, C['lime'] if hl else C['white'],
                   None if hl else C['line'])
            D.text(s, c, x + 0.08, y + 0.42, bw - 0.16, 0.75, size=11,
                   bold=hl, color=C['ink'] if hl else C['charcoal'],
                   align='c', valign='m', ls=1.15)
            if j < len(chain) - 1:
                D.text(s, '→', x + bw, y + 0.42, 0.3, 0.75, size=14, bold=True,
                       color=C['muted'], font=FN, align='c', valign='m')
    D.card(s, M, 5.65, CW, 0.9, C['charcoal'])
    D.text(s, '그래서 딥러닝은 이미지 · 음성 · 텍스트 같은 비정형 데이터 처리에서 획기적인 성능을 보인다.',
           M + 0.4, 5.65, 11.3, 0.9, size=13, bold=True, color=C['white'], valign='m')
    D.pnum(s, 39)

    # ── 40. 인공 신경망과 퍼셉트론 ─────────────
    s = D.light(p)
    D.head(s, '8차시  ·  교과서 128쪽', '인공 신경망과 퍼셉트론',
           '뉴런과 시냅스의 작동 원리를 모방한 모델이 인공 신경망(ANN). 퍼셉트론은 그 가장 기본적인 구성 요소다.')
    D.card(s, M, 2.05, 7.55, 2.5, C['paper'], C['line'])
    # 퍼셉트론 도식
    nx, ny = M + 0.85, 2.6
    for i in range(3):
        cy = ny + 0.35 + i * 0.55
        D.oval(s, nx, cy, 0.22, 'x' + str(i + 1), C['white'], C['slate2'], C['charcoal'], 11)
        D.conn(s, nx + 0.22, cy, M + 3.6, ny + 0.9, C['muted'], 1.1)
        D.text(s, 'w' + str(i + 1), nx + 0.55, cy - 0.32, 0.6, 0.26, size=9.5, bold=True,
               color=C['limeDeep'], font=FN, valign='m')
    D.oval(s, M + 3.85, ny + 0.9, 0.32, 'Σ', C['charcoal'], C['charcoal'], C['lime'], 15)
    D.conn(s, M + 4.17, ny + 0.9, M + 4.75, ny + 0.9, C['muted'], 1.2)
    D.card(s, M + 4.75, ny + 0.55, 1.15, 0.7, C['lime'])
    D.text(s, '활성화\n함수', M + 4.75, ny + 0.55, 1.15, 0.7, size=10.5, bold=True,
           color=C['ink'], align='c', valign='m', ls=1.15)
    D.conn(s, M + 5.9, ny + 0.9, M + 6.4, ny + 0.9, C['muted'], 1.2)
    D.oval(s, M + 6.65, ny + 0.9, 0.24, 'y', C['white'], C['slate2'], C['charcoal'], 12)
    D.text(s, '입력값 × 가중치의 합 (가중합)', M + 2.35, ny + 1.55, 2.4, 0.26, size=9,
           color=C['muted'], align='c', valign='m')
    D.text(s, '임곗값을 넘으면 1, 아니면 0', M + 4.85, ny + 1.55, 2.4, 0.26, size=9,
           color=C['muted'], align='c', valign='m')
    x2 = M + 7.78
    terms = [('가중치 w', '입력 신호의 중요도'),
             ('가중합 Σ', '입력값 × 가중치를 모두 더한 값'),
             ('활성화 함수', '가중합을 비선형으로 변환해 출력하는 함수'),
             ('임곗값', '출력을 결정하는 기준값'),
             ('편향 b', '활성화 함수의 임곗값을 이동시켜 출력을 조정')]
    for i, (t, d) in enumerate(terms):
        y = 2.05 + i * 0.52
        D.card(s, x2, y, 4.35, 0.44, C['limeTin2'] if i % 2 == 0 else C['paper'], C['line'])
        D.text(s, t, x2 + 0.22, y, 1.35, 0.44, size=11, bold=True, color=C['limeDeep'], valign='m')
        D.text(s, d, x2 + 1.62, y, 2.6, 0.44, size=9.5, color=C['body'], valign='m', ls=1.1)
    D.card(s, M, 4.8, 7.55, 0.85, C['charcoal'])
    D.text(s, '인간 신경망과의 대응', M + 0.34, 4.95, 3, 0.3, size=11.5, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '뉴런 → 퍼셉트론        시냅스 연결 → 가중치        신호 전달 → 활성화 함수의 출력',
           M + 0.34, 5.25, 6.9, 0.3, size=11, color=C['white'], valign='m')
    D.card(s, M, 5.85, CW, 0.72, C['lime'])
    D.text(s, '퍼셉트론 하나로는 선형 분류만 가능하다  →  비선형 문제를 풀기 위해 다층 신경망이 등장했다.',
           M + 0.4, 5.85, 11.3, 0.72, size=13, bold=True, color=C['ink'], valign='m')
    D.pnum(s, 40)

    # ── 41. 다층 신경망과 심층 신경망 ──────────
    s = D.light(p)
    D.head(s, '8차시  ·  교과서 129쪽', '다층 신경망과 심층 신경망',
           '입력층과 출력층 사이에 은닉층을 넣으면 비선형 문제를 풀 수 있다. 은닉층이 많아질수록 신경망은 깊어진다.')
    # 신경망 도식
    D.card(s, M, 2.05, 7.15, 2.75, C['paper'], C['line'])
    layers = [('입력층', 3, M + 1.0), ('은닉층', 4, M + 2.75), ('은닉층', 4, M + 4.5), ('출력층', 2, M + 6.25)]
    pos = []
    for li, (lbl, n, lx) in enumerate(layers):
        D.text(s, lbl, lx - 0.6, 2.25, 1.2, 0.3, size=10.5, bold=True,
               color=C['limeDeep'], align='c', valign='m')
        col = []
        for i in range(n):
            cy = 3.5 + (i - (n - 1) / 2.0) * 0.45
            col.append((lx, cy))
        pos.append(col)
    for li in range(len(pos) - 1):
        for (x1, y1) in pos[li]:
            for (x2_, y2) in pos[li + 1]:
                D.conn(s, x1 + 0.13, y1, x2_ - 0.13, y2, C['line'], 0.6)
    for li, col in enumerate(pos):
        fill = C['lime'] if li in (1, 2) else C['white']
        for (x, y) in col:
            D.oval(s, x, y, 0.13, '', fill, C['slate2'], C['ink'], 8, 1.0)
    D.text(s, '은닉층이 많아질수록 신경망이 “깊어진다(deep)”', M + 0.4, 4.42, 6.35, 0.3,
           size=10.5, color=C['muted'], align='c', valign='m')
    x2 = M + 7.38
    tiers = [('퍼셉트론', '선형 문제만 해결 가능', C['paper']),
             ('다층 신경망  MLP', '입력층과 출력층 사이에 은닉층을 추가 → 비선형 분류 가능', C['paper']),
             ('심층 신경망  DNN', '은닉층을 많이 가진 구조 → 복잡한 비선형 문제 해결', C['limeTin2']),
             ('딥러닝', '심층 신경망으로 복잡한 패턴을 학습하는 분야', C['lime'])]
    for i, (t, d, fill) in enumerate(tiers):
        y = 2.05 + i * 0.72
        D.card(s, x2, y, 4.75, 0.64, fill, None if fill == C['lime'] else C['line'])
        D.text(s, t, x2 + 0.26, y + 0.06, 4.2, 0.28, size=11.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x2 + 0.26, y + 0.34, 4.25, 0.26, size=9.5,
               color=C['olive'] if fill == C['lime'] else C['body'], valign='m')
    D.card(s, M, 5.05, 7.15, 1.4, C['charcoal'])
    for i, (t, d) in enumerate([('입력층', '데이터를 입력받는 층'),
                                ('은닉층', '들어온 값과 가중치를 계산한 값을 활성화 함수로 비선형 변환해 다음 층에 전달'),
                                ('출력층', '신경망의 최종 예측값을 출력')]):
        y = 5.2 + i * 0.38
        D.text(s, t, M + 0.34, y, 0.9, 0.32, size=10.5, bold=True, color=C['lime'], valign='m')
        D.text(s, d, M + 1.35, y, 5.65, 0.32, size=9.5, color=C['mutedD'], valign='m')
    D.text(s, '층의 종류 · 연결 방식 · 개수는 문제 상황에 따라 다르게 설계할 수 있다.',
           M, 6.55, 7.15, 0.3, size=10, color=C['muted'], valign='m')
    D.link_btn(s, x2, 5.15, 4.75, '활동 ⑦ 텐서플로 플레이그라운드',
               'https://playground.tensorflow.org/')
    D.text(s, '은닉층과 노드 수를 바꿔 가며 경계가 어떻게 달라지는지 확인해 보자.  (교과서 129쪽)',
           x2, 6.0, 4.75, 0.5, size=9.5, color=C['muted'], align='c', valign='m', ls=1.2)
    D.pnum(s, 41)

    # ── 42. 활성화 함수 ────────────────────────
    s = D.light(p)
    D.head(s, '8차시  ·  교과서 134쪽', '활성화 함수 — ReLU와 소프트맥스',
           '입력값의 가중합을 비선형적으로 변환해 출력하는 함수. 이것이 있어야 신경망이 비선형 문제를 풀 수 있다.')
    # ReLU
    D.card(s, M, 2.1, 5.95, 3.3, C['paper'], C['line'])
    D.text(s, '렐루 함수  ReLU', M + 0.34, 2.3, 3.5, 0.36, size=15, bold=True,
           color=C['charcoal'], valign='m')
    D.pill(s, M + 3.95, 2.32, 1.66, 0.32, '은닉층에서 사용', 9.5, C['white'], C['body'])
    D.text(s, '입력값이 음수일 때는 0, 양수일 때는 입력값을 그대로 출력한다.',
           M + 0.34, 2.74, 5.27, 0.3, size=11, color=C['body'], valign='m')
    gx, gy, gw, gh = M + 1.3, 3.2, 3.4, 1.75
    D.conn(s, gx, gy + gh / 2, gx + gw, gy + gh / 2, C['slate2'], 1.0)
    D.conn(s, gx + gw / 2, gy, gx + gw / 2, gy + gh, C['slate2'], 1.0)
    D.conn(s, gx + 0.2, gy + gh / 2, gx + gw / 2, gy + gh / 2, C['limeMid'], 2.4)
    D.conn(s, gx + gw / 2, gy + gh / 2, gx + gw - 0.2, gy + 0.15, C['limeMid'], 2.4)
    D.text(s, 'f(x) = max(0, x)', gx, gy + gh + 0.02, gw, 0.28, size=10.5, bold=True,
           color=C['limeDeep'], font=FN, align='c', valign='m')
    D.text(s, '0', gx + gw / 2 - 0.28, gy + gh / 2, 0.24, 0.24, size=9, color=C['muted'],
           font=FN, align='c', valign='m')
    # Softmax
    x2 = M + 6.18
    D.card(s, x2, 2.1, 5.95, 3.3, C['limeTin2'], C['line'])
    D.text(s, '소프트맥스 함수  softmax', x2 + 0.34, 2.3, 4.2, 0.36, size=15, bold=True,
           color=C['charcoal'], valign='m')
    D.pill(s, x2 + 4.3, 2.32, 1.31, 0.32, '출력층', 9.5, C['lime'], C['ink'])
    D.text(s, '값을 0~1 사이의 확률로 바꾸고, 모두 더하면 1이 되게 한다.',
           x2 + 0.34, 2.74, 5.27, 0.3, size=11, color=C['body'], valign='m')
    vals = [('1.3', '0.02'), ('5.1', '0.90'), ('2.2', '0.05'), ('0.7', '0.01'), ('1.1', '0.02')]
    for i, (a, b) in enumerate(vals):
        y = 3.18 + i * 0.4
        best = (b == '0.90')
        D.card(s, x2 + 0.6, y, 0.95, 0.33, C['white'], C['line'])
        D.text(s, a, x2 + 0.6, y, 0.95, 0.33, size=10.5, color=C['charcoal'], font=FN,
               align='c', valign='m')
        D.text(s, '→', x2 + 1.6, y, 0.4, 0.33, size=11, color=C['muted'], font=FN,
               align='c', valign='m')
        D.card(s, x2 + 2.05, y, 0.95, 0.33, C['lime'] if best else C['white'],
               None if best else C['line'])
        D.text(s, b, x2 + 2.05, y, 0.95, 0.33, size=10.5, bold=best,
               color=C['ink'] if best else C['charcoal'], font=FN, align='c', valign='m')
        if best:
            D.text(s, '←  가장 확률이 높은 클래스로 예측', x2 + 3.1, y, 2.6, 0.33, size=9.5,
                   bold=True, color=C['limeDeep'], valign='m')
    D.text(s, '합 = 1.00', x2 + 2.05, 5.18, 0.95, 0.26, size=9, color=C['muted'], font=FN,
           align='c', valign='m')
    D.card(s, M, 5.6, CW, 0.9, C['charcoal'])
    D.text(s, '활성화 함수가 없다면?', M + 0.4, 5.6, 3.2, 0.9, size=12.5, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '층을 아무리 쌓아도 결국 하나의 직선(선형 변환)과 같아진다.  비선형 함수를 끼워 넣어야 신경망이 “깊어진 만큼” 똑똑해진다.',
           M + 3.55, 5.6, 8.15, 0.9, size=12, color=C['white'], valign='m')
    D.pnum(s, 42)

    # ── 43. 순전파와 역전파 ────────────────────
    s = D.light(p)
    D.head(s, '8차시  ·  교과서 130~131쪽', '신경망은 어떻게 학습할까 — 순전파와 역전파',
           '앞으로 계산해 예측하고(순전파), 틀린 만큼을 거꾸로 되돌려 가중치를 고친다(역전파).')
    D.card(s, M, 2.1, CW, 2.35, C['paper'], C['line'])
    chain = ['입력 데이터', '가중치 계산', '예측값 출력', '손실함수로\n오차 계산', '최적화 함수로\n가중치 수정']
    bw = 2.05
    bx = M + 0.45
    for i, t in enumerate(chain):
        x = bx + i * (bw + 0.35)
        hl = i >= 3
        D.card(s, x, 2.75, bw, 0.9, C['lime'] if hl else C['white'], None if hl else C['line'])
        D.text(s, t, x + 0.06, 2.75, bw - 0.12, 0.9, size=11, bold=True,
               color=C['ink'] if hl else C['charcoal'], align='c', valign='m', ls=1.15)
        if i < len(chain) - 1:
            D.text(s, '→', x + bw, 2.75, 0.35, 0.9, size=14, bold=True, color=C['muted'],
                   font=FN, align='c', valign='m')
    D.text(s, '순전파  (forward propagation)', bx, 2.42, bw * 3 + 0.7, 0.28, size=11,
           bold=True, color=C['limeDeep'], align='c', valign='m')
    D.text(s, '역전파  (back propagation)', bx + (bw + 0.35) * 3, 2.42, bw * 2 + 0.35, 0.28,
           size=11, bold=True, color=C['amber'], align='c', valign='m')
    D.conn(s, bx + (bw + 0.35) * 4 + bw / 2, 3.8, bx + bw / 2, 3.8, C['amber'], 1.6, dash=True)
    D.text(s, '오차를 거꾸로 전달하며 가중치를 업데이트  →  손실함수가 최소가 될 때까지 반복한다',
           M + 0.45, 3.88, CW - 0.9, 0.32, size=11, bold=True, color=C['amber'],
           align='c', valign='m')
    terms = [('손실함수', 'loss', '예측값과 실제 정답의 차이를 측정한다',
              'sparse_categorical_crossentropy'),
             ('최적화 함수', 'optimizer', '손실함수 값을 최소화하는 방향으로 가중치를 조정한다', 'adam'),
             ('에포크', 'epochs', '전체 훈련 데이터를 몇 번 반복 학습할지 정하는 횟수', 'epochs=500')]
    cw = 3.93
    for i, (t, en, d, code) in enumerate(terms):
        x = M + i * (cw + 0.17)
        D.card(s, x, 4.65, cw, 1.55, C['limeTin2'] if i % 2 else C['paper'], C['line'])
        D.text(s, t, x + 0.3, 4.82, 2.2, 0.34, size=13.5, bold=True, color=C['charcoal'], valign='m')
        D.text(s, en, x + cw - 1.8, 4.84, 1.5, 0.3, size=9.5, color=C['muted'], font=FN,
               align='r', valign='m')
        D.text(s, d, x + 0.3, 5.22, cw - 0.6, 0.5, size=10.5, color=C['body'], ls=1.25)
        D.card(s, x + 0.3, 5.75, cw - 0.6, 0.36, C['charcoal'])
        D.text(s, code, x + 0.3, 5.75, cw - 0.6, 0.36, size=8.5, bold=True, color=C['lime'],
               font=FN, align='c', valign='m')
    D.text(s, '[비유]  시험을 보고(순전파) → 틀린 문제를 확인하고(손실함수) → 오답 노트로 공부 방법을 고친다(역전파).',
           M, 6.35, CW, 0.36, size=11.5, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 43)

    # ── 44. 실습 : 케라스로 신경망 만들기 ───────
    s = D.actbg(p)
    D.head(s, 'LAB  ·  교과서 134~137쪽', '실습 — 케라스로 신경망 모델 만들기',
           '당도(sweet)와 아삭함(crunchy)으로 과일 · 단백질 · 채소를 분류하는 신경망을 만들어 보자.')
    D.card(s, M, 2.1, 5.75, 2.05, C['white'], C['line'])
    D.text(s, '식품 분류 신경망 모델 설계', M + 0.3, 2.26, 4, 0.32, size=12.5, bold=True,
           color=C['charcoal'], valign='m')
    lays = [('입력층', '2', '특징 수와 동일'), ('은닉층', '32', 'ReLU'),
            ('은닉층', '16', 'ReLU'), ('출력층', '3', 'softmax')]
    lw = (5.75 - 0.6 - 0.27) / 4
    for i, (t, n, d) in enumerate(lays):
        x = M + 0.3 + i * (lw + 0.09)
        hl = i in (1, 2)
        D.card(s, x, 2.68, lw, 1.3, C['lime'] if hl else C['paper'], None if hl else C['line'])
        D.text(s, t, x, 2.78, lw, 0.28, size=10, bold=True,
               color=C['ink'] if hl else C['charcoal'], align='c', valign='m')
        D.text(s, n, x, 3.08, lw, 0.42, size=20, bold=True,
               color=C['ink'] if hl else C['limeDeep'], font=FN, align='c', valign='m')
        D.text(s, d, x, 3.55, lw, 0.32, size=8.5, color=C['olive'] if hl else C['muted'],
               align='c', valign='m', ls=1.1)
    steps = [('1', '설계', 'Sequential · Dense'),
             ('2', '환경 설정', 'compile — 손실함수 · 최적화 · 평가지표'),
             ('3', '학습', 'fit — epochs만큼 반복 학습'),
             ('4', '평가 · 예측', 'evaluate · predict')]
    for i, (n, t, d) in enumerate(steps):
        y = 4.3 + i * 0.55
        D.card(s, M, y, 5.75, 0.47, C['white'], C['line'])
        D.chip(s, M + 0.16, y + 0.06, n, 0.35, 11)
        D.text(s, t, M + 0.62, y, 1.45, 0.47, size=11, bold=True, color=C['charcoal'], valign='m')
        D.text(s, d, M + 2.1, y, 3.5, 0.47, size=9.5, color=C['body'], valign='m')
    x2 = M + 5.98
    D.card(s, x2, 2.1, 6.15, 4.4, C['charcoal'])
    code = ("from keras.models import Sequential\n"
            "from keras.layers import Dense\n\n"
            "model = Sequential()\n"
            "model.add(Dense(32, input_dim=2, activation='relu'))\n"
            "model.add(Dense(16, activation='relu'))\n"
            "model.add(Dense(3, activation='softmax'))\n\n"
            "model.compile(loss='sparse_categorical_crossentropy',\n"
            "              optimizer='adam', metrics=['accuracy'])\n\n"
            "model.fit(X, y, epochs=500)\n"
            "model.evaluate(X, y)\n"
            "model.predict(X)")
    D.text(s, code, x2 + 0.35, 2.35, 5.45, 3.9, size=10.5, color=C['lime'], font=FN, ls=1.35)
    D.text(s, '데이터  ·  food_nn.csv    class — 0(과일) 1(단백질) 2(채소)    도구 · 구글 코랩',
           M, 6.55, 5.75, 0.36, size=10, color=C['body'], valign='m')
    D.text(s, '과일 · 단백질 · 채소는 선형적으로 구분되지 않으므로 비선형 분류가 필요하다.',
           x2, 6.55, 6.15, 0.36, size=10, color=C['body'], valign='m')
    D.pnum(s, 44)

    # ── 45. 딥러닝 활용 분야 ───────────────────
    s = D.light(p)
    D.head(s, '9차시  ·  교과서 132쪽', '딥러닝 활용 분야',
           '딥러닝은 비정형 데이터를 다루는 네 갈래 분야에서 특히 큰 성과를 내고 있다.')
    fields = [('컴퓨터 비전', '이미지 · 영상에서 객체를 식별하고 특성을 파악',
               ['얼굴 인식 잠금 해제', '자율주행 자동차 객체 분할', '의료 영상 질병 탐지']),
              ('자연어 처리', '사람의 언어를 이해하고 처리',
               ['인공지능 비서', '기계 번역', '인공지능 챗봇']),
              ('음성 인식', '음성을 텍스트로 변환해 이해 · 처리',
               ['인공지능 스피커', '내비게이션 음성 명령', '음성 보안 접근']),
              ('생성', '새로운 콘텐츠를 만들거나 변환',
               ['이미지 생성 · 스타일 변환', '동영상 생성', '기사 · 응답 텍스트 생성'])]
    cw, gy, ch = 2.92, 2.1, 2.85
    for i, (t, d, its) in enumerate(fields):
        x = M + i * (cw + 0.15)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i % 2 else C['paper'], C['line'])
        D.text(s, t, x + 0.28, gy + 0.2, cw - 0.56, 0.4, size=15, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.28, gy + 0.66, cw - 0.56, 0.6, size=10.5, color=C['body'], ls=1.25)
        D.bullets(s, its, x + 0.28, gy + 1.35, cw - 0.56, 1.2, size=10.5, sa=7, ls=1.2)
    D.card(s, M, 5.15, 8.1, 0.75, C['charcoal'])
    D.text(s, '생성형 AI', M + 0.36, 5.15, 1.5, 0.75, size=12, bold=True, color=C['lime'], valign='m')
    D.text(s, '딥러닝으로 이미지 · 텍스트를 생성하거나 음성을 합성하는 기술',
           M + 1.95, 5.15, 6.0, 0.75, size=11.5, color=C['white'], valign='m')
    D.link_btn(s, 8.95, 5.18, 3.78, '활동 ⑧ 미디어파이프 체험',
               'https://mediapipe-studio.webapps.google.com/home')
    D.text(s, '컴퓨터 비전 · 자연어 처리 · 음성 인식 기술을 브라우저에서 바로 체험할 수 있다.  (교과서 132쪽)',
           M, 6.1, CW, 0.36, size=11, color=C['muted'], valign='m')
    D.pnum(s, 45)

    # ── 46. 컴퓨터 비전 ① ──────────────────────
    s = D.light(p)
    D.head(s, '9차시  ·  교과서 143쪽', '컴퓨터 비전 ① 컴퓨터는 어떻게 “보는가”',
           '컴퓨터 비전은 컴퓨터가 이미지나 비디오에서 객체를 인식하는 방법을 연구하는 분야다.')
    rows = [('인간의 객체 인식', ['눈', '신호', '뇌(지능)', '이해'],
             '“앞에 강아지가 보이네.”  —  이미지를 보고 단번에 상황과 의미를 파악한다.', C['paper']),
            ('컴퓨터 비전의 객체 인식', ['센서(카메라)', '이미지(픽셀)', '인식 모델', '이해'],
             '“강아지”  —  픽셀값을 해석해서 무엇인지 판단해야 한다.', C['limeTin2'])]
    for i, (t, chain, note, fill) in enumerate(rows):
        y = 2.1 + i * 1.35
        D.card(s, M, y, 7.35, 1.2, fill, C['line'])
        D.text(s, t, M + 0.3, y + 0.16, 3.5, 0.32, size=12.5, bold=True,
               color=C['charcoal'], valign='m')
        bw = 1.42
        for j, c in enumerate(chain):
            x = M + 0.3 + j * (bw + 0.28)
            D.card(s, x, y + 0.52, bw, 0.42, C['white'], C['line'])
            D.text(s, c, x, y + 0.52, bw, 0.42, size=9.5, bold=True, color=C['charcoal'],
                   align='c', valign='m')
            if j < 3:
                D.text(s, '→', x + bw, y + 0.52, 0.28, 0.42, size=11, color=C['muted'],
                       font=FN, align='c', valign='m')
        D.text(s, note, M + 0.3, y + 0.96, 6.85, 0.24, size=9.5, color=C['body'], valign='m')
    # 픽셀 격자
    x2 = M + 7.58
    D.card(s, x2, 2.1, 4.55, 2.45, C['charcoal'])
    D.text(s, '컴퓨터에게 이미지란?', x2 + 0.3, 2.28, 3.5, 0.3, size=12.5, bold=True,
           color=C['lime'], valign='m')
    grid = [[10, 60, 120, 200, 255], [30, 90, 160, 230, 240], [60, 130, 200, 250, 200],
            [120, 190, 240, 210, 150], [180, 230, 220, 160, 90]]
    cell = 0.3
    gx0, gy0 = x2 + 1.53, 2.7
    for r, row in enumerate(grid):
        for c, v in enumerate(row):
            D.rect(s, gx0 + c * cell, gy0 + r * cell, cell, cell, C['slate'], C['lineD'], 0.6)
            D.text(s, str(v), gx0 + c * cell, gy0 + r * cell, cell, cell, size=7,
                   color=C['mutedD'], font=FN, align='c', valign='m')
    D.text(s, '이미지 = 픽셀로 표현되는 숫자의 배열', x2 + 0.3, 4.24, 3.95, 0.26,
           size=9.5, color=C['dim'], align='c', valign='m')
    D.card(s, M, 4.85, CW, 1.1, C['paper'], C['line'])
    D.text(s, '컴퓨터에 픽셀값 자체는 큰 의미가 없다. 이미지를 보고 의미를 이해하려면 나열된 숫자가 무엇을 의미하는지 해석해야 한다.\n그래서 컴퓨터 비전 분야에서는 이미지 안에서 객체의 위치를 찾고, 그 객체가 무엇인지 인식하는 방법을 연구한다.',
           M + 0.4, 4.85, 11.3, 1.1, size=12, color=C['body'], valign='m', ls=1.4)
    D.text(s, '[발문]  “여러분은 이 숫자 표만 보고 무엇이 찍힌 사진인지 알 수 있나요?”',
           M, 6.15, CW, 0.36, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 46)

    # ── 47. 컴퓨터 비전 ② ──────────────────────
    s = D.light(p)
    D.head(s, '9차시  ·  교과서 144~145쪽', '컴퓨터 비전 ② 무엇을 할 수 있을까',
           '위치를 찾고(탐지), 경계를 나누고(분할), 관절을 짚어 낸다(자세 추정).')
    techs = [('객체 탐지', 'object detection', '이미지나 비디오에서 특정 객체의 위치를 찾아내는 기술',
              ['AI CCTV — 교통사고 방지', '자율주행 자동차의 객체 탐지', '자연재해 감지']),
             ('객체 세그멘테이션', 'object segmentation', '객체의 픽셀별 경계를 정확하게 구분하여 분할하는 기술',
              ['의학 분야 — 암 감지', '위성 이미지로 지형 분석', '자율주행 자동차의 객체 분할']),
             ('자세 추정', 'pose estimation', '사람 또는 객체의 관절 위치를 추정하고 자세를 파악하는 기술',
              ['체육 및 운동 트래킹', '게임 및 엔터테인먼트', '보안 · 감지 — 쓰러진 사람 찾기'])]
    cw, gy, ch = 3.93, 2.1, 2.85
    for i, (t, en, d, its) in enumerate(techs):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i == 1 else C['paper'], C['line'])
        D.text(s, t, x + 0.3, gy + 0.2, cw - 0.6, 0.4, size=15, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, en, x + 0.3, gy + 0.62, cw - 0.6, 0.28, size=9.5, color=C['muted'],
               font=FN, valign='m')
        D.text(s, d, x + 0.3, gy + 0.98, cw - 0.6, 0.6, size=10.5, color=C['body'], ls=1.25)
        D.text(s, '활용 사례', x + 0.3, gy + 1.62, cw - 0.6, 0.28, size=10, bold=True,
               color=C['limeDeep'], valign='m')
        D.bullets(s, its, x + 0.3, gy + 1.94, cw - 0.6, 0.85, size=10, sa=4, ls=1.15)
    D.card(s, M, 5.2, 8.1, 0.72, C['charcoal'])
    D.text(s, '생활 속 컴퓨터 비전', M + 0.36, 5.2, 2.6, 0.72, size=11.5, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '얼굴에 스티커를 씌우는 앱 · 얼굴/홍채 인식 잠금 해제 · SNS 사진 자동 태그 · 자율주행 실시간 객체 탐지',
           M + 3.0, 5.2, 4.95, 0.72, size=10, color=C['white'], valign='m', ls=1.25)
    D.link_btn(s, 8.95, 5.23, 3.78, '활동 ⑨ YOLO 객체 탐지 체험', 'https://bit.ly/object_data')
    D.text(s, '구글 코랩에서 YOLO 모델로 사진 속 객체를 직접 탐지하고 결과 이미지를 확인한다.  (교과서 145쪽)',
           M, 6.1, CW, 0.36, size=11, color=C['muted'], valign='m')
    D.pnum(s, 47)

    # ── 48. 컴퓨터 비전 ③ CNN ──────────────────
    s = D.light(p)
    D.head(s, '9차시  ·  교과서 146~149쪽', '컴퓨터 비전 ③ 합성곱 신경망(CNN)과 전이 학습',
           '완전 연결 계층에 합성곱 층과 풀링 층을 더한 신경망. 이미지 인식 성능이 뛰어나다.')
    D.card(s, M, 2.1, CW, 1.55, C['paper'], C['line'])
    chain = ['입력\n이미지', '합성곱 층', '풀링 층', '합성곱 층', '풀링 층', '완전 연결\n계층', '분류\n결과']
    bw = 1.42
    bx = M + 0.35
    for i, t in enumerate(chain):
        x = bx + i * (bw + 0.24)
        hl = i in (1, 3)
        D.card(s, x, 2.62, bw, 0.72, C['lime'] if hl else C['white'], None if hl else C['line'])
        D.text(s, t, x, 2.62, bw, 0.72, size=9.5, bold=True,
               color=C['ink'] if hl else C['charcoal'], align='c', valign='m', ls=1.1)
        if i < len(chain) - 1:
            D.text(s, '→', x + bw, 2.62, 0.24, 0.72, size=11, color=C['muted'], font=FN,
                   align='c', valign='m')
    D.text(s, '특징 추출  —  사람이 정해 주지 않아도 스스로 찾는다', bx, 2.32, bw * 5 + 0.96, 0.28,
           size=10, bold=True, color=C['limeDeep'], align='c', valign='m')
    D.text(s, '분류', bx + (bw + 0.24) * 5, 2.32, bw * 2 + 0.24, 0.28, size=10, bold=True,
           color=C['muted'], align='c', valign='m')
    D.text(s, '선 → 모양 → 사물 순으로 점점 복잡한 특징을 인식한다', bx, 3.4, CW - 0.7, 0.22,
           size=9.5, color=C['muted'], align='c', valign='m')
    layers = [('합성곱 층', '이미지 픽셀값과 커널(가중치) 값을 곱하고 더하는 합성곱 연산으로 이미지의 특징을 추출한다.',
               '선 → 모양 → 사물 순으로 복잡한 특징을 인식'),
              ('풀링 층', '합성곱 층에서 추출한 특징을 간소화한다. 최대 풀링(Max Pooling)은 영역에서 가장 큰 값만 남긴다.',
               '계산량을 줄이고 중요한 특징만 남김'),
              ('전이 학습', '이미 학습된 모델을 다른 작업에 활용하는 방법. 큰 데이터셋을 구하기 어려울 때 사전 훈련된 CNN을 가져온다.',
               '티처블 머신도 사전 훈련된 모델을 활용한다')]
    cw = 3.93
    for i, (t, d, note) in enumerate(layers):
        x = M + i * (cw + 0.17)
        D.card(s, x, 3.85, cw, 1.75, C['limeTin2'] if i == 2 else C['paper'], C['line'])
        D.text(s, t, x + 0.3, 4.02, cw - 0.6, 0.34, size=13.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.3, 4.42, cw - 0.6, 0.75, size=10.5, color=C['body'], ls=1.25)
        D.card(s, x + 0.3, 5.2, cw - 0.6, 0.32, C['charcoal'])
        D.text(s, note, x + 0.3, 5.2, cw - 0.6, 0.32, size=8.5, color=C['lime'],
               align='c', valign='m')
    D.link_btn(s, M, 5.85, 5.95, '활동 ⑩ 합성곱 연산 체험 · Image Kernels',
               'https://setosa.io/ev/image-kernels/')
    D.link_btn(s, M + 6.18, 5.85, 5.95, '활동 ⑪ CNN 동작 과정 · CNN EXPLAINER',
               'https://poloclub.github.io/cnn-explainer/')
    D.pnum(s, 48)

    # ── 49. 음성 인식과 자연어 처리 ① ──────────
    s = D.light(p)
    D.head(s, '9차시  ·  교과서 150~152쪽', '음성 인식과 자연어 처리 ① 인공지능 스피커는 어떻게 동작할까',
           '“오늘 날씨는 어때?” 한마디가 답으로 돌아오기까지, 네 단계를 거친다.')
    defs = [('음성 인식', '사람의 목소리에서 발생하는 음성 신호를 컴퓨터가 해석하여 텍스트로 변환하는 기술'),
            ('자연어 처리', '사람이 사용하는 언어(자연어)의 의미를 분석하여 컴퓨터가 처리할 수 있도록 만드는 작업')]
    for i, (t, d) in enumerate(defs):
        x = M + i * (5.95 + 0.23)
        D.card(s, x, 2.05, 5.95, 0.75, C['paper'], C['line'])
        D.text(s, t, x + 0.3, 2.05, 1.9, 0.75, size=12.5, bold=True, color=C['charcoal'], valign='m')
        D.text(s, d, x + 2.3, 2.05, 3.4, 0.75, size=9.5, color=C['body'], valign='m', ls=1.25)
    D.text(s, '인공지능 스피커 동작 과정', M, 3.0, 5, 0.32, size=13, bold=True,
           color=C['limeDeep'], valign='m')
    steps = [('1', '마이크로 음성 입력', '“오늘 날씨는 어때?”'),
             ('2', '음성을 텍스트로 변환', '음성 인식'),
             ('3', '자연어 처리', '문장의 의미 파악'),
             ('4', '출력', '“오늘은 영하 5℃입니다.”')]
    cw = 2.92
    for i, (n, t, d) in enumerate(steps):
        x = M + i * (cw + 0.15)
        D.card(s, x, 3.4, cw, 1.05, C['limeTin2'] if i in (0, 3) else C['paper'], C['line'])
        D.chip(s, x + 0.24, 3.56, n, 0.36, 11.5)
        D.text(s, t, x + 0.7, 3.52, cw - 0.95, 0.4, size=11.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.24, 4.0, cw - 0.48, 0.32, size=10, color=C['body'], valign='m')
        if i < 3:
            D.text(s, '→', x + cw - 0.02, 3.4, 0.19, 1.05, size=13, bold=True,
                   color=C['muted'], font=FN, align='c', valign='m')
    D.text(s, '자연어 처리는 어떤 단계를 거칠까?', M, 4.65, 5, 0.32, size=13, bold=True,
           color=C['limeDeep'], valign='m')
    nlp = [('① 데이터 전처리', '불필요한 문자 제거 · 표기 통일', '오늘 날씨는 어때'),
           ('② 형태소 분석', '의미 있는 최소 단위로 분리', '오늘 / 날씨는 / 어때?'),
           ('③ 문장 구조 파악', '단어 · 구의 관계를 파악', '오늘 = 부사, 날씨는 = 주어'),
           ('④ 의미 분석', '문장 · 단어의 의미를 파악', '날씨를 묻고 있음')]
    for i, (t, d, ex) in enumerate(nlp):
        x = M + i * (cw + 0.15)
        D.card(s, x, 5.05, cw, 1.35, C['paper'], C['line'])
        D.text(s, t, x + 0.24, 5.2, cw - 0.48, 0.32, size=11.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.24, 5.54, cw - 0.48, 0.32, size=9.5, color=C['body'], valign='m')
        D.card(s, x + 0.24, 5.9, cw - 0.48, 0.38, C['charcoal'])
        D.text(s, ex, x + 0.3, 5.9, cw - 0.6, 0.38, size=9, color=C['lime'],
               align='c', valign='m')
    D.pnum(s, 49)

    # ── 50. 음성 인식 ② 구성도 ─────────────────
    s = D.light(p)
    D.head(s, '9차시  ·  교과서 153쪽', '음성 인식 ② 딥러닝을 활용한 음성 인식',
           '음성 데이터를 처리하고, 음향 모델과 언어 모델을 이용해 단계적으로 텍스트로 변환한다.')
    D.card(s, M, 2.1, CW, 1.5, C['paper'], C['line'])
    chain = ['음성 입력', '끝점 검출\n(EPD)', '전처리\n(Front-End)', '탐색기\n(Decoder)',
             '후처리\n(Post-Processing)', '“안녕하세요.”']
    bw = 1.75
    bx = M + 0.35
    for i, t in enumerate(chain):
        x = bx + i * (bw + 0.28)
        last = (i == len(chain) - 1)
        D.card(s, x, 2.5, bw, 0.8, C['lime'] if last else C['white'], None if last else C['line'])
        D.text(s, t, x, 2.5, bw, 0.8, size=9.5, bold=True,
               color=C['ink'] if last else C['charcoal'], align='c', valign='m', ls=1.15)
        if not last:
            D.text(s, '→', x + bw, 2.5, 0.28, 0.8, size=11, color=C['muted'], font=FN,
                   align='c', valign='m')
    D.text(s, '↑  탐색기에서 사용  —  음향 모델 · 언어 모델 · 발음 사전',
           bx + (bw + 0.28) * 2, 3.32, bw * 2 + 0.28, 0.26, size=9.5, bold=True,
           color=C['limeDeep'], align='c', valign='m')
    parts = [('끝점 검출 EPD', '음성의 시작과 끝을 자동으로 검출한다'),
             ('전처리 Front-End', '잡음 등을 제거하는 기술이다'),
             ('음향 모델', '어떤 단어가 어떤 소리로 나오는지를 확률적으로 변환한 모델'),
             ('언어 모델', '텍스트를 분석하여 특정 단어들이 나타날 확률을 계산해 놓은 모델'),
             ('후처리', '숫자나 영문, 문장 부호를 복원한다')]
    for i, (t, d) in enumerate(parts):
        y = 3.8 + i * 0.5
        D.card(s, M, y, 7.35, 0.42, C['limeTin2'] if i % 2 == 0 else C['paper'], C['line'])
        D.text(s, t, M + 0.26, y, 2.1, 0.42, size=11, bold=True, color=C['limeDeep'], valign='m')
        D.text(s, d, M + 2.45, y, 4.7, 0.42, size=10, color=C['body'], valign='m')
    x2 = M + 7.58
    D.card(s, x2, 3.8, 4.55, 1.15, C['charcoal'])
    D.text(s, '최근 — 종단 간(End-to-End) 방식', x2 + 0.3, 3.98, 4, 0.32, size=12, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '단계적으로 나누지 않고 한꺼번에 음성을 인식하는 방식.\n최근에는 트랜스포머 기반의 종단 간 구조가 쓰인다.',
           x2 + 0.3, 4.32, 3.95, 0.55, size=10, color=C['mutedD'], ls=1.3)
    D.card(s, x2, 5.1, 4.55, 1.15, C['lime'])
    D.text(s, '딥러닝이 바꾼 성능', x2 + 0.3, 5.28, 4, 0.32, size=12, bold=True,
           color=C['ink'], valign='m')
    D.text(s, '2000년대까지 약 20%였던 오인식률이,\n2010년 이후 딥러닝 적용으로 급격히 낮아졌다.',
           x2 + 0.3, 5.62, 3.95, 0.55, size=10, color=C['olive'], ls=1.3)
    D.pnum(s, 50)

    # ── 51. 자연어 처리 ③ BERT · GPT ───────────
    s = D.light(p)
    D.head(s, '9차시  ·  교과서 154~156쪽', '자연어 처리 ③ 이해 모델과 생성 모델',
           '“나는 과일 중에서 배를 좋아한다” / “나는 항구에서 배를 보았다” — 같은 단어도 뜻이 다르다.')
    D.card(s, M, 2.05, CW, 0.6, C['charcoal'])
    D.text(s, '왜 어려울까?   의미를 알려면 앞뒤 단어를 모두 살펴야 한다.  이것이 자연어 처리의 핵심 과제다.',
           M + 0.4, 2.05, 11.3, 0.6, size=12, bold=True, color=C['white'], valign='m')
    cw, cy, ch = 5.95, 2.85, 3.05
    # BERT
    D.card(s, M, cy, cw, ch, C['paper'], C['line'])
    D.text(s, '자연어 이해 모델  ·  BERT', M + 0.32, cy + 0.22, 4.5, 0.4, size=15, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '구글, 2018 — 트랜스포머의 양방향 인코더 표현', M + 0.32, cy + 0.62, cw - 0.64, 0.28,
           size=9.5, color=C['muted'], valign='m')
    D.text(s, '대량의 텍스트를 분석해 문법과 의미를 이해하는 모델. 텍스트를 양방향으로 읽어 만든다.',
           M + 0.32, cy + 0.96, cw - 0.64, 0.5, size=11, color=C['body'], ls=1.25)
    D.text(s, '어떻게 학습할까?  문장 중간에 빈칸을 만들고 그 자리에 올 단어를 예측한다.',
           M + 0.32, cy + 1.5, cw - 0.64, 0.3, size=10, bold=True, color=C['limeDeep'], valign='m')
    words = [('나는', False), ('너를', False), ('?', True), ('좋아해', False)]
    ww = (cw - 0.64 - 0.36) / 4
    for i, (t, blank) in enumerate(words):
        x = M + 0.32 + i * (ww + 0.12)
        D.card(s, x, cy + 1.86, ww, 0.5, C['lime'] if blank else C['white'],
               None if blank else C['line'])
        D.text(s, t, x, cy + 1.86, ww, 0.5, size=12, bold=True,
               color=C['ink'] if blank else C['charcoal'], align='c', valign='m')
    D.text(s, '앞뒤 단어를 모두 참조해 ‘정말’이 올 확률을 높이며 훈련한다 → 단어 간 관계를 파악한다.',
           M + 0.32, cy + 2.46, cw - 0.64, 0.45, size=10, color=C['body'], ls=1.25)
    # GPT
    x2 = M + cw + 0.23
    D.card(s, x2, cy, cw, ch, C['limeTin2'], C['line'])
    D.text(s, '자연어 생성 모델  ·  GPT', x2 + 0.32, cy + 0.22, 4.5, 0.4, size=15, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, 'OpenAI — 사전 훈련된 생성형 트랜스포머', x2 + 0.32, cy + 0.62, cw - 0.64, 0.28,
           size=9.5, color=C['muted'], valign='m')
    D.text(s, '주어진 문장에서 가장 적합한 다음 단어나 문장을 예측해 새로운 문장을 만들어 낸다.',
           x2 + 0.32, cy + 0.96, cw - 0.64, 0.5, size=11, color=C['body'], ls=1.25)
    D.text(s, '어떻게 학습할까?  앞의 단어들로 그다음에 올 단어를 예측한다.',
           x2 + 0.32, cy + 1.5, cw - 0.64, 0.3, size=10, bold=True, color=C['limeDeep'], valign='m')
    seq = ['나는  →', '나는 너를  →', '나는 너를 정말  →']
    sw = (cw - 0.64 - 0.24) / 3
    for i, t in enumerate(seq):
        x = x2 + 0.32 + i * (sw + 0.12)
        D.card(s, x, cy + 1.86, sw, 0.5, C['white'], C['line'])
        D.text(s, t, x, cy + 1.86, sw, 0.5, size=10, bold=True, color=C['charcoal'],
               align='c', valign='m')
    D.text(s, '활용  ·  검색어 자동 완성 · 기계 번역 · 챗봇 대화 · 글쓰기 보조',
           x2 + 0.32, cy + 2.46, cw - 0.64, 0.45, size=10, color=C['body'], ls=1.25)
    D.text(s, '[발문]  “BERT는 빈칸 채우기, GPT는 이어 쓰기. 여러분이 쓰는 AI는 어느 쪽에 가까운가요?”',
           M, 6.1, CW, 0.4, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 51)

    # ── 52. 활용 사례와 생성형 AI ──────────────
    s = D.light(p)
    D.head(s, '9차시  ·  교과서 157~161쪽', '음성 인식 · 자연어 처리의 활용과 생성형 AI',
           '이미 우리 곁에 들어와 있는 여섯 가지 서비스와, 그 뒤에 있는 생성형 AI.')
    uses = [('인공지능 스피커', '사람의 말을 알아듣고 노래 추천 · 날씨 안내 등 적절한 반응을 한다'),
            ('영상 자막 생성', '영상 속 음성을 인식해 텍스트로 만들거나 다른 언어로 번역해 자막을 만든다'),
            ('기계 번역', '한 언어를 다른 언어로 번역한다'),
            ('감정 분석', '텍스트를 분석해 글에 포함된 감정 상태를 파악한다'),
            ('검색 엔진', '검색 문장에 적합한 결과를 보여 준다. 최근엔 문장을 이해하고 추천어까지 제공한다'),
            ('텍스트 생성', '주어진 조건 · 정보를 바탕으로 새로운 텍스트를 생성한다')]
    cw, ch = 3.93, 1.05
    for i, (t, d) in enumerate(uses):
        x = M + (i % 3) * (cw + 0.17)
        y = 2.1 + (i // 3) * (ch + 0.16)
        D.card(s, x, y, cw, ch, C['limeTin2'] if i % 3 == 1 else C['paper'], C['line'])
        D.text(s, t, x + 0.3, y + 0.14, cw - 0.6, 0.32, size=13, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.3, y + 0.5, cw - 0.6, 0.45, size=9.5, color=C['body'], ls=1.25)
    D.card(s, M, 4.5, CW, 0.85, C['charcoal'])
    D.text(s, '생성형 AI  generative AI', M + 0.36, 4.5, 3.4, 0.85, size=12.5, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '딥러닝으로 텍스트 · 이미지 · 음성 · 영상과 같은 콘텐츠를 생성하거나 변환하는 분야.  BERT와 GPT가 그 대표적인 토대다.',
           M + 4.0, 4.5, 7.7, 0.85, size=11.5, color=C['white'], valign='m')
    D.link_btn(s, M, 5.65, 5.95, '활동 ⑫ 클로바 음성 인식 활용하기', 'https://clova.ai/speech')
    D.link_btn(s, M + 6.18, 5.65, 5.95, '활동 ⑬ 인공지능 단어 연상 게임 · 시멘트리스',
               'https://research.google.com/semantris/')
    D.pnum(s, 52)
