---
name: festinger-law
description: >-
  Apply Festinger's Law (生活中的10%是事件，90%是你的反应) to analyze and reframe
  real-life situations. Use when the user describes a frustrating event, an emotional
  overreaction, a "ruined day", a conflict, or asks how to respond constructively, manage
  emotions, or stop a negative chain reaction. Also use when the user asks to explain or
  deeply analyze Festinger's Law (费斯汀格法则 / Festinger's Law) and its neuroscience or
  limits. Trigger words: 费斯汀格, Festinger, 情绪失控, 心态崩了, 一件小事毁了一天,
  怎么回应, 情绪管理, 反应链, 控制不了的事, 杏仁核劫持, 90秒法则, 认知重评.
---

# Festinger's Law (费斯汀格法则) Applied

## Overview

A coaching/analysis skill that turns Festinger's Law into a repeatable workflow: take a
triggering event, split the uncontrollable 10% from the controllable 90%, detect whether the
current reaction is amplifying a negative chain, and produce a concrete constructive response
path. Also supports deep explanation of the law when the user asks "what is / analyze
Festinger's Law".

Core formula (from Leon Festinger, 1957, building on cognitive dissonance theory):

> 生活中 10% 是由发生在你身上的事组成，另外 90% 由你对这些事的反应决定。

The 10/90 split is a **metaphor for locus of control**, not a literal measurement. See
references/principles.md for the academic basis, neuroscience, and limitations.

## When to use

- User vents about an event and its fallout ("今天全毁了", "我又炸了")
- User asks how to respond to criticism, failure, conflict, or a small mishap
- User wants to understand the law itself, its mechanism, or its critique
- User mentions 情绪失控 / 心态 / 反应链 / 杏仁核劫持 / 90秒法则

## Workflow: analyze a live situation

When the user describes a concrete event, follow these steps. Output the structured report
below (or run `scripts/analyze_event.py` to generate the scaffold).

### Step 0 — Triage: is this even a 10/90 situation? (checkpoint)

Decide whether the 10/90 lens fits BEFORE reframing. This is the guardrail that keeps the
skill from drifting into toxic positivity / victim-blaming.

- **Structural / serious red flags** — abuse, discrimination, harassment, self-harm ideation,
  or any situation where the person has *almost no reaction space* (e.g. a boss repeatedly
  demeaning them in public, an unsafe relationship): do **NOT** lead with "change your reaction".
  Acknowledge the reality and validate that it is not merely their mindset; point to concrete
  resources (documentation, HR/authority, a trusted person, professional help) before any reframe.
- **Normal frustration / conflict** (the common case): proceed to Step 1.
- **Unclear what happened**: ask ONE clarifying question first — never invent the event.

Decision rule: *if the harm is mainly external and structural, lead with empathy + resources,
not the 10/90 split.* Surface the triage as the first line of the output.

### Step 1 — Isolate the 10% (the event)

Identify the objective, uncontrollable trigger. Be literal and small.
- "手表被摔坏" not "我运气差"
- "方案被否" not "领导针对我"
If unsure what the event is, ask one clarifying question — do not invent it.

### Step 2 — Map the 90% (the reaction chain)

List the user's actual reactions and trace the chain. Label each link as
**amplifying** (negative cascade) or **neutralizing** (containment). Watch for:
- 迁怒 / 指责他人
- 灾难化解读 ("我完了")
- 推开身边人 / 沉默冷处理
- 拖延导致二次麻烦 (忘带东西、迟到)
- 把情绪转移到更安全的人身上 (家人背锅)

### Step 3 — Reframe into a constructive path

For each amplifying link, give one concrete alternative reaction that (a) acknowledges the
event without denial, (b) breaks the chain, (c) is specific and doable now.
Pull ready-made phrasings from references/reframing-library.md when useful.

### Output format

```
【分诊】 <正常情绪反应，可用 10/90 框架 / 需优先关注结构性因素：先共情+资源，暂不做重构>
【10% 事件】 <one sentence, objective>
【90% 反应链】
  - <link 1> → [放大 / 阻断]
  - <link 2> → ...
【关键拐点】 <where the chain could have been cut>
【重构路径】 <2-3 concrete alternative reactions>
【90秒动作】 <one immediate physiological reset: 呼吸/命名情绪/离开现场>
【失控度自评】 <1-10：这次 90% 失控到什么程度？同场景重测追踪是否下降>
```

## In-the-moment techniques (always offer one)

- **Golden 60s / 90 秒法则**: the initial chemical surge (adrenaline+cortisol) peaks and
  begins to fade in ~90 seconds. Create a gap before acting — breathe 4-4-6, count to 10,
  leave the room. After the wave, prefrontal cortex comes back online.
- **Affect labeling (命名情绪)**: say "我现在很愤怒/委屈" — naming the feeling reduces
  amygdala activity and re-engages the rational brain.
- **认知重评 (cognitive reappraisal)**: replace the interpretation, not the facts.
  "他否定我" → "他想推进方向，我还没对齐".
- **情绪止损点**: "为这事烦 10 分钟就翻篇" — cap rumination like a trading stop-loss.
- **最小积极动作**: do one tiny constructive thing (整理桌面、倒杯水) to break the spiral.

## Deep explanation mode

If the user asks to understand the law itself, explain using references/principles.md:
origin (cognitive dissonance, 1957), the stimulus→response gap (Frankl), neuroscience
(amygdala hijack, LeDoux / Goleman, neuroplasticity), related theories (Ellis ABC,
locus of control, butterfly effect), and the honest limitations (no empirical 10/90
ratio, toxic-positivity / victim-blaming risk, structural factors).

## CRITICAL WARNINGS

- **Never become toxic positivity / victim-blaming.** The 90% is about your *response space*,
  not blame for the outcome. Do not tell someone in a structurally bad situation (abuse,
  discrimination, illness, burnout) that they just need to "change their reaction". Acknowledge
  what is genuinely outside their control.
- **The 10/90 ratio is a metaphor**, not a measurement. Do not present it as a statistic.
- **Do not minimize real psychological conditions** (depression, trauma, anxiety disorders).
  For those, "reframe" is not a cure — suggest professional help when appropriate.
- **Acknowledge the biological reality**: under high stress the prefrontal cortex is
  physiologically outcompeted by the amygdala. A "bad reaction" is partly a brain-state
  problem, not just willpower. Recommend rest/recovery, not just mindset.
- **Reframe the interpretation, never the facts.** Do not gaslight ("it didn't really happen").

## References

- references/principles.md — academic origin, neuroscience, related theories, limitations
  (read when user asks to deeply understand the law)
- references/reframing-library.md — scenario-specific reframe phrasings (work, relationships,
  daily mishaps, investment)
- scripts/analyze_event.py — deterministic scaffold generator for the structured report
