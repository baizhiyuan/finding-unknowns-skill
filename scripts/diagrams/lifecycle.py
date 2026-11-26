#!/usr/bin/env python3
"""The 6.0 lifecycle diagram in the 4.x style: the map → the pause (its own gate) → work → what moved → look-back.

Usage (from the repo root):
    python3 scripts/diagrams/lifecycle.py .
    python3 scripts/outline_cjk.py --fonts DIR --out assets/zh assets/zh/src/lifecycle.svg
The hero and slide diagrams have their own generators (hero.py, slide.py); the quadrant
diagram is edited by hand (assets/quadrants.svg and assets/zh/src/quadrants.svg)."""
from __future__ import annotations

import sys

from style import ACC, EDGE, GRN, INK, MONO, MUTE, ORG, PINK, SAND, SANS, SUB, Fig, tw

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
GAP, GATE, COL = 20, 176, 216
# THE MAP, PAUSE (a narrow gate), WORK, WHAT MOVED, LOOK-BACK
XS = (40, 276, 472, 708, 944)
WS = (COL, GATE, COL, COL, COL)
TOP, BOTTOM = 192, 532


def rows(f, x, items, y0=286, step=46, hot=()):
    for k, (main, sub) in enumerate(items):
        y = y0 + k * step
        f.raw(f'<circle cx="{x + 24}" cy="{y - 5}" r="4" fill="{ORG if k in hot else MUTE}"/>')
        f.text(x + 38, y, main, 14, ACC if k in hot else INK, SANS, "600")
        f.text(x + 38, y + 19, sub, 12, SUB, SANS)


def lifecycle(zh: bool) -> str:
    T = (lambda en, cn: cn) if zh else (lambda en, cn: en)
    f = Fig(1200, 680, T("How finding-unknowns runs", "finding-unknowns 的运行方式"),
            T("Before non-trivial changes the assistant shows the map (fu:before), then a pause: its decisions arrive "
              "as clickable questions, the recommended answer first (without the question picker the turn ends until "
              "you reply, and \"go\" accepts the recommended answers); corrections change the plan. \"just do it\" skips the "
              "wait: it does the reversible work on the recommended answers and lists them; only irreversible steps "
              "still wait. Then it works, stops only for a scope change, a falsified "
              "premise that changes the task or an irreversible step, which runs only after an explicit yes (selecting "
              "its run-once option, or words naming it; a bare \"go\" is not one) and is never test-run, even on a copy, and shows what moved (fu:after). The look-back runs only when you ask. Nothing is written to disk unless you say \"save\".",
              "除琐碎请求外，助手在做改动之前先列出地图（fu:before），然后停顿：需要你定的事以点选问题的形式出现，建议答案排在第一项"
              "（没有点选问题时，这一轮结束，等你回复，回复“继续”即采纳建议答案）；回复纠正则计划随之调整。说“直接做”则不结束这一轮，按建议答案先做可逆的部分并列出，只有不可逆操作仍要等待。之后开始执行，"
              "只在范围变化、前提失效以致任务改变或不可逆操作时停下，不可逆操作要等你明确同意才执行（点选“执行一次”或点明这一步才算，笼统的“继续”不算），副本上也不试跑，"
              "最后说明地图上的变化（fu:after）。回顾只在你要求时进行。"
              "你不说“保存”，什么都不写入磁盘。"), zh)
    f.header(T("Map, your reply, then what moved", "先列地图，等你回复，再说明变化"),
             T("The first four steps run on every non-trivial request; the look-back runs only when you ask.",
               "前四步每次请求都执行，琐碎请求除外；回顾只在你要求时进行。"))
    pills = T([(0, "YOU · say your guess"), (1, "YOU · click or correct"),
               (3, "YOU · read what is not proved"), (4, "YOU · ask; add fu-note:")],
              [(0, "你：在需求里写上猜测"), (1, "你：点选或纠正"),
               (3, "你：先看“没有证明的”"), (4, "你：提出要求；随时写 fu-note:")])
    for i, label in pills:
        pw = round(tw(label, 12, mono=True) + 48)
        cx = XS[i] + WS[i] / 2
        if i == 0:
            px = XS[0]                       # flush left, clear of the pause pill
        elif i == 3:
            px = XS[3] + WS[3] - pw          # flush right; may reach over the WORK column, which has no pill
        else:
            px = round(min(cx - pw / 2, XS[i] + WS[i] + GAP - pw))
        f.human(px, 150, pw, label)
        f.line(cx, 178, cx, TOP, INK, 1.5, "3 3")
    # the tab says when, the title says what: neither repeats the other
    cols = [(T("THE MAP", "地图"), "fu:before", T("before any change", "改动之前"), ORG),
            (T("PAUSE", "停顿"), "", T("you answer", "等你回答"), INK),
            (T("WORK", "执行"), "", T("after your answers", "你回答后"), GRN),
            (T("WHAT MOVED", "变化"), "fu:after", T("after the result", "给出结果后"), ORG),
            (T("LOOK-BACK", "回顾"), "/fu-lookback", T("when you ask", "你要求时"), SAND)]
    band = 24
    for i, ((name, cmd, when, color), x, w) in enumerate(zip(cols, XS, WS)):
        fill, stroke = (PINK, ORG) if i == 1 else ("#F0EEE6", EDGE)
        f.rect(x, TOP, w, BOTTOM - TOP, fill, stroke, 1.5 if i == 1 else 1, 12, True)
        f.o.append(f'<path d="M{x} {TOP + 12}a12 12 0 0 1 12 -12h{w - 24}a12 12 0 0 1 12 12v{band - 12}H{x}z" fill="{color}"/>')
        f.mono(x + w / 2, TOP + 16.5, when, 11, "#FAF9F5", "700", "middle")
        f.serif(x + 18, 244, name, 21)
        if cmd:
            f.mono(x + 18, 264, cmd, 13, ACC, "700")
        if i < 4:
            f.arrow(x + w + 2, 352, x + w + GAP - 2, 352, dash="4 4" if i == 3 else None)
    # before: the four quadrants
    x = XS[0]
    f.text(x + 18, 290, T("You expect", "你的预期"), 13, ACC, SANS, "700")
    f.text(x + 18, 308, T("quoted, or \"not stated\"", "只引用原话，否则写“未说明”"), 12, SUB, SANS)
    for k, (code, main, sub) in enumerate(T(
            [("KK", "Relying on", "each sourced; ✗ if wrong"), ("KU", "Open", "I find out, or you decide"),
             ("UK", "I assume you want", "a guess you can react to"), ("UU", "You did not ask", "but it matters; at most 3")],
            [("KK", "我依据的", "逐条注明来源；错的会标出"), ("KU", "待解决", "我去查，或由你定"),
             ("UK", "我猜你默认", "把猜测说出来，由你纠正"), ("UU", "你没问但要紧", "最多三条")])):
        y = 320 + k * 42
        f.badge(x + 18, y, code, size=30, hot=code == "UU")
        f.text(x + 58, y + 13, main, 14, INK, SANS, "600")
        f.text(x + 58, y + 31, sub, 12, SUB, SANS)
    f.text(x + 18, 498, T("I expect …; wrong if …", "我的预期……；若……则我错了"), 13, ACC, SANS, "700")
    f.text(x + 18, 516, T("mine, and what would disprove it", "我的判断，以及什么能证明它错"), 12, SUB, SANS)
    # the pause: its own gate between BEFORE and WORK
    x = XS[1]
    for k, line in enumerate(T(["Your answers start", "the work."], ["你回答之后，", "工作才开始。"])):
        f.text(x + 18, 280 + k * 19, line, 14, INK, SANS, "600")
    f.rect(x + 12, 328, GATE - 24, 70, "#FFFFFF", GRN, 1.2, 10)
    f.text(x + 24, 348, T("click or \"go\"", "点选或回复“继续”"), 13, GRN, SANS, "700")
    for k, line in enumerate(T(["accepts the", "recommended answers"], ["即采纳", "建议答案"])):
        f.text(x + 24, 367 + k * 17, line, 12, SUB, SANS)
    # "just do it": no end of turn; the reversible work first; only irreversible steps wait (CLAUDE.md)
    f.rect(x + 12, 406, GATE - 24, 70, "#FFFFFF", ORG, 1.2, 10, dash="4 3")
    f.text(x + 24, 426, T("\"just do it\"", "说“直接做”"), 13, ACC, SANS, "700")
    for k, line in enumerate(T(["no pause: does the", "reversible work first*"], ["不结束这一轮，", "先做可逆的部分*"])):
        f.text(x + 24, 445 + k * 17, line, 12, SUB, SANS)
    for k, line in enumerate(T(["* on recommended answers,", "listed; irreversible steps", "wait; \"go\" is not a yes"],
                               ["* 按建议答案做，并列出；", "不可逆操作要等你明确", "同意，笼统的“继续”不算"])):
        f.text(x + 14, 494 + k * 14, line, 11, SUB, SANS)
    # the work
    x = XS[2]
    f.text(x + 18, 290, T("Stops only for:", "只在以下情况停下："), 14, INK, SANS, "600")
    y = 314
    for main, sub in T([("a scope change", ""), ("a falsified premise", "that changes the task"),
                        ("an irreversible step", "")],
                       [("范围变化", ""), ("前提失效", "以致任务改变"), ("不可逆操作", "")]):
        f.raw(f'<circle cx="{x + 24}" cy="{y - 5}" r="4" fill="{ORG}"/>')
        f.text(x + 36, y, main, 14, INK, SANS)
        if sub:
            y += 17
            f.text(x + 36, y, sub, 12, SUB, SANS)
        y += 22
    bw = COL - 32
    f.rect(x + 16, 392, bw, 72, "#FFFFFF", ORG, 1.2, 10)
    f.text(x + 30, 412, T("Irreversible step:", "不可逆操作："), 13, ACC, SANS, "700")
    f.text(x + 30, 430, T("exact command, explicit yes,", "给出确切命令，明确同意后"), 12, SUB, SANS)
    f.text(x + 30, 448, T("run once, never test-run", "只执行一次，副本上也不试跑"), 12, SUB, SANS)
    f.rect(x + 16, 472, bw, 50, "#FFFFFF", EDGE, 1, 10)
    f.text(x + 30, 492, T("Everything else:", "其余情况："), 13, GRN, SANS, "700")
    f.text(x + 30, 510, T("proceed; report in fu:after", "继续做，在 fu:after 中报告"), 12, SUB, SANS)
    # after
    rows(f, XS[3], T([("Expected → found", "a verdict; why only on a miss"), ("Now known", "with evidence"),
                      ("Not proved", "what each check leaves open"), ("Still unknown", "cheapest way to find out"),
                      ("Decided for you", "what you did not ask for")],
                     [("预期 → 实际", "给出判定；不符才写原因"), ("新知道的", "附证据"),
                      ("没有证明的", "每项检查没有证明什么"), ("仍然未知", "附最省事的查法"),
                      ("替你定的", "你没要求的选择和改动")]), hot=(2,))
    f.text(XS[3] + 18, 516, T("then the turn ends", "然后这一轮结束"), 12, SUB, MONO)
    # look-back
    rows(f, XS[4], T([("This session, or 7 days", "of transcripts, filtered"), ("Quotes, never rebuilds", "fu: blocks and fu-note: lines"),
                      ("Your pattern", "after 5 graded expectations"), ("Worth learning next", "one item, first step")],
                     [("当前会话，或最近 7 天", "的会话记录，筛选后读取"), ("只引用，不补写", "fu: 区块与 fu-note: 行"),
                      ("你的规律", "已评判的预期满 5 条后"), ("接下来值得弄懂的", "一项，附第一步")]))
    # the record
    f.rect(40, 556, 1120, 96, PINK, PINK, 1, 10)
    f.raw(f'<rect x="40" y="556" width="5" height="96" rx="2.5" fill="{ORG}"/>')
    f.raw(f'<rect x="60" y="570" width="230" height="28" rx="14" fill="{ORG}"/>')
    f.mono(175, 589, T("THE CONVERSATION", "对话即记录"), 13, INK, "700", "middle")
    f.text(310, 589, T("is the record. Nothing is written to disk unless you say \"save\".",
                       "你不说“保存”，什么都不写入磁盘。"), 14, INK, SANS)
    f.raw(f'<rect x="60" y="612" width="230" height="28" rx="14" fill="#FFFFFF" stroke="{ORG}" stroke-width="1.2"/>')
    f.mono(175, 631, T("TRIVIAL REQUESTS", "琐碎请求"), 13, ACC, "700", "middle")
    f.text(310, 631, T("Lookups and casual talk get no block at all.", "简单查询和闲聊不输出任何区块。"), 14, INK, SANS)
    return f.svg()


if __name__ == "__main__":
    open(f"{ROOT}/assets/lifecycle.svg", "w", encoding="utf-8").write(lifecycle(False))
    open(f"{ROOT}/assets/zh/src/lifecycle.svg", "w", encoding="utf-8").write(lifecycle(True))
    print("ok")
