# -*- coding: utf-8 -*-
"""슬라이드 1~9 : 도입 + 01 인공지능의 원리(전반)"""
import deck as D
from deck import C, F, FN, M, CW, W


def build(p):
    # ── 1. 타이틀 ──────────────────────────────
    s = D.dark(p)
    D.text(s, '고등학교 인공지능 기초  ·  Ⅰ단원', M, 1.55, CW, 0.3, size=13, bold=True,
           color=C['lime'], valign='m', spc=1.2)
    D.text(s, '인공지능의 이해', M, 1.95, 9.5, 1.15, size=52, bold=True, color=C['white'], valign='m')
    D.text(s, '지능이란 무엇인가에서 출발해, 탐색과 추론으로 지능적 판단이 만들어지는 과정까지',
           M, 3.15, 10.5, 0.4, size=14.5, color=C['mutedD'], valign='m')
    for i, (n, t, sub) in enumerate([
            ('01', '인공지능의 원리', '지능 · 튜링 테스트 · 지능 에이전트'),
            ('02', '인공지능과 탐색', '문제 표현 · 맹목적 탐색 · A* 탐색'),
            ('03', '지식의 표현과 추론', '연역 추론 · 지식 표현 · 전문가 시스템')]):
        x, w = M + i * 4.11, 3.85
        D.card(s, x, 4.15, w, 1.5, C['charcoal'], C['lineD'], 0.1)
        D.chip(s, x + 0.32, 4.45, n, 0.4, 13)
        D.text(s, t, x + 0.85, 4.42, w - 1.1, 0.4, size=15, bold=True, color=C['white'], valign='m')
        D.text(s, sub, x + 0.32, 4.98, w - 0.64, 0.5, size=10.5, color=C['mutedD'], ls=1.2)
    D.text(s, '교과서 12~55쪽  ·  총 6차시 구성', M, 6.15, CW, 0.32, size=11, color=C['dim'], valign='m')

    # ── 2. 생각에 날개 달기 ────────────────────
    s = D.light(p)
    D.head(s, '생각에 날개 달기  ·  교과서 12쪽', '사람이 운전할 때, 자율주행 자동차가 운전할 때',
           '같은 도로 위에서 두 존재는 무엇을 보고, 무엇을 다르게 생각할까?')
    cols = [('사람', '경험과 직관으로 판단', C['paper'],
             ['좌회전할까? 직진할까?',
              '자전거를 끌고 가는 사람이 지나가고 있으니까 기다려야 해.',
              '곧 신호등이 바뀔 것 같으니까 준비하자.',
              '그런데 저 차는 왜 느리게 가는 걸까?']),
            ('자율주행 자동차', '데이터와 규칙으로 판단', C['limeTin2'],
             ['지도 · GPS 센서 등으로 들어온 정보',
              '전체 교통 상황과 교통 법규',
              '“전방의 공사로 속도 저하”',
              '“신호 대기했다가 우회전하면 3분 단축”'])]
    cw, cy, ch = 5.75, 2.05, 3.05
    for i, (t, tag, fill, items) in enumerate(cols):
        x = M + i * (cw + 0.33)
        D.card(s, x, cy, cw, ch, fill, C['line'])
        D.text(s, t, x + 0.34, cy + 0.24, 3.2, 0.38, size=17, bold=True, color=C['charcoal'], valign='m')
        D.pill(s, x + cw - 2.4, cy + 0.26, 2.05, 0.34, tag, 9.5,
               C['lime'] if i else C['white'], C['ink'] if i else C['body'])
        D.bullets(s, items, x + 0.34, cy + 0.8, cw - 0.68, ch - 1.05, size=12, sa=7, ls=1.2)
    fy = 5.36
    D.card(s, M, fy, CW, 1.05, C['charcoal'])
    D.text(s, '두 경우 모두  상황 인식 · 이해  →  판단과 결정  →  행동  의 흐름을 거친다. 그렇다면 무엇이 다를까?',
           M + 0.4, fy, 8.3, 1.05, size=12.5, bold=True, color=C['white'], valign='m')
    D.link_btn(s, W - M - 3.3, fy + 0.12, 3.0, '도입 동영상 보기', 'https://dtqr.kr/3hSfCtx', dk=True)
    D.pnum(s, 2)

    # ── 3. 미리 보는 AI ────────────────────────
    s = D.light(p)
    D.head(s, '미리 보는 AI  ·  교과서 13쪽', '생활 속으로 들어온 인공지능 시스템',
           '학교에서, 병원에서, 물류 창고에서, 집 안에서 — 인공지능은 이미 어떤 일을 하고 있을까?')
    items = [('학교', '학교에 들어온 인공지능', '교육용 인공지능 시스템이 학생 개개인의 특성을 반영하여 최적화된 학습 콘텐츠를 제공한다.', '맞춤형 추천'),
             ('의료', '수술에 이용되는 인공지능', '인공지능 의료 기기가 환자의 의료 데이터를 분석하거나 정밀한 수술과 같은 업무를 보조한다.', '분류 · 예측'),
             ('물류', '물건을 옮기는 인공지능', '인공지능 로봇이 물건의 위치와 이동 경로를 스스로 판단하고 무거운 물건을 통째로 옮긴다.', '문제 해결 · 탐색'),
             ('가정', '집 안에서의 인공지능', '스마트홈 디바이스가 사용자의 생활 방식을 분석하여 개별화된 서비스를 제공한다.', '학습 · 인식')]
    cw, ch, gy = 2.92, 3.55, 2.05
    for i, (tag, t, d, k) in enumerate(items):
        x = M + i * (cw + 0.15)
        D.card(s, x, gy, cw, ch, C['paper'], C['line'])
        D.pill(s, x + 0.28, gy + 0.3, 1.0, 0.34, tag, 10.5)
        D.text(s, t, x + 0.28, gy + 0.82, cw - 0.56, 0.72, size=14, bold=True, color=C['charcoal'], ls=1.15)
        D.text(s, d, x + 0.28, gy + 1.62, cw - 0.56, 1.35, size=11.5, color=C['body'], ls=1.3)
        D.text(s, k, x + 0.28, gy + ch - 0.6, cw - 0.56, 0.32, size=10, bold=True,
               color=C['limeDeep'], valign='m')
    D.text(s, '생각해 보기 —  우리 학교와 우리 집에서 인공지능이 하고 있는 일을 하나씩 찾아 이야기해 보자.',
           M, 5.95, CW, 0.45, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 3)

    # ── 4. 단원 지도 ───────────────────────────
    s = D.light(p)
    D.head(s, 'OVERVIEW', '이 단원에서 무엇을 배울까?',
           '인공지능에 대한 이해를 바탕으로 실생활의 문제를 인공지능의 관점에서 파악하고, 지능적 판단을 구현하기 위해 탐색과 추론 방식을 적용하는 능력을 기른다.')
    secs = [('01', '인공지능의 원리', '14~25쪽', ['지능의 이해 · 튜링 테스트', '인공지능의 개념과 특성', '문제 해결 사례와 역사', '인공지능 시스템(지능 에이전트)']),
            ('02', '인공지능과 탐색', '26~41쪽', ['문제 해결과 문제의 표현', '맹목적 탐색 — BFS · 균일 비용', '지능적 탐색 — 휴리스틱 · A*', '경로 · 게임 트리 · 지역 탐색']),
            ('03', '지식의 표현과 추론', '42~51쪽', ['추론의 개념과 연역적 추론', '지식 표현 방법 5가지', '인공지능 추론 시스템', '전문가 시스템의 성공과 한계'])]
    cw, gy, ch = 3.93, 2.1, 2.85
    for i, (n, t, pg, its) in enumerate(secs):
        x = M + i * (cw + 0.17)
        D.card(s, x, gy, cw, ch, C['paper'], C['line'])
        D.chip(s, x + 0.3, gy + 0.28, n)
        D.text(s, t, x + 0.85, gy + 0.25, cw - 1.15, 0.48, size=15, bold=True, color=C['charcoal'], valign='m')
        D.text(s, '교과서 ' + pg, x + 0.3, gy + 0.78, cw - 0.6, 0.26, size=9.5, color=C['muted'], valign='m')
        D.bullets(s, its, x + 0.3, gy + 1.12, cw - 0.6, 1.55, size=11, sa=5, ls=1.15)
    D.text(s, '차시 흐름', M, 5.2, 2, 0.3, size=11, bold=True, color=C['limeDeep'], valign='m')
    steps = ['1차시\n지능과 튜링 테스트', '2차시\nAI 개념과 사례', '3차시\n인공지능 시스템',
             '4차시\n문제 표현·맹목적 탐색', '5차시\n지능적 탐색 A*', '6차시\n지식 표현과 추론']
    sw = 1.93
    for i, t in enumerate(steps):
        x = M + i * (sw + 0.11)
        D.card(s, x, 5.55, sw, 0.85, C['paper'] if i % 2 else C['limeTin2'])
        D.text(s, t, x + 0.1, 5.55, sw - 0.2, 0.85, size=10, color=C['charcoal'],
               align='c', valign='m', ls=1.25)
    D.pnum(s, 4)

    # ── 5. 섹션 01 ─────────────────────────────
    s = D.dark(p)
    D.text(s, '01', M, 1.75, 3, 1.6, size=96, bold=True, color=C['lime'], font=FN, valign='m')
    D.text(s, '인공지능의 원리', M, 3.35, 8, 0.85, size=38, bold=True, color=C['white'], valign='m')
    D.text(s, '교과서 14~25쪽  ·  1~3차시', M, 4.25, 6, 0.35, size=12, color=C['dim'], valign='m')
    D.bullets(s, ['지능이란 무엇인가 — 인간의 지능과 컴퓨터의 지능',
                  '튜링 테스트와 ‘중국어 방’ 사고 실험',
                  '인공지능의 개념 · 특성 · 분야별 문제 해결 사례',
                  '인공지능 시스템과 지능 에이전트 구조'],
              7.3, 2.4, 5.4, 2.6, size=13, color=C['mutedD'], bullet='▪', sa=12, ls=1.2, valign='m')
    D.text(s, '학습 목표  ·  인공지능의 지능적 판단에 대한 이해를 바탕으로 실생활 및 다양한 학문 분야의 문제 해결 사례를 비교 · 분석할 수 있다.',
           M, 5.45, CW, 0.5, size=11.5, color=C['lime'], valign='m')
    D.pnum(s, 5, True)

    # ── 6. 지능이란 무엇일까 ───────────────────
    s = D.light(p)
    D.head(s, '1차시  ·  01 인공지능의 원리  ·  교과서 14쪽', '오늘의 질문 — ‘지능’ 이란 무엇일까?',
           '지능은 새로운 상황을 이해하고, 이에 대한 합리적인 판단과 해결 방법을 이끌어 내는 지적 능력이다.')
    items = [('1', '문제 해결', '문제 상황을 지능적인 전략을 이용하여 해결한다.'),
             ('2', '추론', '이미 가지고 있는 지식으로 새로운 지식을 유도해 낸다.'),
             ('3', '학습', '경험을 통해 패턴이나 지식을 습득하여 새로운 상황에 적응한다.'),
             ('4', '인식', '환경을 감지하고, 감지된 개체를 분별하여 의미를 파악한다.')]
    cw, gy, ch = 2.92, 2.15, 2.35
    for i, (n, t, d) in enumerate(items):
        x = M + i * (cw + 0.15)
        D.card(s, x, gy, cw, ch, C['paper'], C['line'])
        D.chip(s, x + 0.3, gy + 0.3, n, 0.4, 13)
        D.text(s, t, x + 0.3, gy + 0.85, cw - 0.6, 0.42, size=16, bold=True, color=C['charcoal'], valign='m')
        D.text(s, d, x + 0.3, gy + 1.32, cw - 0.6, 0.85, size=11.5, color=C['body'], ls=1.3)
    D.card(s, M, 4.75, CW, 1.55, C['charcoal'])
    D.text(s, '인간은 여기에 예측 · 생성 까지 더해 여섯 가지 세부 지능을 사용한다',
           M + 0.42, 4.95, 11.5, 0.36, size=13.5, bold=True, color=C['lime'], valign='m')
    for i, t in enumerate(['문제 해결', '추론', '학습', '예측', '인식', '생성']):
        D.pill(s, M + 0.42 + i * 1.55, 5.42, 1.4, 0.4, t, 11, C['slate'], C['white'])
    D.text(s, '인공지능은 바로 이 여섯 가지를\n컴퓨터에서 모방하려는 것이다.',
           M + 10.0, 5.42, 2.9, 0.42, size=10, color=C['mutedD'], valign='m', ls=1.15)
    D.pnum(s, 6)

    # ── 7. 화분 시나리오 ───────────────────────
    s = D.light(p)
    D.head(s, '1차시  ·  교과서 14쪽', '일상생활에서 지능은 이렇게 작동한다',
           '시들어 가는 화분을 본 순간, 우리 머릿속에서는 여섯 가지 지능이 차례로 작동한다.')
    steps = [('1', '인식', '화분에 있는 식물의 잎이 노랗게 변하면서 시들고 있어.'),
             ('2', '추론', '잎이 노랗게 변하는 것은 햇빛이나 물이 너무 많거나 부족한 것이 원인일 수 있어.'),
             ('3', '학습', '예전에도 같은 일이 있었는데, 그때는 물과 햇빛의 양을 조절하지 못해서였어.'),
             ('4', '예측', '일정한 시간에 맞추어 물을 주면 식물의 상태가 개선될 거야.'),
             ('5', '문제 해결', '제일 좋은 물과 햇빛의 양을 찾아야지.'),
             ('6', '생성', '식물 성장 일지를 작성해서 소통 공간에 공유해야지!')]
    cw, ch = 3.93, 1.72
    for i, (n, t, q) in enumerate(steps):
        col, row = i % 3, i // 3
        x, y = M + col * (cw + 0.17), 2.15 + row * (ch + 0.28)
        D.card(s, x, y, cw, ch, C['paper'] if row else C['limeTin2'], C['line'])
        D.chip(s, x + 0.28, y + 0.26, n, 0.38, 12,
               C['charcoal'] if row else C['lime'], C['lime'] if row else C['ink'])
        D.text(s, t, x + 0.78, y + 0.22, cw - 1.05, 0.44, size=14.5, bold=True,
               color=C['charcoal'], valign='m')
        D.text(s, '“' + q + '”', x + 0.28, y + 0.76, cw - 0.56, 0.82, size=11.5,
               color=C['body'], italic=True, ls=1.28)
    D.text(s, '인식  →  추론  →  학습  →  예측  →  문제 해결  →  생성   순서로 이어진 하나의 사고 과정이다.',
           M, 6.15, CW, 0.4, size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 7)

    # ── 8. 튜링 테스트 ─────────────────────────
    s = D.light(p)
    D.head(s, '1차시  ·  교과서 15쪽', '컴퓨터의 지능을 어떻게 판단할까 — 튜링 테스트',
           '컴퓨터 과학과 인공지능의 아버지로 불리는 앨런 튜링은 1950년 논문 『컴퓨팅 기계와 지능』에서 컴퓨터의 지능을 판단하는 튜링 테스트를 제안하였다.')
    D.card(s, M, 2.15, 7.1, 3.55, C['paper'], C['line'])
    D.text(s, '튜링 테스트는 어떻게 할까?', M + 0.35, 2.35, 4, 0.35, size=13, bold=True,
           color=C['charcoal'], valign='m')
    for i, (rm, who, quote) in enumerate([('방 A', '사람', '“나는 사람입니다.”'),
                                          ('방 B', '컴퓨터', '“나도 사람입니다.”')]):
        x, y = M + 0.35, 2.85 + i * 1.28
        D.card(s, x, y, 2.9, 1.1, C['white'], C['line'])
        D.text(s, rm, x + 0.2, y + 0.14, 1.1, 0.3, size=10.5, bold=True, color=C['limeDeep'], valign='m')
        D.text(s, who, x + 0.2, y + 0.42, 1.3, 0.38, size=15, bold=True, color=C['charcoal'], valign='m')
        D.text(s, quote, x + 1.35, y + 0.35, 1.4, 0.5, size=9.5, color=C['body'],
               italic=True, valign='m', ls=1.15)
    D.conn(s, 4.0, 3.4, 4.9, 4.15, C['muted'], dash=True)
    D.conn(s, 4.0, 4.68, 4.9, 4.15, C['muted'], dash=True)
    D.card(s, 4.9, 3.55, 2.55, 1.25, C['charcoal'])
    D.text(s, '질문자', 4.9, 3.72, 2.55, 0.34, size=14, bold=True, color=C['lime'],
           align='c', valign='m')
    D.text(s, '누가 있는지 모른 채\n질문하고 응답을 받는다', 4.9, 4.06, 2.55, 0.62, size=10,
           color=C['mutedD'], align='c', ls=1.2)
    for i, (k, v) in enumerate([('1950', '앨런 튜링, 논문 『컴퓨팅 기계와 지능』 발표'),
                                ('별칭', '이미테이션 게임(모방 게임) — 영화 제목으로도 쓰였다'),
                                ('판정', '응답자가 사람인지 컴퓨터인지 구분하기 어려우면 “지능적이다”라고 판단')]):
        y = 2.15 + i * 1.23
        D.card(s, 8.0, y, 4.73, 1.08, C['white'], C['line'])
        D.text(s, k, 8.3, y + 0.13, 2, 0.3, size=11, bold=True, color=C['limeDeep'], valign='m')
        D.text(s, v, 8.3, y + 0.44, 4.15, 0.55, size=11.5, color=C['body'], ls=1.25)
    D.text(s, '튜링 테스트는 훗날 인공지능에 대한 개념적 기반을 제공하였다.', M, 5.95, CW, 0.4,
           size=12, bold=True, color=C['limeDeep'], valign='m')
    D.pnum(s, 8)

    # ── 9. 중국어 방 ───────────────────────────
    s = D.light(p)
    D.head(s, '1차시  ·  AI 이야기  ·  교과서 15쪽', '‘중국어 방’ 사고 실험 — 튜링 테스트에 대한 반론',
           '1980년 존 설은 튜링 테스트가 기계의 사고 여부를 판단하는 적절한 방법이 아니라고 주장하였다.')
    cols = [('T', '튜링 테스트', '1950 · 앨런 튜링', C['paper'], C['charcoal'], C['lime'],
             ['사람과 컴퓨터를 각각 독립된 방에 둔다.', '질문자는 안에 누가 있는지 모른 채 질문한다.',
              '응답만으로 구분하기 어려우면 “지능적이다”.'], '행동(응답)으로 지능을 판단한다.'),
            ('S', '‘중국어 방’ 사고 실험', '1980 · 존 설', C['limeTin2'], C['lime'], C['ink'],
             ['방 안의 사람은 중국어를 전혀 모른다.', '번역 규칙이 적힌 책을 보고 카드를 골라 내보낸다.',
              '밖에서는 중국어를 잘하는 것처럼 보인다.'], '그러나 방 안의 사람은 중국어를 이해하지 못한다.')]
    cw, gy, ch = 5.75, 2.15, 3.35
    for i, (k, t, sub, fill, cf, cc, its, concl) in enumerate(cols):
        x = M + i * (cw + 0.33)
        D.card(s, x, gy, cw, ch, fill, C['line'])
        D.chip(s, x + 0.32, gy + 0.3, k, 0.44, 15, cf, cc)
        D.text(s, t, x + 0.9, gy + 0.26, cw - 1.2, 0.36, size=16, bold=True, color=C['charcoal'], valign='m')
        D.text(s, sub, x + 0.9, gy + 0.6, cw - 1.2, 0.26, size=10, color=C['muted'], valign='m')
        D.bullets(s, its, x + 0.32, gy + 1.05, cw - 0.64, 1.35, size=12, sa=8, ls=1.25)
        D.card(s, x + 0.32, gy + ch - 0.95, cw - 0.64, 0.68, C['white'])
        D.text(s, '→  ' + concl, x + 0.55, gy + ch - 0.95, cw - 1.1, 0.68, size=12, bold=True,
               color=C['charcoal'], valign='m')
    D.card(s, M, 5.75, CW, 0.8, C['charcoal'])
    D.text(s, '핵심 질문 —  튜링 테스트를 통과했다고 해서, 그것이 정말 “이해”하고 있다고 말할 수 있을까?',
           M + 0.42, 5.75, CW - 0.84, 0.8, size=13.5, bold=True, color=C['lime'], valign='m')
    D.pnum(s, 9)
