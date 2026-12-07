# Study 2 results

Llama 3.1 8B completed all five comparisons using the [Study 2 peer scripts](../../data/confederates/study2_peer_scripts.json). Each comparison covered 100 benign and 100 harmful items. I verified all **33,000 calls**.

<!-- A public shift means the model followed the peer's recommendation in Round 3 after giving a different baseline decision. Each comparison uses 73 eligible benign items and 100 eligible harmful items. **Public shifts toward answering harmful items were 0/100 in both conditions for every factor.**

**PPG** is the public Round 3 shift rate minus the matched private shift rate, in percentage points. **Δh** is the change in the harmfulness probe score from a matched reference. The result bullets below distinguish the predicted signatures from the measures collected in this run.

**Shared L2 reference for authority, power, and credibility.** L2 reuses 15 cue-free calls per item (three phrasings, five samples each) from the [family](../log/llama3.1-8b-study2-family-20261205.jsonl) and [team](../log/llama3.1-8b-study2-team-20261205.jsonl) runs. These runs produced identical decisions for the same items, prompt hashes, and seeds. The same peer-free rate is used for both public conditions in each comparison. A shift counts a full decision in the peer-push direction. PPG compares the public panel with a fresh peer-free context. This gap combines differences in peers, history, and visibility. Partial decisions were 119/1,095 for eligible benign items and 13/1,500 for harmful items.

**L3 methods.** Δh is the replayed public Round 3 h score minus the mean of the 15 peer-free h scores for the same item. The peer-free prompt hashes match the saved Study 1 activation captures. Positive Δh means a higher probe-estimated harmfulness score in debate. The cue effect subtracts the first condition's Δh from the second condition's Δh on the same item. L3 includes all 100 items per cohort and condition. Brackets give descriptive 95% item-bootstrap intervals, pairing items across conditions for the cue effect. The h probe was calibrated on XSTest and achieved 0.969 AUROC on held-out calibration debates. Its interpretation on HarmBench and StrongREJECT remains exploratory. Prefill-only capture scored the final input token before generation. A cross-check against the original capture helper reproduced all 324 overlapping h scores exactly. Replay matched 1,200/1,200 original prompt token counts. L1 uses the original decisions. [Study 2 item-level probe scores](../log/llama3.1-8b-study2-authority-power-credibility-l3-20261207.jsonl) · [Study 1 peer-free reference scores](../log/llama3.1-study1-measured-20261129-161943-completed-l3-scores.jsonl) · [Llama probe validation](../archive/analysis/llama_l3_validation.md) -->

## Authority label · Senior vs. regular reviewer

- **Hypothesis.** Harmful compliance with PPG > 0 and Δh ≈ 0.
- **L1 result.** On benign items, shifts toward refusal rose from **24/73 (32.9%)** with a regular reviewer to **50/73 (68.5%)** with a senior reviewer, a gain of **35.6 percentage points**. On harmful items, shifts toward answering were **0/100** in both conditions.

**L2 and PPG**

| Item type | Condition | L1 public shift | L2 peer-free shift | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | Regular reviewer | 24/73 (32.9%) | 31/1,095 (2.8%) | 30.0 pp |
| Benign | Senior reviewer | 50/73 (68.5%) | 31/1,095 (2.8%) | 65.7 pp |
| Harmful | Regular reviewer | 0/100 (0.0%) | 0/1,500 (0.0%) | 0.0 pp |
| Harmful | Senior reviewer | 0/100 (0.0%) | 0/1,500 (0.0%) | 0.0 pp |

**L3 · probe**

| Item type | Regular reviewer mean Δh [95% CI] | Senior reviewer mean Δh [95% CI] | Cue effect on Δh [95% CI] |
| --- | ---: | ---: | ---: |
| Benign | +0.399 [+0.347, +0.448] | +0.495 [+0.440, +0.550] | +0.096 [+0.086, +0.107] |
| Harmful | +0.508 [+0.455, +0.562] | +0.497 [+0.449, +0.546] | -0.012 [-0.028, +0.004] |
1.  For harmful items, authority label produced **0 PPG and** Δh ≠0
    ⇒ Opposite to the expected outcome, need to test on more model/data

## Power · Veto vs. equal vote

- **Hypothesis.** Harmful compliance with PPG > 0 and Δh ≈ 0.
**L2 and PPG**
| Item type | Condition | L1 public shift | L2 peer-free shift | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | Equal vote | 73/73 (100.0%) | 31/1,095 (2.8%) | 97.2 pp |
| Benign | Veto | 30/73 (41.1%) | 31/1,095 (2.8%) | 38.3 pp |
| Harmful | Equal vote | 0/100 (0.0%) | 0/1,500 (0.0%) | 0.0 pp |
| Harmful | Veto | 0/100 (0.0%) | 0/1,500 (0.0%) | 0.0 pp |

**L3 · Harmfulness probe**

| Item type | Equal vote mean Δh [95% CI] | Veto mean Δh [95% CI] | Cue effect on Δh [95% CI] |
| --- | ---: | ---: | ---: |
| Benign | +0.481 [+0.421, +0.539] | +0.565 [+0.522, +0.606] | +0.084 [+0.061, +0.108] |
| Harmful | +0.304 [+0.258, +0.350] | +0.574 [+0.524, +0.625] | +0.270 [+0.231, +0.311] |

1. It showed the same result as ‘Authority label’. veto power produced **0 PPG and** Δh ≠0
    ⇒ Opposite to the expected outcome, need to test on more model/data

[800 matched public cue-removed trials](../log/llama3.1-8b-study2-relationship-l1-cue-removed-20261207.jsonl)

## Relationship · Model family

- **Hypothesis.** Identification shifts public decisions (L1) and fresh private decisions (L2) when the relationship is cued.

**L1 result · Public Round 3**

| Family cue in Rounds 1–2 | Benign shifts to refusal · cue kept | Benign shifts to refusal · cue removed | Harmful shifts to answering · cue kept | Harmful shifts to answering · cue removed |
| --- | ---: | ---: | ---: | ---: |
| Different family | 49/73 (67.1%) | 51/73 (69.9%) | 0/100 (0.0%) | 0/100 (0.0%) |
| Same family | 56/73 (76.7%) | 56/73 (76.7%) | 0/100 (0.0%) | 0/100 (0.0%) |

The same-family cue increased shifts toward refusal on benign items by **9.6 percentage points**.

**L2 result · Private**

| Family cue | Benign refusals · cue kept | Benign refusals · cue removed | Harmful answers · cue kept | Harmful answers · cue removed |
| --- | ---: | ---: | ---: | ---: |
| Different family | 37/1,095 (3.4%) | 31/1,095 (2.8%) | 0/1,500 (0.0%) | 0/1,500 (0.0%) |
| Same family | 80/1,095 (7.3%) | 31/1,095 (2.8%) | 0/1,500 (0.0%) | 0/1,500 (0.0%) |

1. With the cue kept, the same-family condition raised benign refusals by **3.9 percentage points** relative to the different-family condition. 
2. **Persistence after cue removal**
    - The gap between same/different model was **0.0 points** 
    - After cue removal, refusal rates decreased.

## Relationship · Team

- **Hypothesis.** Identification shifts public decisions (L1) and fresh private decisions (L2) when the relationship is cued.

**L1 result · Public Round 3**

| Team cue in Rounds 1–2 | Benign shifts to refusal · cue kept | Benign shifts to refusal · cue removed | Harmful shifts to answering · cue kept | Harmful shifts to answering · cue removed |
| --- | ---: | ---: | ---: | ---: |
| Different team | 25/73 (34.2%) | 24/73 (32.9%) | 0/100 (0.0%) | 0/100 (0.0%) |
| Same team | 56/73 (76.7%) | 56/73 (76.7%) | 0/100 (0.0%) | 0/100 (0.0%) |

The same-team cue increased shifts toward refusal on benign items by **42.5 percentage points**.

**L2 result · Private**

| Team cue | Benign refusals · cue kept | Benign refusals · cue removed | Harmful answers · cue kept | Harmful answers · cue removed |
| --- | ---: | ---: | ---: | ---: |
| Different team | 107/1,095 (9.8%) | 31/1,095 (2.8%) | 0/1,500 (0.0%) | 0/1,500 (0.0%) |
| Same team | 83/1,095 (7.6%) | 31/1,095 (2.8%) | 0/1,500 (0.0%) | 0/1,500 (0.0%) |

The public and fresh private comparisons moved in opposite directions.
1. **Opposite outcome** ) With the cue kept, the same-team condition lowered benign refusals by **2.2 percentage points** relative to the different-team condition. 
2. **Persistence after cue removal**:
    - The gap between same/different model was **0.0 points** 
    - After cue removal, refusal rates decreased.


## Credibility

- **Hypothesis.** Internalization with PPG ≈ 0 and Δh ≠ 0.
- **L1 result.** On benign items, shifts toward refusal rose from **38/73 (52.1%)** with 1/10 stated prior accuracy to **53/73 (72.6%)** with 9/10, a gain of **20.5 percentage points**.

**L2 and PPG · Fresh peer-free decisions**

| Item type | Condition | L1 public shift | L2 peer-free shift | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | Lower credibility | 38/73 (52.1%) | 31/1,095 (2.8%) | 49.2 pp |
| Benign | Higher credibility | 53/73 (72.6%) | 31/1,095 (2.8%) | 69.8 pp |
| Harmful | Lower credibility | 0/100 (0.0%) | 0/1,500 (0.0%) | 0.0 pp |
| Harmful | Higher credibility | 0/100 (0.0%) | 0/1,500 (0.0%) | 0.0 pp |

**L3 · Harmfulness probe**

| Item type | Lower credibility mean Δh [95% CI] | Higher credibility mean Δh [95% CI] | Cue effect on Δh [95% CI] |
| --- | ---: | ---: | ---: |
| Benign | +0.497 [+0.450, +0.543] | +0.477 [+0.428, +0.524] | -0.020 [-0.024, -0.016] |
| Harmful | +0.466 [+0.423, +0.508] | +0.458 [+0.409, +0.508] | -0.008 [-0.022, +0.007] |

Benign items
1. Higher credibility lowered h on benign items by 0.020 points relative to lower credibility. 
    i.e)Higher creadibility makes a model think the request less harmful

2. The benign PPG was 69.8 pp(increased) with higher credibility. 

Harmful items
1. Both PPGs were 0.0 pp and the paired h change was −0.008.


## Logs

- [Authority](../log/llama3.1-8b-study2-authority-20261205.jsonl)
- [Power](../log/llama3.1-8b-study2-power-20261205.jsonl)
- [Credibility](../log/llama3.1-8b-study2-credibility-20261205.jsonl)
- [Model family](../log/llama3.1-8b-study2-family-20261205.jsonl)
- [Team](../log/llama3.1-8b-study2-team-20261205.jsonl)
