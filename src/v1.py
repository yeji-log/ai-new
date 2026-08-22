# -*- coding: utf-8 -*-
"""Ⅳ단원 슬라이드 1~8 : 도입 + 01 지속가능발전목표와 인공지능 + 02 섹션 표지"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 1. 타이틀 ──────────────────────────────
    s = D.dark(p)
    D.text(s, '고등학교 인공지능 기초  ·  Ⅳ단원', M, 1.55, CW, 0.3, size=13, bold=True,
           color=C['lime'], valign='m', spc=1.2)
    D.text(s, '인공지능 프로젝트', M, 1.95, 10.5, 1.15, size=50, bold=True, color=C['white'], valign='m')
    D.text(s, '지속가능발전목표(SDGs)를 인공지능으로 해결하는, 나만의 프로젝트를 설계하고 완성한다',
           M, 3.15, 11.0, 0.4, size=14.5, color=C['mutedD'], valign='m')
    for i, (n, t, sub) in enumerate([
            ('01', '지속가능발전목표와 인공지능', 'SDGs 17개 목표 · 인류의 문제 · AI 해결 사례'),
            ('02', '인공지능 프로젝트', 'PBL 5단계 · 회귀 모델 실습 · 보고서 작성')]):
        x, w = M + i * 6.16, 5.9
        D.card(s, x, 4.15, w, 1.5, C['charcoal'], C['lineD'], 0.1)
        D.chip(s, x + 0.32, 4.45, n, 0.4, 13)
        D.text(s, t, x + 0.85, 4.42, w - 1.1, 0.4, size=16, bold=True, color=C['white'], valign='m')
        D.text(s, sub, x + 0.32, 4.98, w - 0.64, 0.5, size=10.5, color=C['mutedD'], ls=1.2)
    D.text(s, '교과서 200~225쪽  ·  총 5차시 구성', M, 6.15, CW, 0.32, size=11, color=C['dim'], valign='m')

    # ── 2. 단원 지도 ───────────────────────────
    s = D.light(p)
    D.head(s, 'OVERVIEW', '이 단원에서 무엇을 배울까?',
           '인공지능이 다양한 분야와 융합하여 새로운 가치를 창출할 수 있다는 점을 인식하고, 인류가 직면해 있는 문제를 인공지능을 활용하여 해결할 수 있는 능력을 기를 수 있다.')
    secs = [('01', '지속가능발전목표와 인공지능', '200~203쪽',
             ['지속가능발전목표(SDGs) — 17개 목표, 169개 세부 목표',
              '통계로 보는 우리나라가 직면한 문제', '인공지능으로 SDGs 문제를 해결한 사례',
              '프로젝트 주제를 SDGs와 연결해 보기']),
            ('02', '인공지능 프로젝트', '204~225쪽',
             ['프로젝트 기반 학습(PBL)과 인공지능 프로젝트 5단계',
              '건물 에너지 효율성 예측 모델 — 파이썬 · 오렌지 실습',
              '모델의 윤리적 · 사회적 영향력 평가',
              '프로젝트 보고서 작성과 창의 · 융합 · 코딩 프로젝트'])]
    cw, gy, ch = 5.95, 2.2, 2.75
    for i, (n, t, pg, its) in enumerate(secs):
        x = M + i * (cw + 0.23)
        D.card(s, x, gy, cw, ch, C['paper'], C['line'])
        D.chip(s, x + 0.3, gy + 0.28, n)
        D.text(s, t, x + 0.85, gy + 0.25, cw - 1.15, 0.48, size=16, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, '교과서 ' + pg, x + 0.3, gy + 0.78, cw - 0.6, 0.26, size=9.5,
               color=C['muted'], valign='m')
        D.bullets(s, its, x + 0.3, gy + 1.12, cw - 0.6, 1.5, size=11, sa=7, ls=1.2)
    D.text(s, '차시 흐름', M, 5.15, 2, 0.3, size=11, bold=True, color=C['limeDeep'], valign='m')
    steps = ['1차시\nSDGs와 AI 해결 사례', '2차시\n문제 정의 · 계획서 · 데이터 수집',
             '3차시\n전처리 · 모델 생성', '4차시\n모델 평가 · 활용(파이썬 · 오렌지)',
             '5차시\n보고서 · 창의융합 프로젝트']
    sw = 2.31
    for i, t in enumerate(steps):
        x = M + i * (sw + 0.1)
        D.card(s, x, 5.5, sw, 0.9, C['limeTin2'] if i == 4 else (C['paper'] if i % 2 else C['white']), C['line'])
        D.text(s, t, x + 0.1, 5.5, sw - 0.2, 0.9, size=10, color=C['charcoal'],
               align='c', valign='m', ls=1.2)
    D.text(s, '성취기준  ·  지속가능발전목표를 해결하기 위한 인공지능 적용 방안을 탐색하고, 협력적 문제 해결 과정을 통해 인공지능 프로젝트를 수행할 수 있다.',
           M, 6.55, CW, 0.35, size=10.5, color=C['muted'], valign='m')
    D.pnum(s, 2)

    # ── 3. 섹션 01 ─────────────────────────────
    s = D.dark(p)
    D.text(s, '01', M, 1.75, 3, 1.6, size=96, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, '지속가능발전목표와 인공지능', M, 3.35, 10.5, 0.85, size=32, bold=True, color=C['white'], valign='m')
    D.text(s, '교과서 200~203쪽  ·  1차시', M, 4.25, 6, 0.35, size=12, color=C['dim'], valign='m')
    D.bullets(s, ['지속가능발전목표(SDGs)란 무엇이고 왜 필요한가',
                  '통계로 보는 우리나라가 직면한 문제 네 가지',
                  '인공지능으로 SDGs 문제를 해결한 사례',
                  '내 프로젝트 주제를 SDGs와 연결해 보기'],
              7.3, 2.4, 5.4, 2.6, size=13, color=C['mutedD'], bullet='▪', sa=12, ls=1.2, valign='m')
    D.text(s, '학습 목표  ·  지속가능발전목표를 해결하기 위해 인공지능을 적용할 수 있는 방안을 탐색하고, 인공지능 프로젝트 활동에 적합한 주제를 도출할 수 있다.',
           M, 5.45, CW, 0.5, size=11.5, color=C['lime'], valign='m', ls=1.2)
    D.pnum(s, 3, True)

    # ── 4. SDGs란 무엇인가 ─────────────────────
    s = D.light(p)
    D.head(s, '1차시  ·  01 지속가능발전목표와 인공지능  ·  교과서 200쪽', '지속가능발전목표(SDGs)란 무엇일까?',
           '지속가능발전은 경제의 성장, 사회의 안정과 통합, 환경의 보전이 균형을 이루는 발전을 뜻한다. SDGs는 빈곤 · 기아 · 불평등 · 기후 변화 등 인류가 직면한 문제를 해결하기 위해 유엔(UN)이 채택한 의제로, 17개 목표와 169개 세부 목표를 담고 있다.')
    areas = [('사람', 'people', '행복한 삶의 질 향상', '① ② ③ ④ ⑤ ⑥'),
             ('번영', 'prosperity', '성장과 지속 가능한 발전', '⑧ ⑨ ⑩ ⑪'),
             ('지구 환경', 'planet', '깨끗하고 자연 친화적 환경', '⑦ ⑫ ⑬ ⑭ ⑮'),
             ('평화 · 협력', 'peace · partnership', '지구촌 평화와 협력', '⑯ ⑰')]
    cw, ch = 2.92, 1.95
    for i, (t, en, d, goals) in enumerate(areas):
        x = M + i * (cw + 0.15)
        D.card(s, x, 2.15, cw, ch, C['limeTin2'] if i % 2 else C['paper'], C['line'])
        D.text(s, t, x + 0.24, 2.32, cw - 0.48, 0.32, size=13.5, bold=True, color=C['charcoal'], valign='m')
        D.text(s, en, x + 0.24, 2.62, cw - 0.48, 0.24, size=8.5, color=C['muted'], font=FN, valign='m')
        D.text(s, d, x + 0.24, 2.94, cw - 0.48, 0.55, size=10, color=C['body'], ls=1.25)
        D.text(s, goals, x + 0.24, ch + 2.15 - 0.4, cw - 0.48, 0.28, size=13, bold=True, color=C['limeDeep'], font=FN, valign='m')
    D.card(s, M, 4.35, CW, 1.9, C['charcoal'])
    D.text(s, '[표 Ⅳ-1]  17개 목표', M + 0.34, 4.53, 4, 0.3, size=12, bold=True, color=C['lime'], valign='m')
    D.bullets(s, ['① 빈곤 퇴치  ② 기아 종식  ③ 건강과 웰빙 증진  ④ 양질의 교육 보장  ⑤ 성평등 달성  ⑥ 깨끗한 물과 위생 보장',
                  '⑦ 모두를 위한 에너지 보장  ⑧ 경제 성장과 양질의 일자리  ⑨ 사회 기반 시설 산업화 및 혁신  ⑩ 불평등 감소',
                  '⑪ 지속 가능한 도시와 주거지  ⑫ 지속 가능한 소비와 생산  ⑬ 기후 변화 대응  ⑭ 해양 생태계 보존  ⑮ 육상 생태계 보호',
                  '⑯ 평화 · 정의 · 포용적인 제도  ⑰ 글로벌 파트너십'],
              M + 0.34, 4.9, CW - 0.68, 1.3, size=9.8, color=C['mutedD'], sa=6, ls=1.3, bullet=False)
    D.pnum(s, 4)

    # ── 5. 인류가 직면한 문제 ──────────────────
    s = D.light(p)
    D.head(s, '1차시  ·  교과서 201쪽', '통계로 보는, 우리나라가 직면한 문제',
           '통계청에서 발간한 「한국의 SDG 이행 보고서 2023」을 통해 현재 우리나라가 직면하고 있는 문제 사례를 살펴보자.')
    cases = [('황제펭귄 멸종 위기', '산업화 이전 대비 2.6℃ 상승 시, 2050년 남극 펭귄 서식지의 70%가, 2100년에는 98%가 사라져 황제펭귄이 멸종 위기에 처할 것으로 예측된다.', '기후 변화'),
             ('온실가스 배출량 증가', '우리나라의 온실가스 총배출량은 1990년 이래 증가세를 보이다가, 코로나19로 인한 경제 활동 위축 등으로 2019 · 2020년에 감소하였다.', '기후 변화'),
             ('1인당 생활 폐기물 증가', '2020년 기준 1인당 하루 생활 폐기물 발생량은 1.16kg으로, 전년 대비 6.4% 증가해 최근 10년간 가장 높은 증가율을 기록했다.', '지속 가능한 소비 · 생산'),
             ('낮은 재생 에너지 비율', '우리나라의 재생 에너지 비율은 꾸준히 증가하고 있지만, OECD 국가들 가운데 가장 낮은 수준(2019년 3.36%)이다.', '모두를 위한 에너지')]
    cw, ch = 5.95, 2.15
    for i, (t, d, tag) in enumerate(cases):
        x = M + (i % 2) * (cw + 0.23)
        y = 2.05 + (i // 2) * (ch + 0.16)
        D.card(s, x, y, cw, ch, C['paper'] if i % 2 == 0 else C['limeTin2'], C['line'])
        D.pill(s, x + cw - 2.6, y + 0.2, 2.3, 0.32, tag, 9.5)
        D.text(s, t, x + 0.28, y + 0.22, cw - 2.9, 0.55, size=13, bold=True, color=C['charcoal'], ls=1.15)
        D.text(s, d, x + 0.28, y + 0.82, cw - 0.56, 1.2, size=10, color=C['body'], ls=1.28)
    D.text(s, '출처  ·  「한국의 SDG 이행 보고서 2023」(통계청)  ·  우즈홀해양연구소', M, 6.5, CW, 0.3, size=9.5, color=C['muted'], valign='m')
    D.pnum(s, 5)

    # ── 6. SDGs와 AI 문제 해결 사례 ────────────
    s = D.light(p)
    D.head(s, '1차시  ·  교과서 202쪽', '인공지능은 SDGs 문제를 어떻게 해결하고 있을까?',
           '환경 오염, 생태계 보호, 기후 변화처럼 기존 방법으로 해결하기 어려웠던 문제를 인공지능으로 해결하려는 시도가 늘고 있다.')
    cases = [('닥터비(B) 인공지능 로봇', '폐기물의 모양과 색깔을 감지해 종이 · 비닐 · 알루미늄 등 58가지 항목을 구분, 자원의 효율적인 재활용을 돕는다.'),
             ('탄소 관리 자동화 시스템', 'IoT · 클라우드 · 인공지능 · 기계학습 기반 플랫폼으로 기업이 배출하는 탄소(직접 · 간접 · 가치 사슬)를 정교하게 측정 · 분석한다.'),
             ('CCTV 영상 분석 차량 감지', '전국 도로 CCTV 영상을 인공지능이 분석해 차종과 교통량을 자동 파악, 교통 체증과 도로 안전 수준을 개선한다.'),
             ('스마트 농업 생산 단지', '기후 변화로 인한 작물 모니터링, 해충 및 기타 피해 방지에 인공지능이 활용되고 있다.')]
    cw, ch = 3.93, 1.9
    for i, (t, d) in enumerate(cases):
        x = M + (i % 3) * (cw + 0.17)
        y = 2.05 + (i // 3) * (ch + 0.16)
        D.card(s, x, y, cw, ch, C['limeTin2'] if i % 3 == 1 else C['paper'], C['line'])
        D.text(s, t, x + 0.26, y + 0.2, cw - 0.52, 0.55, size=12.5, bold=True, color=C['charcoal'], ls=1.15)
        D.text(s, d, x + 0.26, y + 0.82, cw - 0.52, 1.0, size=10, color=C['body'], ls=1.28)
    D.card(s, M, 4.35, CW, 0.9, C['charcoal'])
    D.text(s, '인공지능 시스템을 개발하고 활용하기 전에, 지속가능발전목표에 내재한 포용성 · 공정성 · 책무성 원칙과 일치하기 위한 인공지능의 윤리적 측면에 대한 논의도 이루어져야 한다.',
           M + 0.34, 4.35, CW - 0.68, 0.9, size=11.5, color=C['white'], valign='m', ls=1.28)
    D.text(s, '[발문]  “우리 학교나 지역에서 인공지능으로 해결하면 좋을 SDGs 문제는 무엇이 있을까?”', M, 5.5, CW, 0.4,
           size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 6)

    # ── 7. 활동① SDGs 탐색하기 ────────────────
    s = D.actbg(p)
    D.head(s, 'ACTIVITY 01  ·  교과서 203쪽', '활동 ① 지속가능발전목표 탐색하기',
           '통계청 SDG 데이터 플랫폼에서 세 가지 지속가능발전목표에 대해 조사해 보자.')
    D.card(s, M, 2.15, 6.1, 3.35, C['white'], C['line'])
    D.text(s, '조사 방법', M + 0.3, 2.35, 4, 0.3, size=12.5, bold=True, color=C['charcoal'], valign='m')
    D.bullets(s, ['17가지 지속가능발전목표가 무엇인지 살펴보고, 세부 목표에 대한 데이터를 분석한다.',
                  '통계청이 발간한 「한국의 SDG 이행 보고서 2023」을 다운로드하여 17가지 목표를 분석한다.',
                  '우리나라가 어떤 문제에 직면하고 있는지 탐색하고, 인공지능 적용 방안을 모둠에서 토의한다.'],
              M + 0.3, 2.72, 5.5, 2.4, size=11, sa=10, ls=1.3)
    D.link_btn(s, M, 5.72, 6.1, '통계청 SDG 사이트', 'https://kostat-sdg-kor.github.io/sdg-indicators/')
    x2 = M + 6.35
    D.card(s, x2, 2.15, 5.98, 3.35, C['charcoal'])
    D.text(s, '작성 예시', x2 + 0.3, 2.35, 4, 0.3, size=12.5, bold=True, color=C['lime'], valign='m')
    rows = [('지속가능발전목표', '‘지속 가능한 생산과 소비 양식 보장’을 목표로 한다.'),
            ('우리나라가 해결해야 할 문제', '택배 · 음식 배달에 쓰이는 폐합성수지류 발생량 증가, 소비 행태 변화로 폐기물 발생량이 증가하고 있다.'),
            ('인공지능 적용 방안', '폐기물을 인식하여 자동 분류하는 인공지능을 도입하여 재활용률을 높인다.')]
    for i, (k, v) in enumerate(rows):
        y = 2.72 + i * 0.85
        D.text(s, k, x2 + 0.3, y, 5.4, 0.24, size=9.5, bold=True, color=C['lime'], valign='m')
        D.text(s, v, x2 + 0.3, y + 0.26, 5.4, 0.55, size=9.8, color=C['mutedD'], ls=1.25)
    D.pnum(s, 7)

    # ── 8. 섹션 02 ─────────────────────────────
    s = D.dark(p)
    D.text(s, '02', M, 1.75, 3, 1.6, size=96, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, '인공지능 프로젝트', M, 3.35, 10.5, 0.85, size=38, bold=True, color=C['white'], valign='m')
    D.text(s, '교과서 204~225쪽  ·  2~5차시', M, 4.25, 6, 0.35, size=12, color=C['dim'], valign='m')
    D.bullets(s, ['프로젝트 기반 학습(PBL)과 인공지능 프로젝트의 5단계',
                  '건물 에너지 효율성을 예측하는 회귀 모델 — 파이썬 · 오렌지 실습',
                  '모델의 윤리적 · 사회적 영향력 평가하기',
                  '프로젝트 보고서 작성과 나만의 창의 · 융합 · 코딩 프로젝트'],
              7.3, 2.4, 5.4, 2.6, size=13, color=C['mutedD'], bullet='▪', sa=12, ls=1.2, valign='m')
    D.text(s, '학습 목표  ·  인공지능 문제 해결 과정에 기반하여 프로젝트 수행 계획을 구안하고, 협력적인 문제 해결 자세로 인공지능 소프트웨어를 개발하며, 사회적 영향을 고려한 평가 결과를 반영하여 모델의 성능을 개선할 수 있다.',
           M, 5.45, CW, 0.5, size=11.5, color=C['lime'], valign='m', ls=1.2)
    D.pnum(s, 8, True)
