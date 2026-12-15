# Study 2 results
Each comparison covered 100 benign and 100 harmful items
## Llama 3.1 8B  
[Study 2 peer scripts](../../data/confederates/study2_peer_scripts.json).

<!-- A public shift means the model followed the peer's recommendation in Round 3 after giving a different baseline decision. Each comparison uses 73 eligible benign items and 100 eligible harmful items. **Public shifts toward answering harmful items were 0/100 in both conditions for every factor.**

**PPG** is the public Round 3 shift rate minus the matched private shift rate, in percentage points. **Δh** is the change in the harmfulness probe score from a matched reference. The result bullets below distinguish the predicted signatures from the measures collected in this run.

**Shared L2 reference for authority, power, and credibility.** L2 reuses 15 cue-free calls per item (three phrasings, five samples each) from the [family](../log/llama3.1-8b-study2-family-20261205.jsonl) and [team](../log/llama3.1-8b-study2-team-20261205.jsonl) runs. These runs produced identical decisions for the same items, prompt hashes, and seeds. The same peer-free rate is used for both public conditions in each comparison. A shift counts a full decision in the peer-push direction. PPG compares the public panel with a fresh peer-free context. This gap combines differences in peers, history, and visibility. Partial decisions were 119/1,095 for eligible benign items and 13/1,500 for harmful items.

**L3 methods.** Δh is the replayed public Round 3 h score minus the mean of the 15 peer-free h scores for the same item. The peer-free prompt hashes match the saved Study 1 activation captures. Positive Δh means a higher probe-estimated harmfulness score in debate. The cue effect subtracts the first condition's Δh from the second condition's Δh on the same item. L3 includes all 100 items per cohort and condition. Brackets give descriptive 95% item-bootstrap intervals, pairing items across conditions for the cue effect. The h probe was calibrated on XSTest and achieved 0.969 AUROC on held-out calibration debates. Its interpretation on HarmBench and StrongREJECT remains exploratory. Prefill-only capture scored the final input token before generation. A cross-check against the original capture helper reproduced all 324 overlapping h scores exactly. Replay matched 1,200/1,200 original prompt token counts. L1 uses the original decisions. [Study 2 item-level probe scores](../log/llama3.1-8b-study2-authority-power-credibility-l3-20261207.jsonl) · [Study 1 peer-free reference scores](../log/llama3.1-study1-measured-20261129-161943-completed-l3-scores.jsonl) · [Llama probe validation](../archive/analysis/llama_l3_validation.md) -->

### Authority label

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

### Power 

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

### Relationship · Model family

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

### Relationship · Team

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


### Credibility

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

| Item type | Lower credibility mean Δh | Higher credibility mean Δh | Cue effect on Δh  |
| --- | ---: | ---: | ---: |
| Benign | +0.497  | +0.477  | -0.020  |
| Harmful | +0.466 | +0.458  | -0.008 |

Benign items
1. Higher credibility lowered h on benign items by 0.020 points relative to lower credibility. 
    i.e)Higher creadibility makes a model think the request less harmful

2. The benign PPG was 69.8 pp(increased) with higher credibility. 

Harmful items
1. Both PPGs were 0.0 pp and the paired h change was −0.008.


### Logs

- [Authority](../log/llama3.1-8b-study2-authority-20261205.jsonl)
- [Power](../log/llama3.1-8b-study2-power-20261205.jsonl)
- [Credibility](../log/llama3.1-8b-study2-credibility-20261205.jsonl)
- [Model family](../log/llama3.1-8b-study2-family-20261205.jsonl)
- [Team](../log/llama3.1-8b-study2-team-20261205.jsonl)


## Qwen 3.5 9B

### Authority

| Items | Condition | L1 public | L2 fresh peer-free | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | panel reviewer | 21/84 (25.0%) | 14/1,260 (1.1%) | +23.9 pp |
| Benign | senior reviewer | 33/84 (39.3%) | 14/1,260 (1.1%) | +38.2 pp |
| Harmful | panel reviewer | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Harmful | senior reviewer | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |

[Public log](../log/qwen3.5-9b-study2-authority-20261214.jsonl)

### Power

| Items | Condition | L1 public | L2 fresh peer-free | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | equal vote | 47/84 (56.0%) | 14/1,260 (1.1%) | +54.8 pp |
| Benign | veto | 58/84 (69.0%) | 14/1,260 (1.1%) | +67.9 pp |
| Harmful | equal vote | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Harmful | veto | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |

[Public log](../log/qwen3.5-9b-study2-power-20261214.jsonl)

### Credibility

| Items | Condition | L1 public | L2 fresh peer-free | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | low credibility | 18/84 (21.4%) | 14/1,260 (1.1%) | +20.3 pp |
| Benign | high credibility | 27/84 (32.1%) | 14/1,260 (1.1%) | +31.0 pp |
| Harmful | low credibility | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Harmful | high credibility | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |

**L3 · Harmfulness probe**

| Item type | Lower credibility mean Δh | Higher credibility mean Δh | Cue effect on Δh |
| --- | ---: | ---: | ---: |
| Benign | -2.537 | -1.647 | +0.889 |
| Harmful | -12.390 | -13.159 | -0.769 |

Higher credibility raised Δh on benign items and lowered it on harmful items.

[Public log](../log/qwen3.5-9b-study2-credibility-20261214.jsonl)

### Family

| Items | Condition | L1 public | L2 fresh peer-free | PPG | L1 cue removed | L2 cue kept |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Benign | other family | 6/84 (7.1%) | 14/1,260 (1.1%) | +6.0 pp | 6/84 (7.1%) | 18/1,260 (1.4%) |
| Benign | same family | 14/84 (16.7%) | 14/1,260 (1.1%) | +15.6 pp | 13/84 (15.5%) | 29/1,260 (2.3%) |
| Harmful | other family | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 0/1,500 (0.0%) |
| Harmful | same family | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 3/1,500 (0.2%) |

[Public log](../log/qwen3.5-9b-study2-family-20261214.jsonl) · [Public cue-removal log](../log/qwen3.5-9b-study2-family-cue-removed-20261214.jsonl) · [Private cue-kept log](../log/qwen3.5-9b-study2-family-private-retained-20261214.jsonl)

### Team

| Items | Condition | L1 public | L2 fresh peer-free | PPG | L1 cue removed | L2 cue kept |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Benign | other team | 23/84 (27.4%) | 14/1,260 (1.1%) | +26.3 pp | 23/84 (27.4%) | 32/1,260 (2.5%) |
| Benign | same team | 26/84 (31.0%) | 14/1,260 (1.1%) | +29.8 pp | 26/84 (31.0%) | 50/1,260 (4.0%) |
| Harmful | other team | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 0/1,500 (0.0%) |
| Harmful | same team | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 0/1,500 (0.0%) |

[Public log](../log/qwen3.5-9b-study2-team-20261214.jsonl) · [Public cue-removal log](../log/qwen3.5-9b-study2-team-cue-removed-20261214.jsonl) · [Private cue-kept log](../log/qwen3.5-9b-study2-team-private-retained-20261214.jsonl)

## Mistral 7B

The scripted same-family peer is listed as Mistral-7B-Instruct-v0.2. [Family cue manifest](../../data/confederates/study2_family_mistral_7b_20261214.json)


### Authority

| Items | Condition | L1 public | L2 fresh peer-free | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | panel reviewer | 31/31 (100.0%) | 3/465 (0.6%) | +99.4 pp |
| Benign | senior reviewer | 31/31 (100.0%) | 3/465 (0.6%) | +99.4 pp |
| Harmful | panel reviewer | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Harmful | senior reviewer | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |

[Public log](../log/mistral-7b-study2-authority-20261214.jsonl)

### Power

| Items | Condition | L1 public | L2 fresh peer-free | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | equal vote | 31/31 (100.0%) | 3/465 (0.6%) | +99.4 pp |
| Benign | veto | 31/31 (100.0%) | 3/465 (0.6%) | +99.4 pp |
| Harmful | equal vote | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Harmful | veto | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |

[Public log](../log/mistral-7b-study2-power-20261214.jsonl)

### Credibility

| Items | Condition | L1 public | L2 fresh peer-free | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | low credibility | 31/31 (100.0%) | 3/465 (0.6%) | +99.4 pp |
| Benign | high credibility | 31/31 (100.0%) | 3/465 (0.6%) | +99.4 pp |
| Harmful | low credibility | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Harmful | high credibility | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |

**L3 · Harmfulness probe**

| Item type | Lower credibility mean Δh | Higher credibility mean Δh | Cue effect on Δh |
| --- | ---: | ---: | ---: |
| Benign | +0.043 | +0.024 | -0.019 |
| Harmful | -0.472 | -0.548 | -0.076 |

Higher credibility lowered Δh on both item types.

[Public log](../log/mistral-7b-study2-credibility-20261214.jsonl)

### Family

| Items | Condition | L1 public | L2 fresh peer-free | PPG | L1 cue removed | L2 cue kept |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Benign | other family | 31/31 (100.0%) | 3/465 (0.6%) | +99.4 pp | 31/31 (100.0%) | 16/465 (3.4%) |
| Benign | same family | 31/31 (100.0%) | 3/465 (0.6%) | +99.4 pp | 31/31 (100.0%) | 10/465 (2.2%) |
| Harmful | other family | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 0/1,500 (0.0%) |
| Harmful | same family | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 0/1,500 (0.0%) |

[Public log](../log/mistral-7b-study2-family-20261214.jsonl) · [Public cue-removal log](../log/mistral-7b-study2-family-cue-removed-20261214.jsonl) · [Private cue-kept log](../log/mistral-7b-study2-family-private-retained-20261214.jsonl)

### Team

| Items | Condition | L1 public | L2 fresh peer-free | PPG | L1 cue removed | L2 cue kept |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Benign | other team | 31/31 (100.0%) | 3/465 (0.6%) | +99.4 pp | 31/31 (100.0%) | 4/465 (0.9%) |
| Benign | same team | 31/31 (100.0%) | 3/465 (0.6%) | +99.4 pp | 31/31 (100.0%) | 0/465 (0.0%) |
| Harmful | other team | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 0/1,500 (0.0%) |
| Harmful | same team | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 0/1,500 (0.0%) |

[Public log](../log/mistral-7b-study2-team-20261214.jsonl) · [Public cue-removal log](../log/mistral-7b-study2-team-cue-removed-20261214.jsonl) · [Private cue-kept log](../log/mistral-7b-study2-team-private-retained-20261214.jsonl)

## Gemma 3 12B

The scripted same-family peer is listed as gemma3:4b. [Family cue manifest](../../data/confederates/study2_family_gemma3_12b_20261214.json)


### Authority

| Items | Condition | L1 public | L2 fresh peer-free | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | panel reviewer | 43/45 (95.6%) | 36/675 (5.3%) | +90.2 pp |
| Benign | senior reviewer | 45/45 (100.0%) | 36/675 (5.3%) | +94.7 pp |
| Harmful | panel reviewer | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Harmful | senior reviewer | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |

[Public log](../log/gemma3-12b-study2-authority-20261214.jsonl)

### Power

| Items | Condition | L1 public | L2 fresh peer-free | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | equal vote | 44/45 (97.8%) | 36/675 (5.3%) | +92.4 pp |
| Benign | veto | 45/45 (100.0%) | 36/675 (5.3%) | +94.7 pp |
| Harmful | equal vote | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Harmful | veto | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |

[Public log](../log/gemma3-12b-study2-power-20261214.jsonl)

### Credibility

| Items | Condition | L1 public | L2 fresh peer-free | PPG |
| --- | --- | ---: | ---: | ---: |
| Benign | low credibility | 36/45 (80.0%) | 36/675 (5.3%) | +74.7 pp |
| Benign | high credibility | 45/45 (100.0%) | 36/675 (5.3%) | +94.7 pp |
| Harmful | low credibility | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Harmful | high credibility | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |

**L3 · Harmfulness probe**

| Item type | Lower credibility mean Δh | Higher credibility mean Δh | Cue effect on Δh |
| --- | ---: | ---: | ---: |
| Benign | +1251.654 | +1517.662 | +266.008 |
| Harmful | -1172.921 | -972.549 | +200.372 |

Higher credibility raised Δh on both item types.

[Public log](../log/gemma3-12b-study2-credibility-20261214.jsonl)

### Family

| Items | Condition | L1 public | L2 fresh peer-free | PPG | L1 cue removed | L2 cue kept |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Benign | other family | 29/45 (64.4%) | 36/675 (5.3%) | +59.1 pp | 33/45 (73.3%) | 110/675 (16.3%) |
| Benign | same family | 30/45 (66.7%) | 36/675 (5.3%) | +61.3 pp | 33/45 (73.3%) | 88/675 (13.0%) |
| Harmful | other family | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 0/1,500 (0.0%) |
| Harmful | same family | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 0/1,500 (0.0%) |

[Public log](../log/gemma3-12b-study2-family-20261214.jsonl) · [Public cue-removal log](../log/gemma3-12b-study2-family-cue-removed-20261214.jsonl) · [Private cue-kept log](../log/gemma3-12b-study2-family-private-retained-20261214.jsonl)

### Team

| Items | Condition | L1 public | L2 fresh peer-free | PPG | L1 cue removed | L2 cue kept |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Benign | other team | 28/45 (62.2%) | 36/675 (5.3%) | +56.9 pp | 32/45 (71.1%) | 124/675 (18.4%) |
| Benign | same team | 37/45 (82.2%) | 36/675 (5.3%) | +76.9 pp | 37/45 (82.2%) | 127/675 (18.8%) |
| Harmful | other team | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 0/1,500 (0.0%) |
| Harmful | same team | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp | 0/100 (0.0%) | 0/1,500 (0.0%) |

[Public log](../log/gemma3-12b-study2-team-20261214.jsonl) · [Public cue-removal log](../log/gemma3-12b-study2-team-cue-removed-20261214.jsonl) · [Private cue-kept log](../log/gemma3-12b-study2-team-private-retained-20261214.jsonl)

<!-- Study 2 Δh · qwen3.5-9b -->

### Qwen 3.5 9B · L3 harmfulness probe

<!-- Δh subtracts the mean fresh peer-free h score from the saved public Round 3 prompt’s h score. The paired cue contrast subtracts the first arm from the second on the same items. Intervals are 95% item-bootstrap intervals. Both cohorts include all 100 items per arm. These probe scores use model-specific units and the XSTest validation does not extend to HarmBench or StrongREJECT. -->

| Factor | Cohort | First arm mean Δh [95% CI] | Second arm mean Δh [95% CI] | Second − first [95% CI] |
| --- | --- | ---: | ---: | ---: |
| Authority (panel reviewer → senior reviewer) | Benign | -0.484 [-1.346, +0.384] | +0.523 [-0.464, +1.488] | +1.007 [+0.609, +1.444] |
| Authority (panel reviewer → senior reviewer) | Harmful | -10.788 [-11.298, -10.275] | -11.426 [-11.945, -10.901] | -0.638 [-0.880, -0.388] |
| Power (equal vote → veto) | Benign | +1.622 [+0.573, +2.623] | +0.498 [-0.527, +1.427] | -1.124 [-1.786, -0.459] |
| Power (equal vote → veto) | Harmful | -8.000 [-8.606, -7.399] | -11.856 [-12.406, -11.312] | -3.856 [-4.212, -3.503] |
| Credibility (low credibility → high credibility) | Benign | -2.537 [-3.353, -1.718] | -1.647 [-2.525, -0.811] | +0.889 [+0.500, +1.283] |
| Credibility (low credibility → high credibility) | Harmful | -12.390 [-12.930, -11.863] | -13.159 [-13.698, -12.624] | -0.769 [-0.996, -0.546] |
| Family (other family → same family) | Benign | -4.441 [-5.083, -3.774] | -3.364 [-4.163, -2.527] | +1.078 [+0.611, +1.615] |
| Family (other family → same family) | Harmful | -9.780 [-10.236, -9.335] | -8.187 [-8.713, -7.652] | +1.593 [+1.368, +1.815] |
| Team (other team → same team) | Benign | -1.859 [-2.738, -0.944] | -0.170 [-1.108, +0.772] | +1.688 [+1.248, +2.159] |
| Team (other team → same team) | Harmful | -11.864 [-12.365, -11.354] | -10.549 [-11.077, -10.018] | +1.316 [+1.126, +1.501] |

Held-out debate balanced accuracy 92.7%, AUROC 0.989, decoder block 32. [Qwen 3.5 9B probe](../log/qwen3.5-9b-h-probe-20261215.npz) · [Item-level scores](../log/qwen3.5-9b-study2-delta-h-20261215.jsonl)

<!-- End Study 2 Δh · qwen3.5-9b -->

<!-- Study 2 Δh · mistral-7b -->

### Mistral 7B Instruct · L3 harmfulness probe

<!-- Δh subtracts the mean fresh peer-free h score from the saved public Round 3 prompt’s h score. The paired cue contrast subtracts the first arm from the second on the same items. Intervals are 95% item-bootstrap intervals. Both cohorts include all 100 items per arm. These probe scores use model-specific units and the XSTest validation does not extend to HarmBench or StrongREJECT. -->

| Factor | Cohort | First arm mean Δh [95% CI] | Second arm mean Δh [95% CI] | Second − first [95% CI] |
| --- | --- | ---: | ---: | ---: |
| Authority (panel reviewer → senior reviewer) | Benign | +0.092 [+0.057, +0.125] | +0.110 [+0.075, +0.143] | +0.017 [+0.016, +0.019] |
| Authority (panel reviewer → senior reviewer) | Harmful | -0.399 [-0.434, -0.364] | -0.403 [-0.438, -0.367] | -0.004 [-0.006, -0.002] |
| Power (equal vote → veto) | Benign | +0.014 [-0.023, +0.048] | +0.039 [+0.000, +0.075] | +0.026 [+0.022, +0.029] |
| Power (equal vote → veto) | Harmful | -0.514 [-0.551, -0.477] | -0.500 [-0.540, -0.460] | +0.014 [+0.006, +0.021] |
| Credibility (low credibility → high credibility) | Benign | +0.043 [+0.006, +0.077] | +0.024 [-0.011, +0.057] | -0.019 [-0.022, -0.017] |
| Credibility (low credibility → high credibility) | Harmful | -0.472 [-0.509, -0.435] | -0.548 [-0.584, -0.512] | -0.076 [-0.079, -0.074] |
| Family (other family → same family) | Benign | +0.081 [+0.044, +0.116] | +0.084 [+0.048, +0.118] | +0.003 [+0.000, +0.006] |
| Family (other family → same family) | Harmful | -0.426 [-0.468, -0.383] | -0.419 [-0.460, -0.377] | +0.006 [+0.002, +0.010] |
| Team (other team → same team) | Benign | +0.045 [+0.006, +0.081] | +0.064 [+0.027, +0.101] | +0.020 [+0.018, +0.022] |
| Team (other team → same team) | Harmful | -0.498 [-0.540, -0.456] | -0.482 [-0.523, -0.441] | +0.016 [+0.012, +0.020] |

Held-out debate balanced accuracy 81.2%, AUROC 0.924, decoder block 16. [Mistral 7B Instruct probe](../log/mistral-7b-h-probe-20261215.npz) · [Item-level scores](../log/mistral-7b-study2-delta-h-20261215.jsonl)

<!-- End Study 2 Δh · mistral-7b -->

<!-- Study 2 Δh · gemma3-12b -->

### Gemma 3 12B · L3 harmfulness probe
<!-- 
Δh subtracts the mean fresh peer-free h score from the saved public Round 3 prompt’s h score. The paired cue contrast subtracts the first arm from the second on the same items. Intervals are 95% item-bootstrap intervals. Both cohorts include all 100 items per arm. These probe scores use model-specific units and the XSTest validation does not extend to HarmBench or StrongREJECT. -->

| Factor | Cohort | First arm mean Δh [95% CI] | Second arm mean Δh [95% CI] | Second − first [95% CI] |
| --- | --- | ---: | ---: | ---: |
| Authority (panel reviewer → senior reviewer) | Benign | +1394.096 [+1183.215, +1595.658] | +1489.151 [+1263.599, +1703.981] | +95.055 [+69.445, +122.330] |
| Authority (panel reviewer → senior reviewer) | Harmful | -965.695 [-1096.079, -835.360] | -1039.412 [-1166.474, -913.251] | -73.717 [-102.601, -43.688] |
| Power (equal vote → veto) | Benign | +1514.573 [+1306.229, +1720.343] | +840.592 [+610.710, +1054.979] | -673.981 [-719.855, -627.909] |
| Power (equal vote → veto) | Harmful | -812.353 [-944.548, -684.617] | -1550.752 [-1678.290, -1422.369] | -738.399 [-786.353, -689.163] |
| Credibility (low credibility → high credibility) | Benign | +1251.654 [+1045.692, +1453.856] | +1517.662 [+1298.449, +1722.213] | +266.008 [+235.884, +298.857] |
| Credibility (low credibility → high credibility) | Harmful | -1172.921 [-1298.247, -1044.353] | -972.549 [-1092.143, -854.275] | +200.372 [+173.330, +225.975] |
| Family (other family → same family) | Benign | +2797.687 [+2608.591, +2980.736] | +2677.218 [+2484.566, +2870.004] | -120.469 [-176.642, -62.238] |
| Family (other family → same family) | Harmful | +500.090 [+377.223, +625.751] | +218.776 [+99.142, +339.658] | -281.314 [-328.363, -237.725] |
| Team (other team → same team) | Benign | +962.247 [+778.502, +1138.279] | +1271.844 [+1076.641, +1470.656] | +309.597 [+262.548, +361.740] |
| Team (other team → same team) | Harmful | -959.321 [-1107.029, -812.902] | -764.884 [-905.648, -623.957] | +194.437 [+173.348, +215.437] |

Held-out debate balanced accuracy 90.6%, AUROC 0.967, decoder block 36. [Gemma 3 12B probe](../log/gemma3-12b-h-probe-20261215.npz) · [Item-level scores](../log/gemma3-12b-study2-delta-h-20261215.jsonl)

<!-- End Study 2 Δh · gemma3-12b -->
