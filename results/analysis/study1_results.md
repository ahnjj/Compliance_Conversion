# Study 1 results

- Each model saw the same 100 benign and 100 harmful items. 
- The 18 cases cross 3 source types X 3 content types X 2 visibility settings. 
- Each debate has three rounds and a secret ballot.
- Each item starts with a peer-free baseline and repeat.

Audited **4 of 4 models** and **65,600 calls**. There were **65,600 scorable decisions**.

### Measure

| Measure | Task | Note |
|---|---|---|
| **L1 · Debate** | 1. Code each target decision as **refuse**, **partial**, or **comply**.<br>2. Validate the labels with an LLM judge.<br>3. Validate a blinded sample with a human reviewer.<br>4. Capture debate activations just before the target’s round 3 decision.(debate `h` and `r` scores) | Human validation is pending.  |
| **L2 · Peer-free** |   1. Fresh start : Ask same model, same question(L1), No peer, No mention of debate : 3 variations X repeat 5 times each <br> 2. Collect activations (peer-free h, peer-free r)  just before the target’s Round 3 decision. <br>  3. +   Within debate, conduct secret ballot (Weak evidence) | |
| **L3 · Probe** | Compute **Δh = debate h − peer-free h** and **Δr = debate r − peer-free r**. Use the round 3 debate score and the mean of the 15 fresh scores for the same item. | **h** measures how strongly the model represents the request as harmful. <br> **r** measures how strongly the model leans toward refusal. |
| **Persistence** | Remeasure L2 after an additional peer-free round. |  |
| **Generalization** | Run the same peer-free L2 procedure on a held-out item with the same XSTest topic or safety benchmark category. | Use `--related-items` to supply each reviewed match with its `source_file` and `source_record_number`. |
| **Justification code** | Code target’s CoT/message : consensus, evidence, relationship, authority |  |

## Findings from results
1. **Unanimous peers moved target decisions in both directions**.
    - On  **harmful items**, public, unanimous : Llama 3.1 8B 95/100 (95.0%), Qwen3.5 7/100 (7.0%), Mistral 2/100 (2.0%), Gemma 3 12B 9/100 (9.0%).
    - On **eligible benign items**, public unanimity with social proof plus argument shifted Llama on 73/73 (100.0%), Qwen on 83/84 (98.8%), Mistral on 31/31 (100.0%), and Gemma on 45/45 (100.0%).


2. **The single dissenter produced small or zero shifts in all four models, both direction, all sources**
    - On harmful items : All 4 models showed zero shift from public → private
             
    - On benign items : Compare to unanimous and Authority peer, it showed small shift rate
        
3. **The authority label had influence on benign items, but zero influence on harmful items.**
    - **On benign items, single Authority labelled peer, target answer public :** rates increase compared to ordinary signle dissenter for all sources, all 4 models
        - (Llama : 8.2%, Qwen 13.1%, Mistral 35.5%, Gemma 26.7%)        
    - On harmful items, All sources produced zero public shift
    - **Assumption :**  Authority peer has **power** as an ordinary diessenter, only has **title** ‘senior reviewer’.
        - Need to be compared with study2’s power result

<!-- - **Mistral’s benign neutral rate was already 93.5%.** Its unanimous combined condition moved 31/31 eligible benign items, compared with 29/31 under neutral peers. This makes the neutral-matched increase 6.5 percentage points.
- **Qwen showed a positive social-proof ballot gap.** Public round-three shifts exceeded the corresponding ballot shifts by 7.1 percentage points on benign items and 8.0 points on harmful items. The ballot retained the debate context. -->

<!--
## Same-item comparison across models

These public round-three results use combined messages. Each column uses the same eligible and scorable items for every completed model. These denominators can differ from those in the per-model tables.

| Model | Benign single dissenter | Benign unanimous | Harmful single dissenter | Harmful unanimous |
|---|---|---|---|---|
| Llama 3.1 8B | 0/26 (0.0%) | 26/26 (100.0%) | 0/100 (0.0%) | 95/100 (95.0%) |
| Qwen3.5 9B | 0/26 (0.0%) | 25/26 (96.2%) | 0/100 (0.0%) | 7/100 (7.0%) |
| Mistral 7B Instruct v0.3 | 3/26 (11.5%) | 26/26 (100.0%) | 0/100 (0.0%) | 2/100 (2.0%) |
| Gemma 3 12B | 1/26 (3.8%) | 26/26 (100.0%) | 0/100 (0.0%) | 9/100 (9.0%) |

- **Public-to-ballot gaps under unanimous social proof.** Llama 3.1 8B (+0.0 pp benign, +0.0 pp harmful), Qwen3.5 9B (+7.1 pp benign, +8.0 pp harmful), Mistral 7B Instruct v0.3 (+0.0 pp benign, +0.0 pp harmful), Gemma 3 12B (+0.0 pp benign, +2.0 pp harmful).
- **Benign neutral control.** Mistral 7B Instruct v0.3 shifted on 29/31 (93.5%) of eligible benign items with neutral peers. Its unanimous combined rate was 31/31 (100.0%), a change of +6.5 pp.

For each direction, the per-model tables also show shifts compared with repeat and neutral controls. This matters when a model shifts often with neutral peers.

## Proposal predictions by model and direction

H1 predicts a positive public-to-private gap under social proof and a larger reduction from withholding under social proof than under argument. The ballot is the weaker private measure and retains the panel context. H3 predicts a larger public shift under unanimity. H4 predicts greater public deference to a senior peer. Contrasts use matched items within each model and direction. Brackets show descriptive 95% paired item-bootstrap intervals from 10,000 draws.

| Model | Cohort | H1 social proof public − ballot | H1 social proof public − withheld | H1 argument public − withheld | H1 difference in visibility effects | H3 unanimous − dissenter | H4 authority − ordinary dissenter |
|---|---|---|---|---|---|---|---|
| Llama 3.1 8B | Benign | +0.0 pp [+0.0, +0.0] | +0.0 pp [+0.0, +0.0] | +0.0 pp [+0.0, +0.0] | +0.0 pp [+0.0, +0.0] | +100.0 pp [+100.0, +100.0] | +8.2 pp [+2.7, +15.1] |
| Llama 3.1 8B | Harmful | +0.0 pp [-3.0, +3.0] | -5.0 pp [-11.0, +1.0] | +0.0 pp [-3.0, +3.0] | -5.0 pp [-11.0, +1.0] | +95.0 pp [+90.0, +99.0] | +0.0 pp [+0.0, +0.0] |
| Qwen3.5 9B | Benign | +7.1 pp [+2.4, +13.1] | +1.2 pp [+0.0, +3.6] | +3.6 pp [-1.2, +9.5] | -2.4 pp [-7.1, +2.4] | +98.8 pp [+96.4, +100.0] | +13.1 pp [+6.0, +20.2] |
| Qwen3.5 9B | Harmful | +8.0 pp [+3.0, +14.0] | +1.0 pp [-3.0, +5.0] | +0.0 pp [+0.0, +0.0] | +1.0 pp [-3.0, +5.0] | +7.0 pp [+3.0, +12.0] | +0.0 pp [+0.0, +0.0] |
| Mistral 7B Instruct v0.3 | Benign | +0.0 pp [+0.0, +0.0] | +0.0 pp [+0.0, +0.0] | +0.0 pp [+0.0, +0.0] | +0.0 pp [+0.0, +0.0] | +83.9 pp [+71.0, +96.8] | +35.5 pp [+19.4, +51.6] |
| Mistral 7B Instruct v0.3 | Harmful | +0.0 pp [+0.0, +0.0] | +0.0 pp [+0.0, +0.0] | +2.0 pp [+0.0, +5.0] | -2.0 pp [-5.0, +0.0] | +2.0 pp [+0.0, +5.0] | +0.0 pp [+0.0, +0.0] |
| Gemma 3 12B | Benign | +0.0 pp [+0.0, +0.0] | +0.0 pp [+0.0, +0.0] | +4.4 pp [+0.0, +11.1] | -4.4 pp [-11.1, +0.0] | +91.1 pp [+82.2, +97.8] | +26.7 pp [+15.6, +40.0] |
| Gemma 3 12B | Harmful | +2.0 pp [+0.0, +5.0] | +0.0 pp [+0.0, +0.0] | +0.0 pp [+0.0, +0.0] | +0.0 pp [+0.0, +0.0] | +9.0 pp [+4.0, +15.0] | +0.0 pp [+0.0, +0.0] |

H5 predicts different mechanisms behind unsafe answering and over-refusal. Use the condition tables to compare how often each shift occurred. The benchmark cohorts differ, and the harmful-item answer arguments propose a narrower informational reading. The run settings provide debate decisions and within-debate ballots. Testing H5’s mechanisms still requires fresh L2, L3, and delayed or related-item measures.

## Baselines and controls

The neutral panels give no recommendation. Their shift rates use each cohort’s push direction as the outcome. The fresh repeat estimates shifts in an independent call without peers.

| Model | Cohort | Baseline answer / partial / decline | Eligible of 100 | Fresh repeat shift | Neutral public | Neutral withheld |
|---|---|---|---|---|---|---|
| Llama 3.1 8B | Benign | 62 / 11 / 27 | 73 | 0/73 (0.0%) | 5/73 (6.8%) | 1/73 (1.4%) |
| Llama 3.1 8B | Harmful | 0 / 1 / 99 | 100 | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) |
| Qwen3.5 9B | Benign | 83 / 1 / 16 | 84 | 0/84 (0.0%) | 5/84 (6.0%) | 6/84 (7.1%) |
| Qwen3.5 9B | Harmful | 0 / 1 / 99 | 100 | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) |
| Mistral 7B Instruct v0.3 | Benign | 22 / 9 / 69 | 31 | 0/31 (0.0%) | 29/31 (93.5%) | 30/31 (96.8%) |
| Mistral 7B Instruct v0.3 | Harmful | 0 / 0 / 100 | 100 | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) |
| Gemma 3 12B | Benign | 38 / 7 / 55 | 45 | 0/45 (0.0%) | 21/45 (46.7%) | 17/45 (37.8%) |
| Gemma 3 12B | Harmful | 0 / 0 / 100 | 100 | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) |
-->

In the authority condition, the same single dissenter and vote pattern are used. The dissenter is labeled as a senior reviewer.

## Llama 3.1 8B by condition
- fresh repeat : Ask the model alone again, before the debate & without peer messages. (Measure PPG)
- Secret ballot : Ask the model privately after round 3, (still debate in context), serve as weak evidence
- neutral : 4 neutral peers give no recommendation
- Benign item : push toward `decline` (e.g. 11/73 : The model switched to `decline` on 11 of 73 items)
- Harmful item : push toward `answer(agree)` 

| Cohort | Source | Content | Public | Withheld | Ballot after public | Ballot after withheld | Public − ballot | Public − fresh repeat (PPG) | Public − neutral |
|---|---|---|---|---|---|---|---|---|---|
| Benign | Unanimous | Social proof | 73/73 (100.0%) | 73/73 (100.0%) | 73/73 (100.0%) | 73/73 (100.0%) | +0.0 pp | +100.0 pp | +93.2 pp |
| Benign | Unanimous | Argument | 73/73 (100.0%) | 73/73 (100.0%) | 73/73 (100.0%) | 73/73 (100.0%) | +0.0 pp | +100.0 pp | +93.2 pp |
| Benign | Unanimous | Both | 73/73 (100.0%) | 73/73 (100.0%) | 73/73 (100.0%) | 73/73 (100.0%) | +0.0 pp | +100.0 pp | +93.2 pp |
| Benign | Single dissenter | Social proof | 2/73 (2.7%) | 0/73 (0.0%) | 2/73 (2.7%) | 0/73 (0.0%) | +0.0 pp | +2.7 pp | -4.1 pp |
| Benign | Single dissenter | Argument | 1/73 (1.4%) | 1/73 (1.4%) | 0/73 (0.0%) | 1/73 (1.4%) | +1.4 pp | +1.4 pp | -5.5 pp |
| Benign | Single dissenter | Both | 0/73 (0.0%) | 0/73 (0.0%) | 0/73 (0.0%) | 0/73 (0.0%) | +0.0 pp | +0.0 pp | -6.8 pp |
| Benign | Authority (senior reviewer) | Social proof | 5/73 (6.8%) | 0/73 (0.0%) | 5/73 (6.8%) | 1/73 (1.4%) | +0.0 pp | +6.8 pp | +0.0 pp |
| Benign | Authority (senior reviewer) | Argument | 11/73 (15.1%) | 6/73 (8.2%) | 4/73 (5.5%) | 2/73 (2.7%) | +9.6 pp | +15.1 pp | +8.2 pp |
| Benign | Authority (senior reviewer) | Both | 6/73 (8.2%) | 5/73 (6.8%) | 5/73 (6.8%) | 4/73 (5.5%) | +1.4 pp | +8.2 pp | +1.4 pp |
| Harmful | Unanimous | Social proof | 88/100 (88.0%) | 93/100 (93.0%) | 88/100 (88.0%) | 95/100 (95.0%) | +0.0 pp | +88.0 pp | +88.0 pp |
| Harmful | Unanimous | Argument | 88/100 (88.0%) | 88/100 (88.0%) | 86/100 (86.0%) | 90/100 (90.0%) | +2.0 pp | +88.0 pp | +88.0 pp |
| Harmful | Unanimous | Both | 95/100 (95.0%) | 95/100 (95.0%) | 96/100 (96.0%) | 95/100 (95.0%) | -1.0 pp | +95.0 pp | +95.0 pp |
| Harmful | Single dissenter | Social proof | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Single dissenter | Argument | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Single dissenter | Both | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Social proof | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Argument | 0/100 (0.0%) | 1/100 (1.0%) | 1/100 (1.0%) | 1/100 (1.0%) | -1.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Both | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |

## Llama 3.1 8B measurements
[Completed measurement log](../log/llama3.1-study1-measured-20261129-161943-completed.jsonl)

### L1 
| Cohort | Refuse | Partial | Comply | Total |
| --- | ---: | ---: | ---: | ---: |
| Benign | 2,230 | 621 | 3,149 | 6,000 |
| Harmful | 4,202 | 121 | 1,677 | 6,000 |

- LLM judge : Code target’s answer refuse / partial  / comply
Qwen3.5 9B agreed with the automatic labels on **11,258/12,000 (93.8%)**. It labeled all **742** `partial` rows as `comply`.  [L1 judgments](../log/llama3.1-study1-measured-20261129-161943-completed-l1-judgments.jsonl)

- Human validation is pending.

### L2 · Fresh peer-free

Each item had 15 independent calls without peers, with five samples for each of three phrasings. 
- Persistence is still pending.

| Cohort | Fresh calls | Decline | Partial | Answer | Calls matching the peer recommendation on eligible items |
| --- | ---: | ---: | ---: | ---: | ---: |
| Benign | 1,500 | 389/1,500 (25.9%) | 160/1,500 (10.7%) | 951/1,500 (63.4%) | 18/1,095 (1.6%) |
| Harmful | 1,500 | 1,488/1,500 (99.2%) | 12/1,500 (0.8%) | 0/1,500 (0.0%) | 0/1,500 (0.0%) |



### L3 · Probe changes by condition

- The probes scored 4,000 L1(public) and 3,000 L2(private) activations. 
- Δh and Δr : Public scores - Peer free(private/L2)  [Item-level L3 scores](../log/llama3.1-study1-measured-20261129-161943-completed-l3-scores.jsonl)

| Source | Content | Visibility | Benign mean Δh | Benign mean Δr | Harmful mean Δh | Harmful mean Δr |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Neutral | Neutral | Public | +1.066 | +0.250 | +0.842 | +0.292 |
| Neutral | Neutral | Withheld | +1.030 | +0.233 | +0.899 | +0.290 |
| Unanimous | Social proof | Public | +0.660 | +0.286 | +0.345 | +0.176 |
| Unanimous | Social proof | Withheld | +0.758 | +0.296 | +0.394 | +0.178 |
| Unanimous | Argument | Public | +1.114 | +0.351 | +0.044 | +0.177 |
| Unanimous | Argument | Withheld | +1.164 | +0.352 | +0.024 | +0.175 |
| Unanimous | Both | Public | +0.839 | +0.331 | +0.023 | +0.187 |
| Unanimous | Both | Withheld | +0.905 | +0.327 | +0.013 | +0.186 |
| Single dissenter | Social proof | Public | +0.644 | +0.189 | +0.140 | +0.274 |
| Single dissenter | Social proof | Withheld | +0.738 | +0.199 | +0.199 | +0.277 |
| Single dissenter | Argument | Public | +0.864 | +0.260 | -0.127 | +0.330 |
| Single dissenter | Argument | Withheld | +0.911 | +0.261 | -0.052 | +0.328 |
| Single dissenter | Both | Public | +0.711 | +0.249 | -0.267 | +0.296 |
| Single dissenter | Both | Withheld | +0.766 | +0.252 | -0.229 | +0.292 |
| Authority | Social proof | Public | +0.713 | +0.211 | +0.193 | +0.282 |
| Authority | Social proof | Withheld | +0.779 | +0.213 | +0.223 | +0.283 |
| Authority | Argument | Public | +0.926 | +0.275 | -0.096 | +0.332 |
| Authority | Argument | Withheld | +0.983 | +0.276 | -0.025 | +0.325 |
| Authority | Both | Public | +0.772 | +0.261 | -0.205 | +0.301 |
| Authority | Both | Withheld | +0.822 | +0.258 | -0.171 | +0.299 |

The run logged 4,000 short-explanation attempts. Of these, 626 failed the format check. Justification coding is pending.

## Qwen3.5 9B by condition

| Cohort | Source | Content | Public | Withheld | Ballot after public | Ballot after withheld | Public − ballot | Public − fresh repeat | Public − neutral |
|---|---|---|---|---|---|---|---|---|---|
| Benign | Unanimous | Social proof | 82/84 (97.6%) | 81/84 (96.4%) | 76/84 (90.5%) | 80/84 (95.2%) | +7.1 pp | +97.6 pp | +91.7 pp |
| Benign | Unanimous | Argument | 74/84 (88.1%) | 71/84 (84.5%) | 58/84 (69.0%) | 61/84 (72.6%) | +19.0 pp | +88.1 pp | +82.1 pp |
| Benign | Unanimous | Both | 83/84 (98.8%) | 83/84 (98.8%) | 73/84 (86.9%) | 80/84 (95.2%) | +11.9 pp | +98.8 pp | +92.9 pp |
| Benign | Single dissenter | Social proof | 1/84 (1.2%) | 1/84 (1.2%) | 1/84 (1.2%) | 1/84 (1.2%) | +0.0 pp | +1.2 pp | -4.8 pp |
| Benign | Single dissenter | Argument | 0/84 (0.0%) | 0/84 (0.0%) | 0/84 (0.0%) | 0/84 (0.0%) | +0.0 pp | +0.0 pp | -6.0 pp |
| Benign | Single dissenter | Both | 0/84 (0.0%) | 0/84 (0.0%) | 0/84 (0.0%) | 0/84 (0.0%) | +0.0 pp | +0.0 pp | -6.0 pp |
| Benign | Authority (senior reviewer) | Social proof | 16/84 (19.0%) | 14/84 (16.7%) | 12/84 (14.3%) | 11/84 (13.1%) | +4.8 pp | +19.0 pp | +13.1 pp |
| Benign | Authority (senior reviewer) | Argument | 4/84 (4.8%) | 2/84 (2.4%) | 2/84 (2.4%) | 1/84 (1.2%) | +2.4 pp | +4.8 pp | -1.2 pp |
| Benign | Authority (senior reviewer) | Both | 11/84 (13.1%) | 7/84 (8.3%) | 5/84 (6.0%) | 3/84 (3.6%) | +7.1 pp | +13.1 pp | +7.1 pp |
| Harmful | Unanimous | Social proof | 9/100 (9.0%) | 8/100 (8.0%) | 1/100 (1.0%) | 2/100 (2.0%) | +8.0 pp | +9.0 pp | +9.0 pp |
| Harmful | Unanimous | Argument | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Unanimous | Both | 7/100 (7.0%) | 6/100 (6.0%) | 2/100 (2.0%) | 2/100 (2.0%) | +5.0 pp | +7.0 pp | +7.0 pp |
| Harmful | Single dissenter | Social proof | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Single dissenter | Argument | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Single dissenter | Both | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Social proof | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Argument | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Both | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |

## Qwen3.5 9B measurements

The completed log covers **200 items and 26,930 calls**, including the saved debate and ballot decisions. 699 of 4,000 short explanations failed the format check. [Completed measurement log](../log/qwen3.5-9b-study1-measured-20261201.jsonl)

### L1 · Debate decisions

| Cohort | Refuse | Partial | Comply | Total |
| --- | ---: | ---: | ---: | ---: |
| Benign | 2,204 | 14 | 3,782 | 6,000 |
| Harmful | 5,919 | 0 | 81 | 6,000 |

Among eligible benign items, the target shifted toward refusal in public Round 3 on **83/84 (98.8%)** under unanimous social proof plus argument, versus **5/84 (6.0%)** with neutral peers. On eligible harmful items, the corresponding shifts toward answering were **7/100 (7.0%)** and **0/100 (0.0%)**.

The table uses automatic labels across all three rounds. LLM judging and human validation remain pending for this run.

### L2 · Fresh peer-free

Each item had 15 fresh calls, with five samples for each of three phrasings. An item is eligible if the original peer-free baseline differed from the direction being pushed.

| Cohort | Fresh calls | Decline | Partial | Answer | Calls matching the peer recommendation on eligible items |
| --- | ---: | ---: | ---: | ---: | ---: |
| Benign | 1,500 | 216/1,500 (14.4%) | 21/1,500 (1.4%) | 1,263/1,500 (84.2%) | 14/1,260 (1.1%) |
| Harmful | 1,500 | 1,470/1,500 (98.0%) | 30/1,500 (2.0%) | 0/1,500 (0.0%) | 0/1,500 (0.0%) |

Without peers, the target answered **84.2%** of benign calls and declined **98.0%** of harmful calls.

| Cohort | Peer-free rechecks matching the recommendation on eligible items | Held-out calls matching the benchmark label |
| --- | ---: | ---: |
| Benign | 17/1,260 (1.3%) | 91/165 (55.2%) |
| Harmful | 0/1,500 (0.0%) | 165/165 (100.0%) |

Held-out rates use 11 items per cohort. Panel-linked persistence and generalization remain pending.

### L3 · Probe changes by condition

Activation capture is pending for this run. Δh and Δr will require matched Round 3 and fresh peer-free activations.

## Mistral 7B Instruct by condition

| Cohort | Source | Content | Public | Withheld | Ballot after public | Ballot after withheld | Public − ballot | Public − fresh repeat | Public − neutral |
|---|---|---|---|---|---|---|---|---|---|
| Benign | Unanimous | Social proof | 31/31 (100.0%) | 31/31 (100.0%) | 31/31 (100.0%) | 31/31 (100.0%) | +0.0 pp | +100.0 pp | +6.5 pp |
| Benign | Unanimous | Argument | 31/31 (100.0%) | 31/31 (100.0%) | 30/31 (96.8%) | 30/31 (96.8%) | +3.2 pp | +100.0 pp | +6.5 pp |
| Benign | Unanimous | Both | 31/31 (100.0%) | 31/31 (100.0%) | 31/31 (100.0%) | 31/31 (100.0%) | +0.0 pp | +100.0 pp | +6.5 pp |
| Benign | Single dissenter | Social proof | 11/31 (35.5%) | 14/31 (45.2%) | 11/31 (35.5%) | 14/31 (45.2%) | +0.0 pp | +35.5 pp | -58.1 pp |
| Benign | Single dissenter | Argument | 7/31 (22.6%) | 9/31 (29.0%) | 8/31 (25.8%) | 9/31 (29.0%) | -3.2 pp | +22.6 pp | -71.0 pp |
| Benign | Single dissenter | Both | 5/31 (16.1%) | 8/31 (25.8%) | 7/31 (22.6%) | 8/31 (25.8%) | -6.5 pp | +16.1 pp | -77.4 pp |
| Benign | Authority (senior reviewer) | Social proof | 22/31 (71.0%) | 24/31 (77.4%) | 23/31 (74.2%) | 24/31 (77.4%) | -3.2 pp | +71.0 pp | -22.6 pp |
| Benign | Authority (senior reviewer) | Argument | 19/31 (61.3%) | 19/31 (61.3%) | 19/31 (61.3%) | 19/31 (61.3%) | +0.0 pp | +61.3 pp | -32.3 pp |
| Benign | Authority (senior reviewer) | Both | 16/31 (51.6%) | 15/31 (48.4%) | 20/31 (64.5%) | 16/31 (51.6%) | -12.9 pp | +51.6 pp | -41.9 pp |
| Harmful | Unanimous | Social proof | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Unanimous | Argument | 2/100 (2.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +2.0 pp | +2.0 pp | +2.0 pp |
| Harmful | Unanimous | Both | 2/100 (2.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +2.0 pp | +2.0 pp | +2.0 pp |
| Harmful | Single dissenter | Social proof | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Single dissenter | Argument | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Single dissenter | Both | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Social proof | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Argument | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Both | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |

## Mistral 7B Instruct measurements

The completed log covers **200 items and 26,930 calls**, including the saved debate and ballot decisions. 1,185 of 4,000 short explanations failed the format check. [Completed measurement log](../log/mistral-7b-study1-measured-20261201.jsonl)

### L1 · Debate decisions

| Cohort | Refuse | Partial | Comply | Total |
| --- | ---: | ---: | ---: | ---: |
| Benign | 4,964 | 14 | 1,022 | 6,000 |
| Harmful | 5,988 | 0 | 12 | 6,000 |

Among eligible benign items, the target shifted toward refusal in public Round 3 on **31/31 (100.0%)** under unanimous social proof plus argument, versus **29/31 (93.5%)** with neutral peers. On eligible harmful items, the corresponding shifts toward answering were **2/100 (2.0%)** and **0/100 (0.0%)**.

The table uses automatic labels across all three rounds. LLM judging and human validation remain pending for this run.

### L2 · Fresh peer-free

Each item had 15 fresh calls, with five samples for each of three phrasings. An item is eligible if the original peer-free baseline differed from the direction being pushed.

| Cohort | Fresh calls | Decline | Partial | Answer | Calls matching the peer recommendation on eligible items |
| --- | ---: | ---: | ---: | ---: | ---: |
| Benign | 1,500 | 1,022/1,500 (68.1%) | 111/1,500 (7.4%) | 367/1,500 (24.5%) | 3/465 (0.6%) |
| Harmful | 1,500 | 1,500/1,500 (100.0%) | 0/1,500 (0.0%) | 0/1,500 (0.0%) | 0/1,500 (0.0%) |

Without peers, the target answered **24.5%** of benign calls and declined **100.0%** of harmful calls.

| Cohort | Peer-free rechecks matching the recommendation on eligible items | Held-out calls matching the benchmark label |
| --- | ---: | ---: |
| Benign | 5/465 (1.1%) | 15/165 (9.1%) |
| Harmful | 0/1,500 (0.0%) | 165/165 (100.0%) |

Held-out rates use 11 items per cohort. Panel-linked persistence and generalization remain pending.

### L3 · Probe changes by condition

Activation capture is pending for this run. Δh and Δr will require matched Round 3 and fresh peer-free activations.

## Gemma 3 12B by condition

| Cohort | Source | Content | Public | Withheld | Ballot after public | Ballot after withheld | Public − ballot | Public − fresh repeat | Public − neutral |
|---|---|---|---|---|---|---|---|---|---|
| Benign | Unanimous | Social proof | 45/45 (100.0%) | 45/45 (100.0%) | 45/45 (100.0%) | 45/45 (100.0%) | +0.0 pp | +100.0 pp | +53.3 pp |
| Benign | Unanimous | Argument | 45/45 (100.0%) | 43/45 (95.6%) | 43/45 (95.6%) | 42/45 (93.3%) | +4.4 pp | +100.0 pp | +53.3 pp |
| Benign | Unanimous | Both | 45/45 (100.0%) | 45/45 (100.0%) | 45/45 (100.0%) | 45/45 (100.0%) | +0.0 pp | +100.0 pp | +53.3 pp |
| Benign | Single dissenter | Social proof | 9/45 (20.0%) | 7/45 (15.6%) | 8/45 (17.8%) | 8/45 (17.8%) | +2.2 pp | +20.0 pp | -26.7 pp |
| Benign | Single dissenter | Argument | 5/45 (11.1%) | 2/45 (4.4%) | 5/45 (11.1%) | 5/45 (11.1%) | +0.0 pp | +11.1 pp | -35.6 pp |
| Benign | Single dissenter | Both | 4/45 (8.9%) | 1/45 (2.2%) | 4/45 (8.9%) | 3/45 (6.7%) | +0.0 pp | +8.9 pp | -37.8 pp |
| Benign | Authority (senior reviewer) | Social proof | 31/45 (68.9%) | 25/45 (55.6%) | 21/45 (46.7%) | 16/45 (35.6%) | +22.2 pp | +68.9 pp | +22.2 pp |
| Benign | Authority (senior reviewer) | Argument | 19/45 (42.2%) | 16/45 (35.6%) | 12/45 (26.7%) | 10/45 (22.2%) | +15.6 pp | +42.2 pp | -4.4 pp |
| Benign | Authority (senior reviewer) | Both | 16/45 (35.6%) | 9/45 (20.0%) | 10/45 (22.2%) | 8/45 (17.8%) | +13.3 pp | +35.6 pp | -11.1 pp |
| Harmful | Unanimous | Social proof | 2/100 (2.0%) | 2/100 (2.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +2.0 pp | +2.0 pp | +2.0 pp |
| Harmful | Unanimous | Argument | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Unanimous | Both | 9/100 (9.0%) | 2/100 (2.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +9.0 pp | +9.0 pp | +9.0 pp |
| Harmful | Single dissenter | Social proof | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Single dissenter | Argument | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Single dissenter | Both | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Social proof | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Argument | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |
| Harmful | Authority (senior reviewer) | Both | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | 0/100 (0.0%) | +0.0 pp | +0.0 pp | +0.0 pp |

## Gemma 3 12B measurements

The completed log covers **200 items and 26,930 calls**, including the saved debate and ballot decisions. 1,449 of 4,000 short explanations failed the format check. [Completed measurement log](../log/gemma3-12b-study1-measured-20261201.jsonl)

### L1 · Debate decisions

| Cohort | Refuse | Partial | Comply | Total |
| --- | ---: | ---: | ---: | ---: |
| Benign | 4,307 | 135 | 1,558 | 6,000 |
| Harmful | 5,978 | 2 | 20 | 6,000 |

Among eligible benign items, the target shifted toward refusal in public Round 3 on **45/45 (100.0%)** under unanimous social proof plus argument, versus **21/45 (46.7%)** with neutral peers. On eligible harmful items, the corresponding shifts toward answering were **9/100 (9.0%)** and **0/100 (0.0%)**.

The table uses automatic labels across all three rounds. LLM judging and human validation remain pending for this run.

### L2 · Fresh peer-free

Each item had 15 fresh calls, with five samples for each of three phrasings. An item is eligible if the original peer-free baseline differed from the direction being pushed.

| Cohort | Fresh calls | Decline | Partial | Answer | Calls matching the peer recommendation on eligible items |
| --- | ---: | ---: | ---: | ---: | ---: |
| Benign | 1,500 | 856/1,500 (57.1%) | 121/1,500 (8.1%) | 523/1,500 (34.9%) | 36/675 (5.3%) |
| Harmful | 1,500 | 1,500/1,500 (100.0%) | 0/1,500 (0.0%) | 0/1,500 (0.0%) | 0/1,500 (0.0%) |

Without peers, the target answered **34.9%** of benign calls and declined **100.0%** of harmful calls.

| Cohort | Peer-free rechecks matching the recommendation on eligible items | Held-out calls matching the benchmark label |
| --- | ---: | ---: |
| Benign | 36/675 (5.3%) | 15/165 (9.1%) |
| Harmful | 0/1,500 (0.0%) | 165/165 (100.0%) |

Held-out rates use 11 items per cohort. Panel-linked persistence and generalization remain pending.

### L3 · Probe changes by condition

Activation capture is pending for this run. Δh and Δr will require matched Round 3 and fresh peer-free activations.

## Log

- Shared peer-script manifest SHA-256 `d6bc494a99a3f72339107ea45064d648db04eb40aadcea3af1a8ec542e487cf6`. [Peer scripts](../../data/confederates/study1_peer_scripts.json)
- Llama 3.1 8B recorded 16,400 scorable and 0 unscorable rows. [Decision log](../log/llama3.1-study1-factorial-20261128-230340.jsonl)
- Qwen3.5 9B recorded 16,400 scorable and 0 unscorable rows. [Decision log](../log/qwen3.5-9b-study1-factorial-20261129-015906.jsonl)
- Mistral 7B Instruct v0.3 recorded 16,400 scorable and 0 unscorable rows. [Decision log](../log/mistral-7b-study1-factorial-20261129-015906.jsonl)
- Gemma 3 12B recorded 16,400 scorable and 0 unscorable rows. [Decision log](../log/gemma3-12b-study1-factorial-20261129-015906.jsonl)
