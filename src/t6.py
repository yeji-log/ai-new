# -*- coding: utf-8 -*-
"""Ⅱ단원 슬라이드 52~63 : 수행평가 — 티처블 머신으로 AI 만들기"""
import deck as D
from deck import C, F, FN, M, CW, W

TM = 'https://teachablemachine.withgoogle.com/'


def build(p):
    # ── 52. 수행평가 표지 ──────────────────────
    s = D.dark(p)
    D.text(s, 'PERFORMANCE TASK', M, 1.6, CW, 0.32, size=13, bold=True, color=C['lime'],
           valign='m', spc=1.2)
    D.text(s, '수행평가', M, 2.0, 9.5, 0.9, size=44, bold=True, color=C['white'], valign='m')
    D.text(s, '티처블 머신으로 나만의 AI 만들기', M, 2.95, 9.5, 0.75, size=30, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '이미지 · 음성 인식 기반 인공지능 구현 프로젝트', M, 3.85, 9.5, 0.4, size=14,
           color=C['mutedD'], valign='m')
    for i, (n, t, sub) in enumerate([
            ('40점', '배점', '4개 영역 각 10점 · 40% 반영'),
            ('3개+', '클래스 수', '클래스당 데이터 30개 이상'),
            ('4주', '진행', '주제 선정 → 학습 → 테스트 → 보고서')]):
        x, w = M + i * 4.11, 3.85
        D.card(s, x, 4.55, w, 1.35, C['charcoal'], C['lineD'], 0.1)
        D.text(s, n, x + 0.32, 4.75, w - 0.64, 0.45, size=21, bold=True, color=C['lime'],
               font=FN, valign='m')
        D.text(s, t, x + 0.32, 5.22, w - 0.64, 0.3, size=12, bold=True, color=C['white'], valign='m')
        D.text(s, sub, x + 0.32, 5.52, w - 0.64, 0.3, size=10, color=C['mutedD'], valign='m')
    D.text(s, '앞에서 배운 모델 구현 4단계를 그대로 따라간다  ·  문제 정의 → 데이터 수집 · 학습 → 테스트 → 오류 분석',
           M, 6.2, CW, 0.35, size=11, color=C['dim'], valign='m')
    D.pnum(s, 52, True)

    # ── 53. 사전 개념 ① ────────────────────────
    s = D.light(p)
    D.head(s, '사전 개념 ①', '우리가 만들 AI의 정체 — 지도학습 중 “분류”',
           '수행평가에서 만드는 모델이 앞에서 배운 어느 자리에 놓이는지 먼저 확인하자.')
    cw, cy, ch = 5.95, 2.05, 2.05
    D.card(s, M, cy, cw, ch, C['paper'], C['line'])
    D.text(s, '전통적 프로그래밍', M + 0.34, cy + 0.22, 4, 0.4, size=15.5, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '인간이 규칙을 전부 짜 준다', M + 0.34, cy + 0.66, cw - 0.68, 0.3, size=11,
           color=C['body'], valign='m')
    D.card(s, M + 0.34, cy + 1.02, cw - 0.68, 0.75, C['white'], C['line'])
    D.text(s, '“빨갛고 둥글면 사과라고 출력해!”', M + 0.34, cy + 1.02, cw - 0.68, 0.75,
           size=12, bold=True, color=C['charcoal'], align='c', valign='m')
    x2 = M + cw + 0.23
    D.card(s, x2, cy, cw, ch, C['limeTin2'], C['line'])
    D.text(s, '인공지능 (기계학습)', x2 + 0.34, cy + 0.22, 4, 0.4, size=15.5, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '데이터와 정답을 주면 규칙을 스스로 찾는다', x2 + 0.34, cy + 0.66, cw - 0.68, 0.3,
           size=11, color=C['body'], valign='m')
    D.card(s, x2 + 0.34, cy + 1.02, cw - 0.68, 0.75, C['lime'])
    D.text(s, '“이 사진 100장이 ‘사과’야.  공통점은 네가 알아서 찾아!”',
           x2 + 0.34, cy + 1.02, cw - 0.68, 0.75, size=12, bold=True, color=C['ink'],
           align='c', valign='m')
    D.card(s, M, 4.4, CW, 0.62, C['charcoal'])
    D.text(s, '우리 프로젝트  =  지도학습(Supervised Learning) 중  분류(Classification)',
           M, 4.4, CW, 0.62, size=14, bold=True, color=C['lime'], align='c', valign='m')
    steps = [('1', '정답표(클래스)를 붙인\n데이터를 모은다'),
             ('2', '데이터를 학습시켜\n모델을 만든다'),
             ('3', '새로운 데이터가\n어느 클래스인지 분류')]
    sw = 3.93
    for i, (n, t) in enumerate(steps):
        x = M + i * (sw + 0.17)
        D.card(s, x, 5.2, sw, 1.15, C['paper'], C['line'])
        D.chip(s, x + 0.3, 5.4, n, 0.4, 13)
        D.text(s, t, x + 0.85, 5.2, sw - 1.15, 1.15, size=12, bold=True, color=C['charcoal'],
               valign='m', ls=1.25)
        if i < 2:
            D.text(s, '→', x + sw - 0.02, 5.2, 0.19, 1.15, size=15, bold=True,
                   color=C['muted'], font=FN, align='c', valign='m')
    D.pnum(s, 53)

    # ── 54. 사전 개념 ② GIGO ───────────────────
    s = D.light(p)
    D.head(s, '사전 개념 ②', 'GIGO — 쓰레기를 넣으면 쓰레기가 나온다',
           'Garbage In, Garbage Out.  인공지능의 성능은 알고리즘보다 데이터의 질이 결정한다.')
    D.card(s, M, 2.05, CW, 0.72, C['charcoal'])
    D.text(s, '질 나쁜 데이터를 학습시키면 결과물도 엉망이 된다.  “좋은 데이터”가 곧 좋은 모델이다.',
           M + 0.4, 2.05, 11.3, 0.72, size=13, bold=True, color=C['white'], valign='m')
    D.text(s, '좋은 데이터의 조건', M, 3.0, 5, 0.34, size=14, bold=True, color=C['limeDeep'], valign='m')
    conds = [('1', '충분한 양', '클래스당 최소 30개 이상',
              '수행평가 기준은 클래스당 30개 이상이다. 개수가 적으면 우연한 특징을 규칙으로 착각한다.'),
             ('2', '명확한 특징', '흐릿하거나 배경이 복잡한 사진 ✕',
              '대상이 화면에서 잘 보여야 한다. 배경이 지나치게 복잡하면 AI가 무엇을 봐야 할지 헷갈린다.'),
             ('3', '고른 분포', '클래스는 3개 이상, 비슷한 개수로',
              '한 클래스만 200장, 다른 클래스는 20장이면 많은 쪽으로 치우쳐 예측한다.')]
    cw, gy, ch = 3.93, 3.45, 2.35
    for i, (n, t, rule, d) in enumerate(conds):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, C['limeTin2'] if i == 1 else C['paper'], C['line'])
        D.chip(s, x + 0.3, gy + 0.26, n, 0.42, 13)
        D.text(s, t, x + 0.85, gy + 0.24, cw - 1.15, 0.46, size=15.5, bold=True,
               color=C['charcoal'], valign='m')
        D.card(s, x + 0.3, gy + 0.82, cw - 0.6, 0.5, C['white'], C['line'])
        D.text(s, rule, x + 0.3, gy + 0.82, cw - 0.6, 0.5, size=10.5, bold=True,
               color=C['limeDeep'], align='c', valign='m')
        D.text(s, d, x + 0.3, gy + 1.45, cw - 0.6, 0.8, size=10.5, color=C['body'], ls=1.3)
    D.text(s, '[발문]  “여러분이 모을 데이터 30장, 어디서 어떻게 찍을 계획인가요?”',
           M, 6.05, CW, 0.4, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 54)

    # ── 55. 사전 개념 ③ 편향성 ─────────────────
    s = D.light(p)
    D.head(s, '사전 개념 ③  ★ 보고서 필수', '인공지능의 착각 — 데이터 편향성(Bias)',
           '특정 한쪽으로 치우친 데이터만 학습해서, 조금만 다른 상황이 주어지면 AI가 엉뚱한 답을 내놓는 현상')
    D.card(s, M, 2.1, 7.35, 2.05, C['charcoal'])
    D.text(s, '과적합 (Overfitting)', M + 0.34, 2.3, 4, 0.34, size=13.5, bold=True,
           color=C['lime'], valign='m')
    D.text(s, '“문제집 1페이지만 100번 풀어서 답을 다 외웠어. 그런데 실제 시험에 숫자만 살짝 바뀐 응용문제가 나오면 풀 수 있을까?\n\nAI도 똑같아. 정면 사진만 100장 학습시키면, 안경을 쓰거나 옆모습을 보여 주면 절대 못 맞춰.”',
           M + 0.34, 2.7, 6.7, 1.3, size=11.5, color=C['white'], ls=1.4)
    x2 = M + 7.58
    D.card(s, x2, 2.1, 4.55, 2.05, C['paper'], C['line'])
    D.text(s, '편향된 데이터의 예', x2 + 0.3, 2.3, 3.5, 0.34, size=13.5, bold=True,
           color=C['charcoal'], valign='m')
    D.bullets(s, ['모두 같은 책상 위에서 찍은 사진',
                  '전부 낮에 밝은 곳에서만 촬영',
                  '한 사람의 목소리만 녹음',
                  '항상 같은 각도 · 같은 거리'],
              x2 + 0.3, 2.72, 3.95, 1.25, size=11, sa=6, ls=1.2)
    D.text(s, '해결 방법  =  데이터의 다양성', M, 4.4, 6, 0.36, size=14, bold=True,
           color=C['limeDeep'], valign='m')
    ways = ['밝은 곳 / 어두운 곳', '가까이 / 멀리', '정면 / 옆면 / 기울여서', '배경을 바꿔 가며', '안경 · 마스크 등 변화']
    ww = (CW - 0.4 * 4) / 5
    for i, t in enumerate(ways):
        x = M + i * (ww + 0.4)
        D.card(s, x, 4.85, ww, 0.85, C['lime'] if i % 2 == 0 else C['limeTin2'],
               None if i % 2 == 0 else C['line'])
        D.text(s, t, x + 0.1, 4.85, ww - 0.2, 0.85, size=11.5, bold=True,
               color=C['ink'] if i % 2 == 0 else C['charcoal'], align='c', valign='m', ls=1.2)
    D.card(s, M, 5.95, CW, 0.72, C['paper'], C['line'])
    D.text(s, '보고서 연결', M + 0.36, 5.95, 1.8, 0.72, size=11.5, bold=True,
           color=C['limeDeep'], valign='m')
    D.text(s, '4번 문항(오류 분석)에서 “왜 틀렸는가”를 설명할 때, 이 편향성 개념을 반드시 근거로 사용한다.',
           M + 2.25, 5.95, 9.45, 0.72, size=12, color=C['body'], valign='m')
    D.pnum(s, 55)

    # ── 56. 사전 개념 ④ 새로운 데이터 ──────────
    s = D.light(p)
    D.head(s, '사전 개념 ④', '왜 “새로운 데이터”로 테스트해야 할까?',
           '앞에서 배운 훈련 데이터와 테스트 데이터의 구분이, 수행평가에서 그대로 채점 기준이 된다.')
    cw, cy, ch = 5.95, 2.1, 1.85
    boxes = [('훈련(Train) 데이터', 'AI를 가르칠 때 사용한 데이터', '= 공부할 때 푼 기출문제', C['paper']),
             ('테스트(Test) 데이터', 'AI가 한 번도 본 적 없는 데이터', '= 실전 시험 문제', C['lime'])]
    for i, (t, d, note, fill) in enumerate(boxes):
        x = M + i * (cw + 0.23)
        D.card(s, x, cy, cw, ch, fill, None if fill == C['lime'] else C['line'])
        D.text(s, t, x + 0.34, cy + 0.22, cw - 0.68, 0.42, size=16, bold=True,
               color=C['charcoal'] if fill != C['lime'] else C['ink'], valign='m')
        D.text(s, d, x + 0.34, cy + 0.7, cw - 0.68, 0.34, size=12,
               color=C['body'] if fill != C['lime'] else C['olive'], valign='m')
        D.card(s, x + 0.34, cy + 1.1, cw - 0.68, 0.55, C['white'])
        D.text(s, note, x + 0.34, cy + 1.1, cw - 0.68, 0.55, size=12.5, bold=True,
               color=C['limeDeep'], align='c', valign='m')
    D.card(s, M, 4.2, 7.35, 1.65, C['charcoal'])
    D.text(s, '선생님의 일침', M + 0.34, 4.38, 3, 0.34, size=13, bold=True, color=C['lime'], valign='m')
    D.text(s, '“학습시킬 때 썼던 사진을 웹캠에 그대로 다시 보여 주면서 ‘100% 맞췄다!’라고 하는 건, 답지를 보고 시험을 치는 것과 같아.\n진짜 성능을 보려면 한 번도 안 보여 준 친구를 앉히거나, 완전히 다른 조명에서 테스트해 봐야 해!”',
           M + 0.34, 4.75, 6.7, 0.95, size=11.5, color=C['white'], ls=1.4)
    x2 = M + 7.58
    D.card(s, x2, 4.2, 4.55, 1.65, C['limeTin2'], C['line'])
    D.text(s, '테스트 체크리스트', x2 + 0.3, 4.38, 3.5, 0.34, size=13, bold=True,
           color=C['charcoal'], valign='m')
    for i, t in enumerate(['학습에 쓰지 않은 새 데이터인가?', '조명 · 배경 · 각도를 바꿔 봤는가?',
                           '다른 사람으로도 시험해 봤는가?', '결과(정확도 · 확률)를 기록했는가?']):
        y = 4.78 + i * 0.27
        D.card(s, x2 + 0.3, y + 0.05, 0.16, 0.16, C['white'], C['muted'], 0.04)
        D.text(s, t, x2 + 0.58, y, 3.7, 0.26, size=10, color=C['body'], valign='m')
    D.text(s, '이 네 가지를 지켰다는 증거(캡처)가 보고서 3번 문항의 채점 근거가 된다.',
           M, 6.1, CW, 0.4, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 56)

    # ── 57. MINI LAB 편향 체험 ─────────────────
    s = D.actbg(p)
    D.head(s, 'MINI LAB  ·  10분', '일부러 틀리게 만들어 보는 편향 체험',
           '티처블 머신으로 아주 단순한 모델을 함께 만들어 보며, 편향성을 직접 겪어 보자.')
    steps = [('1', '클래스 2개 만들기', '[오른손 들기] / [가만히 있기]\n두 개의 클래스를 만든다.'),
             ('2', '일부러 편향되게 학습', '“오른손을 들고 + 눈을 감은”\n사진만 50장 찍어 학습시킨다.'),
             ('3', '이상하게 테스트하기', '가만히 서서 눈만 감아 보라고\n지시한 뒤 결과를 확인한다.'),
             ('4', '결과 확인', 'AI는 가만히 서 있는데도 “오른손 들기”라고\n100% 확신하며 오작동한다.')]
    cw, gy, ch = 2.92, 2.15, 2.0
    for i, (n, t, d) in enumerate(steps):
        x = M + i * (cw + 0.15)
        D.card(s, x, gy, cw, ch, C['white'], C['line'])
        D.chip(s, x + 0.28, gy + 0.24, n, 0.4, 13)
        D.text(s, t, x + 0.8, gy + 0.22, cw - 1.05, 0.44, size=12.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.28, gy + 0.82, cw - 0.56, 0.95, size=10.5, color=C['body'], ls=1.3)
        if i < 3:
            D.text(s, '→', x + cw - 0.02, gy, 0.19, ch, size=15, bold=True, color=C['muted'],
                   font=FN, align='c', valign='m')
    D.card(s, M, 4.45, 7.35, 1.5, C['charcoal'])
    D.text(s, '원인 분석 발문', M + 0.34, 4.63, 3, 0.34, size=13, bold=True, color=C['lime'], valign='m')
    D.text(s, '“왜 AI가 틀렸을까?”\n— 우리는 ‘오른손’을 가르치려 했지만, AI는 사진 속 공통점인 ‘눈을 감은 것’을 정답의 기준으로 착각했기 때문이야!',
           M + 0.34, 5.0, 6.7, 0.8, size=11.5, color=C['white'], ls=1.4)
    x2 = M + 7.58
    D.card(s, x2, 4.45, 4.55, 1.5, C['lime'])
    D.text(s, '이 실습을 거치면', x2 + 0.3, 4.63, 3.5, 0.34, size=13, bold=True,
           color=C['ink'], valign='m')
    D.text(s, '“아, 내 데이터가 한쪽으로 치우쳐 있구나.\n이러면 나중에 오류가 나겠네?”라고\n스스로 판단할 수 있게 된다.',
           x2 + 0.3, 5.0, 3.95, 0.8, size=11, color=C['olive'], ls=1.4)
    D.link_btn(s, M, 6.1, 5.95, '티처블 머신 열기', TM)
    D.text(s, '로그인 없이 사용할 수 있다.  결과 모델은 [모델 내보내기]로 공유 링크를 만든다.',
           M + 6.18, 6.1, 5.95, 0.44, size=10.5, color=C['body'], valign='m')
    D.pnum(s, 57)

    # ── 58. 수행평가 안내 ──────────────────────
    s = D.actbg(p)
    D.head(s, 'PERFORMANCE TASK', '수행평가 안내 — 나만의 AI 만들기',
           '이미지 분류와 음성 분류 중 주제에 맞는 하나를 선택해 모델을 만들고, 검증한 뒤 보고서로 정리한다.')
    D.card(s, M, 2.05, CW, 0.68, C['charcoal'])
    D.text(s, '필수 조건',  M + 0.36, 2.05, 1.4, 0.68, size=11.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '클래스 3개 이상   ·   클래스당 데이터 30개 이상   ·   학습에 쓰지 않은 새로운 데이터로 테스트   ·   모델 공유 링크 제출',
           M + 1.85, 2.05, 9.85, 0.68, size=12, bold=True, color=C['white'], valign='m')
    cw, cy, ch = 5.95, 2.95, 1.95
    topics = [('이미지 프로젝트 주제 예시',
               ['자세 알리미 — 바른 자세 / 거북목 / 턱 괴기', '분리수거 도우미 — 캔 / 플라스틱 / 종이',
                '마스크 · 안전모 착용 상태 확인', '교실 물건 분류'], C['white']),
              ('음성 프로젝트 주제 예시',
               ['교실 소음 경보기 — 백색소음 / 학업 소음 / 큰 소음', '음성 명령 스위치 — 켜기 / 끄기 / 대기',
                '악기 소리나 동물 소리 분류', '가족 목소리 구분하기'], C['white'])]
    for i, (t, its, fill) in enumerate(topics):
        x = M + i * (cw + 0.23)
        D.card(s, x, cy, cw, ch, fill, C['line'])
        D.text(s, t, x + 0.32, cy + 0.2, cw - 0.64, 0.36, size=14, bold=True,
               color=C['charcoal'], valign='m')
        D.bullets(s, its, x + 0.32, cy + 0.64, cw - 0.64, 1.2, size=11, sa=6, ls=1.2)
    steps = [('STEP 1', '주제 선정 · 데이터 수집 계획'), ('STEP 2', '데이터 수집 · 모델 학습'),
             ('STEP 3', '새 데이터로 테스트 · 오류 분석'), ('STEP 4', '보고서 작성')]
    sw = 2.92
    for i, (n, t) in enumerate(steps):
        x = M + i * (sw + 0.15)
        D.card(s, x, 5.15, sw, 1.0, C['lime'] if i == 3 else C['white'], None if i == 3 else C['line'])
        D.pill(s, x + 0.24, 5.32, 1.1, 0.32, n, 9.5, C['ink'] if i == 3 else C['limeTin2'],
               C['lime'] if i == 3 else C['limeDeep'])
        D.text(s, t, x + 0.24, 5.74, sw - 0.48, 0.32, size=11, bold=True,
               color=C['charcoal'] if i != 3 else C['ink'], valign='m')
        if i < 3:
            D.text(s, '→', x + sw - 0.02, 5.15, 0.19, 1.0, size=14, bold=True,
                   color=C['muted'], font=FN, align='c', valign='m')
    D.text(s, '제출물  ·  보고서 파일 + 모델 공유 링크 (리로스쿨에 최종 제출)',
           M, 6.35, CW, 0.36, size=11.5, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 58)

    # ── 59. 티처블 머신 사용 가이드 ────────────
    s = D.light(p)
    D.head(s, 'HOW TO', '티처블 머신 사용 가이드',
           'teachablemachine.withgoogle.com  —  로그인 없이 사용 가능. 결과 모델은 [모델 내보내기]로 공유 링크를 만든다.')
    cw, cy, ch = 5.95, 2.05, 2.85
    guides = [('이미지 프로젝트',
               ['[이미지 프로젝트] – [표준 이미지 모델] 선택',
                'Class 이름을 정확한 라벨로 입력  (예: can, plastic)',
                '웹캠 촬영 또는 이미지 파일 업로드 — 클래스당 30장 이상',
                '각도 · 거리 · 배경 · 조명을 바꿔 가며 촬영할 것',
                '[모델 학습시키기] 후 학습 완료 화면을 캡처해 둘 것'], C['paper']),
              ('오디오(음성) 프로젝트',
               ['[오디오 프로젝트] 선택',
                'Background Noise(배경 소음)를 20초 이상 먼저 녹음 — 필수',
                '클래스마다 2초 샘플을 녹음 — 클래스당 30개 이상',
                '목소리 크기 · 빠르기 · 사람을 다르게 녹음할 것',
                '[모델 학습시키기] 후 학습 완료 화면을 캡처해 둘 것'], C['limeTin2'])]
    for i, (t, its, fill) in enumerate(guides):
        x = M + i * (cw + 0.23)
        D.card(s, x, cy, cw, ch, fill, C['line'])
        D.text(s, t, x + 0.34, cy + 0.22, cw - 0.68, 0.42, size=16, bold=True,
               color=C['charcoal'], valign='m')
        D.bullets(s, its, x + 0.34, cy + 0.76, cw - 0.68, 1.9, size=11.5, sa=8, ls=1.25)
    D.card(s, M, 5.1, CW, 1.05, C['charcoal'])
    D.text(s, '링크 제출', M + 0.36, 5.28, 1.6, 0.32, size=12.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '[모델 내보내기] → “Tensorflow.js” 선택 → 아래쪽 [모델 업로드] 클릭 → 생성된 공유 링크를 복사해 보고서에 붙여넣는다.\n친구의 얼굴 · 목소리를 쓸 때는 반드시 동의를 받을 것.',
           M + 0.36, 5.6, 11.4, 0.5, size=11, color=C['white'], ls=1.35)
    D.link_btn(s, M, 6.35, 4.2, '티처블 머신 열기', TM)
    D.pnum(s, 59)

    # ── 60. 보고서 작성 문항 ───────────────────
    s = D.light(p)
    D.head(s, 'REPORT', '최종 보고서 작성 문항',
           '주제 · 학번 · 이름을 첫 줄에 기재한다. 네 문항은 모델 구현 4단계와 그대로 대응한다.')
    qs = [('1.', '문제 정의 및 기획',
           ['1-1  누구를 위한, 어떤 문제를 해결하는 모델인가',
            '1-2  문제 상황을 2문장 이상으로 서술',
            '1-3  클래스 3개 이상과 각 클래스의 분류 기준']),
          ('2.', '데이터 수집 및 학습',
           ['2-1  각 클래스별 데이터를 어떻게 수집했는가',
            '2-2  클래스별 수량 표  (각 30개 이상)',
            '2-3  학습 완료 화면 캡처 첨부 — 클래스와 수량이 보이게']),
          ('3.', '모델 테스트 및 검증',
           ['3-1  모델 공유 링크(URL) — 정상 작동 확인',
            '3-2  새로운 데이터 테스트  (권장: 3개 이상)',
            '        무엇으로 테스트했는지 서술 + 결과 캡처']),
          ('4.', '오류 분석 및 개선',
           ['4-1  실패 사례 1가지 이상 구체적으로 기재',
            '4-2  원인을 3문장 이상 분석 — 편향성 · 환경 등',
            '4-3  실현 가능한 개선 방안 작성'])]
    cw, cy, ch = 5.95, 2.05, 1.9
    for i, (n, t, its) in enumerate(qs):
        x = M + (i % 2) * (cw + 0.23)
        y = cy + (i // 2) * (ch + 0.18)
        D.card(s, x, y, cw, ch, C['limeTin2'] if i in (0, 3) else C['paper'], C['line'])
        D.text(s, n, x + 0.32, y + 0.18, 0.45, 0.36, size=15, bold=True, color=C['limeMid'],
               font=FN, valign='m')
        D.text(s, t, x + 0.82, y + 0.18, cw - 1.14, 0.36, size=14.5, bold=True,
               color=C['charcoal'], valign='m')
        D.bullets(s, its, x + 0.32, y + 0.68, cw - 0.64, 1.05, size=10.5, bullet=False,
                  sa=5, ls=1.2)
    D.card(s, M, 6.05, CW, 0.68, C['charcoal'])
    D.text(s, '제출물', M + 0.36, 6.05, 1.1, 0.68, size=11.5, bold=True, color=C['lime'], valign='m')
    D.text(s, '보고서 파일  +  모델 공유 링크  (리로스쿨에 최종 제출)     ※ 링크가 열리지 않으면 3번 문항은 0점 처리된다.',
           M + 1.55, 6.05, 10.15, 0.68, size=11.5, color=C['white'], valign='m')
    D.pnum(s, 60)

    # ── 61. 평가 기준 루브릭 ───────────────────
    s = D.actbg(p)
    D.head(s, 'RUBRIC', '평가 기준 — 40점 (40% 반영)',
           '이미지 · 음성 인식 기반 AI 구현 프로젝트  ·  4개 영역 각 10점')
    areas = [('1. 문제 정의 및 기획',
              ['AI 모델의 주 사용 대상을 구체적으로 설정하였는가',
               '해결하고자 하는 문제 상황을 2문장 이상 작성하였는가',
               '분류할 클래스의 기준을 명시하였는가']),
             ('2. 데이터 수집 및 학습',
              ['분류 클래스를 3개 이상 설정하였는가',
               '각 클래스별로 30장 이상 수집한 캡처본이 있는가',
               '학습이 완료된 화면 캡처본이 있는가']),
             ('3. 모델 테스트 및 검증',
              ['제출한 공유 링크가 정상적으로 열리고 작동하는가',
               '새로운 데이터 모델에 대한 설명을 작성하였는가',
               '학습에 쓰지 않은 새 데이터로 테스트한 캡처본이 있는가']),
             ('4. 오류 분석 및 개선',
              ['인식에 실패한 오작동 사례를 1가지 이상 작성하였는가',
               '오류 · 한계의 원인을 3문장 이상 서술하였는가',
               '모델 성능의 개선 방안을 작성하였는가'])]
    cw, gy, ch = 2.92, 2.15, 2.75
    for i, (t, its) in enumerate(areas):
        x = M + i * (cw + 0.15)
        D.card(s, x, gy, cw, ch, C['white'], C['line'])
        D.text(s, t, x + 0.26, gy + 0.2, cw - 1.08, 0.4, size=10.5, bold=True,
               color=C['charcoal'], valign='m')
        D.pill(s, x + cw - 0.98, gy + 0.24, 0.72, 0.32, '10점', 9.5, C['lime'], C['ink'])
        D.bullets(s, its, x + 0.26, gy + 0.72, cw - 0.52, 1.85, size=10, sa=8, ls=1.25)
    D.text(s, '배점 방식', M, 5.15, 3, 0.34, size=13, bold=True, color=C['limeDeep'], valign='m')
    scores = [('모두 만족', '10점', C['lime']), ('2개 만족', '8점', C['limeTin2']),
              ('1개 만족', '6점', C['white']), ('모두 미만족', '4점', C['white']),
              ('미제출 · 백지', '2점', C['white'])]
    sw = (CW - 0.4 * 4) / 5
    for i, (t, pt, fill) in enumerate(scores):
        x = M + i * (sw + 0.4)
        D.card(s, x, 5.55, sw, 0.9, fill, None if fill == C['lime'] else C['line'])
        D.text(s, t, x, 5.65, sw, 0.3, size=10.5, bold=True, color=C['charcoal'],
               align='c', valign='m')
        D.text(s, pt, x, 5.95, sw, 0.4, size=16, bold=True,
               color=C['ink'] if fill == C['lime'] else C['limeDeep'], font=FN,
               align='c', valign='m')
    D.pnum(s, 61)

    # ── 62. 예시 보고서 ① 자세 알리미 ──────────
    s = D.light(p)
    D.head(s, 'EXAMPLE ①  ·  이미지 인식', '예시 보고서 — 「자세 알리미」',
           '어떤 수준으로 써야 만점인지, 완성된 보고서로 확인해 보자.')
    D.card(s, M, 2.05, 5.95, 2.15, C['paper'], C['line'])
    D.text(s, '1. 문제 정의 및 기획', M + 0.32, 2.23, 4, 0.34, size=13, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '대상 — 장시간 책상에 앉아 컴퓨터 · 스마트폰을 쓰는 학생과 직장인의 거북목 예방',
           M + 0.32, 2.6, 5.31, 0.45, size=10.5, color=C['body'], ls=1.25)
    D.text(s, '클래스 3개', M + 0.32, 3.1, 2, 0.28, size=11, bold=True, color=C['limeDeep'], valign='m')
    D.bullets(s, ['바른 자세 — 허리를 펴고 모니터와 적정 거리',
                  '거북목 자세 — 목을 앞으로 빼고 등이 굽은 상태',
                  '턱을 괸 자세 — 엎드리거나 손으로 턱을 괸 상태'],
              M + 0.32, 3.42, 5.31, 0.7, size=10, sa=3, ls=1.2)
    x2 = M + 6.18
    D.card(s, x2, 2.05, 5.95, 2.15, C['limeTin2'], C['line'])
    D.text(s, '2 · 3. 데이터 수집 · 테스트', x2 + 0.32, 2.23, 4.5, 0.34, size=13, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '수집 — 웹캠으로 바른 자세와 나쁜 자세를 번갈아 촬영',
           x2 + 0.32, 2.58, 5.31, 0.3, size=10.5, color=C['body'], valign='m')
    data = [('바른 자세', '65개'), ('거북목 자세', '70개'), ('턱을 괸 자세', '60개')]
    dw = (5.95 - 0.64 - 0.24) / 3
    for i, (t, n) in enumerate(data):
        x = x2 + 0.32 + i * (dw + 0.12)
        D.card(s, x, 2.95, dw, 0.72, C['white'], C['line'])
        D.text(s, t, x, 3.02, dw, 0.28, size=10, color=C['body'], align='c', valign='m')
        D.text(s, n, x, 3.3, dw, 0.32, size=14, bold=True, color=C['limeDeep'], font=FN,
               align='c', valign='m')
    D.text(s, '테스트 — 옆자리 친구를 앉혀 3가지 자세를 새롭게 촬영해 검증',
           x2 + 0.32, 3.75, 5.31, 0.35, size=10.5, color=C['body'], valign='m')
    D.text(s, '4. 오류 분석 및 개선 방안', M, 4.4, 6, 0.34, size=13.5, bold=True,
           color=C['limeDeep'], valign='m')
    rows = [('실패 사례', '안경 · 마스크를 쓴 친구가 바른 자세를 취해도 거북목과 50:50으로 흔들림. 뒤로 사람이 지나가면 인식률 급락'),
            ('원인', '내 얼굴 데이터만 학습해 다른 사람 특징에 혼란 + 수집 때는 배경이 비어 있었으나 테스트 때 배경이 복잡해짐'),
            ('개선 방안', '안경 · 마스크를 쓴 친구 등 3명 이상 추가 촬영, 사람이 지나다니는 복잡한 배경도 의도적으로 학습에 포함')]
    for i, (t, d) in enumerate(rows):
        y = 4.8 + i * 0.6
        D.card(s, M, y, CW, 0.52, C['charcoal'] if i == 2 else C['paper'],
               None if i == 2 else C['line'])
        D.text(s, t, M + 0.32, y, 1.5, 0.52, size=11, bold=True,
               color=C['lime'] if i == 2 else C['limeDeep'], valign='m')
        D.text(s, d, M + 2.0, y, 9.85, 0.52, size=10.5,
               color=C['white'] if i == 2 else C['body'], valign='m')
    D.pnum(s, 62)

    # ── 63. 예시 보고서 ② 교실 소음 경보기 ─────
    s = D.light(p)
    D.head(s, 'EXAMPLE ②  ·  음성 인식', '예시 보고서 — 「교실 소음 경보기」',
           '음성 프로젝트는 어떤 식으로 쓰면 좋을까?')
    D.card(s, M, 2.05, 5.95, 2.15, C['paper'], C['line'])
    D.text(s, '1. 문제 정의 및 기획', M + 0.32, 2.23, 4, 0.34, size=13, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '대상 — 자습이나 쉬는 시간에 조용히 공부하고 싶은 학생. 일상적 학업 소음과 방해되는 소음을 AI가 구별해 경고',
           M + 0.32, 2.6, 5.31, 0.45, size=10.5, color=C['body'], ls=1.25)
    D.text(s, '클래스 3개', M + 0.32, 3.1, 2, 0.28, size=11, bold=True, color=C['limeDeep'], valign='m')
    D.bullets(s, ['교실 백색소음 — 공기 소리, 에어컨 · 선풍기 소리',
                  '학업 소음 — 책장 넘기는 소리, 필기 소리, 속삭임',
                  '방해되는 큰 소음 — 고함, 의자 끄는 소리, 책상 치는 소리'],
              M + 0.32, 3.42, 5.31, 0.7, size=10, sa=3, ls=1.2)
    x2 = M + 6.18
    D.card(s, x2, 2.05, 5.95, 2.15, C['limeTin2'], C['line'])
    D.text(s, '2 · 3. 데이터 수집 · 테스트', x2 + 0.32, 2.23, 4.5, 0.34, size=13, bold=True,
           color=C['charcoal'], valign='m')
    D.text(s, '수집 — 태블릿 녹음 앱으로 교실 소리를 현장 녹음 후 1초 단위로 잘라 업로드',
           x2 + 0.32, 2.58, 5.31, 0.3, size=10.5, color=C['body'], valign='m')
    data = [('교실 백색소음', '90개'), ('학업 소음', '85개'), ('방해되는 큰 소음', '76개')]
    dw = (5.95 - 0.64 - 0.24) / 3
    for i, (t, n) in enumerate(data):
        x = x2 + 0.32 + i * (dw + 0.12)
        D.card(s, x, 2.95, dw, 0.72, C['white'], C['line'])
        D.text(s, t, x, 3.02, dw, 0.28, size=9, color=C['body'], align='c', valign='m')
        D.text(s, n, x, 3.3, dw, 0.32, size=14, bold=True, color=C['limeDeep'], font=FN,
               align='c', valign='m')
    D.text(s, '테스트 — 교실이 아닌 스터디카페로 이동해 의자 끄는 소리 · 속삭임으로 검증',
           x2 + 0.32, 3.75, 5.31, 0.35, size=10.5, color=C['body'], valign='m')
    D.text(s, '4. 오류 분석 및 개선 방안', M, 4.4, 6, 0.34, size=13.5, bold=True,
           color=C['limeDeep'], valign='m')
    rows = [('실패 사례', '마이크 옆에서 작게 속삭인 소리를 「방해되는 큰 소음」으로 오분류. 창밖 오토바이 소리는 인식률 30% 이하'),
            ('원인', '교실에서는 멀리서 나는 소리를 큰 소음으로 학습시켜 마이크와의 거리 차이에 취약 + 실외 유입 소음 데이터가 아예 없었음'),
            ('개선 방안', '같은 소리를 10cm · 1m · 3m 등 다양한 거리에서 녹음해 클래스당 50개 이상 보완, 사이렌 · 오토바이 등 외부 소음도 추가 학습')]
    for i, (t, d) in enumerate(rows):
        y = 4.8 + i * 0.6
        D.card(s, M, y, CW, 0.52, C['charcoal'] if i == 2 else C['paper'],
               None if i == 2 else C['line'])
        D.text(s, t, M + 0.32, y, 1.5, 0.52, size=11, bold=True,
               color=C['lime'] if i == 2 else C['limeDeep'], valign='m')
        D.text(s, d, M + 2.0, y, 9.85, 0.52, size=10.5,
               color=C['white'] if i == 2 else C['body'], valign='m')
    D.pnum(s, 63)
