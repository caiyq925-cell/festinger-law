#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Festinger's Law event analyzer — deterministic scaffold generator.

Given a triggering event (and optionally the user's reaction), emit a structured
Markdown report following the skill's fixed format:
    【10% 事件】 / 【90% 反应链】 / 【关键拐点】 / 【重构路径】 / 【90秒动作】

This removes the need to re-derive the layout each turn and keeps output consistent.
The agent still supplies the actual judgment/reframes; the script standardizes structure.

Usage:
    python3 analyze_event.py --event "手表被儿子摔坏"
    python3 analyze_event.py --event "方案被领导否了" --reaction "当场黑脸，下午请假，三天没睡好"
    python3 analyze_event.py --template        # print a blank scaffold only
"""

import argparse
import sys

AMPLIFICATION_SIGNALS = [
    "迁怒 / 指责无关的人",
    "灾难化解读（'我完了' '全毁了'）",
    "推开身边人 / 沉默冷处理",
    "拖延导致二次麻烦（忘带东西、迟到）",
    "把情绪转移到更安全的人身上（家人背锅）",
    "反复在脑子里重播负面画面（反刍）",
    "用'算了我就是不行'给自我定罪",
]

REFLECTION_QUESTIONS = [
    "这是事实，还是我对事实的解读？",
    "我能改的是哪部分，改不了的是哪部分？",
    "如果最好的朋友遇到这事，我会怎么劝他？",
    "10 分钟后 / 一周后，这件事还重要吗？",
    "我现在能做的下一件最小的事是什么？",
]


def build_report(event, reaction=None, context=None):
    lines = []
    lines.append("【分诊】 （正常情绪反应可用 10/90 框架 / 若涉及结构性伤害或几乎无反应空间，先共情+资源，暂不做重构）")
    lines.append("【10% 事件】 " + (event or "（待补充：客观、不可控的触发事件）"))
    if context:
        lines.append("【背景】 " + context)
    lines.append("")
    lines.append("【90% 反应链】")
    if reaction:
        lines.append("  - " + reaction + "  → [请标注：放大 / 阻断]")
    else:
        lines.append("  - （待补充：你实际做了什么反应）  → [放大 / 阻断]")
    lines.append("  - （继续追踪连锁：下一步发生了什么）  → [放大 / 阻断]")
    lines.append("")
    lines.append("【放大信号自检】（命中越多，90% 越失控）")
    for s in AMPLIFICATION_SIGNALS:
        lines.append("  [ ] " + s)
    lines.append("")
    lines.append("【关键拐点】 （在哪一步本可以切断连锁？）")
    lines.append("")
    lines.append("【重构路径】 （承认事实、不否认；阻断连锁；具体可立即做）")
    lines.append("  1. ")
    lines.append("  2. ")
    lines.append("  3. ")
    lines.append("")
    lines.append("【90秒动作】 （生理重置：4-4-6 呼吸 / 命名情绪 / 离开现场）")
    lines.append("【失控度自评】 （1-10：这次 90% 失控到什么程度？同场景重测追踪是否下降）")
    lines.append("")
    lines.append("【反思提问】")
    for q in REFLECTION_QUESTIONS:
        lines.append("  - " + q)
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description="Festinger's Law event analyzer")
    p.add_argument("--event", help="客观、不可控的触发事件（10%%）")
    p.add_argument("--reaction", help="用户实际做出的反应，用于填入反应链")
    p.add_argument("--context", help="可选背景信息")
    p.add_argument("--template", action="store_true", help="只输出空白模板")
    args = p.parse_args()

    if args.template:
        print(build_report(None))
        return 0

    if not args.event:
        print("错误：请提供 --event，或使用 --template 输出空白模板。", file=sys.stderr)
        return 2

    print(build_report(args.event, args.reaction, args.context))
    return 0


if __name__ == "__main__":
    sys.exit(main())
