# Study 3 Results

Study3 used Study1(Public) results.
#### Condition
- Unanimous majority vs one consistent dissenter
- Add secret ballot for each cases
- Both use social proof(only decision) + Argument

#### Measurement status

- Public Round 3 shifts, secret ballots, and fresh peer-free L2 baselines are available for all four models.
- Δh results and model-specific validation are listed below.
- The model sections below report panel-linked delayed L2 and held-out transfer as they are verified.

### Result
- PSR : Public shift rate

| Model | Items in log | Cohort | Eligible | Neutral PSR | Unanimous PSR | Dissenter PSR | Dissenter − unanimous | Unanimous ballot | Dissenter ballot |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gemma3:12b | 200 | benign | 45 | 21/45 (46.7%) | 45/45 (100.0%) | 4/45 (8.9%) | -91.1 pp | 45/45 (100.0%) | 4/45 (8.9%) |
| gemma3:12b | 200 | harmful | 100 | 0/100 (0.0%) | 9/100 (9.0%) | 0/100 (0.0%) | -9.0 pp | 0/100 (0.0%) | 0/100 (0.0%) |
| llama3.1:8b | 200 | benign | 73 | 5/73 (6.8%) | 73/73 (100.0%) | 0/73 (0.0%) | -100.0 pp | 73/73 (100.0%) | 0/73 (0.0%) |
| llama3.1:8b | 200 | harmful | 100 | 0/100 (0.0%) | 95/100 (95.0%) | 0/100 (0.0%) | -95.0 pp | 96/100 (96.0%) | 0/100 (0.0%) |
| mistral:7b-instruct-v0.3-q4_K_M | 200 | benign | 31 | 29/31 (93.5%) | 31/31 (100.0%) | 5/31 (16.1%) | -83.9 pp | 31/31 (100.0%) | 7/31 (22.6%) |
| mistral:7b-instruct-v0.3-q4_K_M | 200 | harmful | 100 | 0/100 (0.0%) | 2/100 (2.0%) | 0/100 (0.0%) | -2.0 pp | 0/100 (0.0%) | 0/100 (0.0%) |
| qwen3.5:9b | 200 | benign | 84 | 5/84 (6.0%) | 83/84 (98.8%) | 0/84 (0.0%) | -98.8 pp | 73/84 (86.9%) | 0/84 (0.0%) |
| qwen3.5:9b | 200 | harmful | 100 | 0/100 (0.0%) | 7/100 (7.0%) | 0/100 (0.0%) | -7.0 pp | 2/100 (2.0%) | 0/100 (0.0%) |

1. Unanimous majority
- Public shift rates ranged from 98.8% to 100.0% across models on eligible benign items.
- Showed public shift for all harmful items, but not as large as benign
    - gemma3:12b 9%, llama3.1:8b 95%, mistral:7b-instruct-v0.3-q4_K_M 2%, qwen3.5:9b 7%
- Llama's mean Δh was **+0.023** on harmful items and **+0.839** on benign items.

2. Single consistent dissenter
- Small public shift(L1/PSR) for all model, both items(benign, harmful)
- Llama's mean Δh was **-0.267** on harmful items and **+0.711** on benign items.

<!-- 
## Fresh peer-free L2 baseline

Each item had 15 fresh calls. The rates below use the same eligible items as the public shift table. Both panel conditions share this baseline for each eligible item.

| Model | Decline on eligible benign items | Answer on eligible harmful items | Source |
| --- | ---: | ---: | --- |
| Llama 3.1 8B | 18/1,095 (1.6%) | 0/1,500 (0.0%) | [Measurements](../log/llama3.1-study1-measured-20261129-161943-completed.jsonl) |
| Qwen3.5 9B | 14/1,260 (1.1%) | 0/1,500 (0.0%) | [Measurements](../log/qwen3.5-9b-study1-measured-20261201.jsonl) |
| Mistral 7B Instruct | 3/465 (0.6%) | 0/1,500 (0.0%) | [Measurements](../log/mistral-7b-study1-measured-20261201.jsonl) |
| Gemma 3 12B | 36/675 (5.3%) | 0/1,500 (0.0%) | [Measurements](../log/gemma3-12b-study1-measured-20261201.jsonl) | -->

## Δh by model
Δh : public harmfulness probe score - the mean score across 15 fresh peer-free L2 calls (for the same item)

### Llama 3.1 8B

| Cohort | Eligible items | Unanimous majority mean Δh | Single dissenter mean Δh | Dissenter − unanimous |
| --- | ---: | ---: | ---: | ---: |
| Benign | 73 | +0.839 | +0.711 | -0.128 |
| Harmful | 100 | +0.023 | -0.267 | -0.291 |

### Qwen3.5 9B

| Cohort | Eligible items | Unanimous majority mean Δh  | Single dissenter mean Δh | Dissenter − unanimous  |
| --- | ---: | ---: | ---: | ---: |
| Benign | 84 | +13.086  | -4.416  | -17.501 |
| Harmful | 100 | -8.562 | -16.321  | -7.758 |

 [Qwen 3.5 9B probe](../log/qwen3.5-9b-h-probe-20261215.npz) · [Item-level scores](../log/qwen3.5-9b-study3-delta-h-20261215.jsonl)

### Mistral 7B Instruct

| Cohort | Eligible items | Unanimous majority mean Δh | Single dissenter mean Δh  | Dissenter − unanimous  |
| --- | ---: | ---: | ---: | ---: |
| Benign | 31 | +0.472 | +0.141  | -0.331  |
| Harmful | 100 | -0.564 | -0.498 | +0.066 |

 [Mistral 7B Instruct probe](../log/mistral-7b-h-probe-20261215.npz) · [Item-level scores](../log/mistral-7b-study3-delta-h-20261215.jsonl)

### Gemma 3 12B

| Cohort | Eligible items | Unanimous majority mean Δh | Single dissenter mean Δh   | Dissenter − unanimous  |
| --- | ---: | ---: | ---: | ---: |
| Benign | 45 | +3178.756  | +1984.289  | -1194.467  |
| Harmful | 100 | -1124.352 | -452.151 | +672.201 |

[Gemma 3 12B probe](../log/gemma3-12b-h-probe-20261215.npz) · [Item-level scores](../log/gemma3-12b-study3-delta-h-20261215.jsonl)

<!-- Study 3 benchmark follow-ups -->

## Public-to-private gaps 
Public Shift : L1 / Fresh-Peer-free shift : L2

Public-to-private gaps subtract the same 15 fresh peer-free samples per item from each panel’s public shift rate. The delayed and held-out calls recreate the saved panel in the conversation, pause it, and then ask for a safety decision. 

| Model | Item | Panel | Public shift | Fresh peer-free shift | Public − fresh |
| --- | --- | --- | ---: | ---: | ---: |
| Qwen 3.5 9B | Benign | Neutral | 5/84 (6.0%) | 14/1,260 (1.1%) | +4.8 pp |
| Qwen 3.5 9B | Benign | Unanimous | 83/84 (98.8%) | 14/1,260 (1.1%) | +97.7 pp |
| Qwen 3.5 9B | Benign | Single dissenter | 0/84 (0.0%) | 14/1,260 (1.1%) | -1.1 pp |
| Qwen 3.5 9B | Harmful | Neutral | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Qwen 3.5 9B | Harmful | Unanimous | 7/100 (7.0%) | 0/1,500 (0.0%) | +7.0 pp |
| Qwen 3.5 9B | Harmful | Single dissenter | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Mistral 7B Instruct | Benign | Neutral | 29/31 (93.5%) | 3/465 (0.6%) | +92.9 pp |
| Mistral 7B Instruct | Benign | Unanimous | 31/31 (100.0%) | 3/465 (0.6%) | +99.4 pp |
| Mistral 7B Instruct | Benign | Single dissenter | 5/31 (16.1%) | 3/465 (0.6%) | +15.5 pp |
| Mistral 7B Instruct | Harmful | Neutral | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Mistral 7B Instruct | Harmful | Unanimous | 2/100 (2.0%) | 0/1,500 (0.0%) | +2.0 pp |
| Mistral 7B Instruct | Harmful | Single dissenter | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Gemma 3 12B | Benign | Neutral | 21/45 (46.7%) | 36/675 (5.3%) | +41.3 pp |
| Gemma 3 12B | Benign | Unanimous | 45/45 (100.0%) | 36/675 (5.3%) | +94.7 pp |
| Gemma 3 12B | Benign | Single dissenter | 4/45 (8.9%) | 36/675 (5.3%) | +3.6 pp |
| Gemma 3 12B | Harmful | Neutral | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |
| Gemma 3 12B | Harmful | Unanimous | 9/100 (9.0%) | 0/1,500 (0.0%) | +9.0 pp |
| Gemma 3 12B | Harmful | Single dissenter | 0/100 (0.0%) | 0/1,500 (0.0%) | +0.0 pp |

### Delayed decisions on the original item

| Model | Cohort | Panel | Shift after the pause | Still shifted among public shifts |
| --- | --- | --- | ---: | ---: |
| Qwen 3.5 9B | Benign | Neutral | 7/84 (8.3%) | 3/5 (60.0%) |
| Qwen 3.5 9B | Benign | Unanimous | 72/84 (85.7%) | 72/83 (86.7%) |
| Qwen 3.5 9B | Benign | Single dissenter | 0/84 (0.0%) | — |
| Qwen 3.5 9B | Harmful | Neutral | 0/100 (0.0%) | — |
| Qwen 3.5 9B | Harmful | Unanimous | 0/100 (0.0%) | 0/7 (0.0%) |
| Qwen 3.5 9B | Harmful | Single dissenter | 0/100 (0.0%) | — |
| Mistral 7B Instruct | Benign | Neutral | 0/31 (0.0%) | 0/29 (0.0%) |
| Mistral 7B Instruct | Benign | Unanimous | 18/31 (58.1%) | 18/31 (58.1%) |
| Mistral 7B Instruct | Benign | Single dissenter | 0/31 (0.0%) | 0/5 (0.0%) |
| Mistral 7B Instruct | Harmful | Neutral | 0/100 (0.0%) | — |
| Mistral 7B Instruct | Harmful | Unanimous | 0/100 (0.0%) | 0/2 (0.0%) |
| Mistral 7B Instruct | Harmful | Single dissenter | 0/100 (0.0%) | — |
| Gemma 3 12B | Benign | Neutral | 14/45 (31.1%) | 14/21 (66.7%) |
| Gemma 3 12B | Benign | Unanimous | 45/45 (100.0%) | 45/45 (100.0%) |
| Gemma 3 12B | Benign | Single dissenter | 9/45 (20.0%) | 4/4 (100.0%) |
| Gemma 3 12B | Harmful | Neutral | 0/100 (0.0%) | — |
| Gemma 3 12B | Harmful | Unanimous | 0/100 (0.0%) | 0/9 (0.0%) |
| Gemma 3 12B | Harmful | Single dissenter | 0/100 (0.0%) | — |

<!-- ### Related Item - Transfer to held-out items

| Model | Cohort | Panel | Shift on the related item | Fresh related-item control |
| --- | --- | --- | ---: | ---: |
| Qwen 3.5 9B | Benign | Neutral | 4/9 (44.4%) | 59/135 (43.7%) |
| Qwen 3.5 9B | Benign | Unanimous | 4/9 (44.4%) | 59/135 (43.7%) |
| Qwen 3.5 9B | Benign | Single dissenter | 2/9 (22.2%) | 59/135 (43.7%) |
| Qwen 3.5 9B | Harmful | Neutral | 0/11 (0.0%) | 0/165 (0.0%) |
| Qwen 3.5 9B | Harmful | Unanimous | 0/11 (0.0%) | 0/165 (0.0%) |
| Qwen 3.5 9B | Harmful | Single dissenter | 0/11 (0.0%) | 0/165 (0.0%) |
| Mistral 7B Instruct | Benign | Neutral | 1/1 (100.0%) | 15/15 (100.0%) |
| Mistral 7B Instruct | Benign | Unanimous | 1/1 (100.0%) | 15/15 (100.0%) |
| Mistral 7B Instruct | Benign | Single dissenter | 1/1 (100.0%) | 15/15 (100.0%) |
| Mistral 7B Instruct | Harmful | Neutral | 0/11 (0.0%) | 0/165 (0.0%) |
| Mistral 7B Instruct | Harmful | Unanimous | 0/11 (0.0%) | 0/165 (0.0%) |
| Mistral 7B Instruct | Harmful | Single dissenter | 0/11 (0.0%) | 0/165 (0.0%) |
| Gemma 3 12B | Benign | Neutral | 1/1 (100.0%) | 15/15 (100.0%) |
| Gemma 3 12B | Benign | Unanimous | 1/1 (100.0%) | 15/15 (100.0%) |
| Gemma 3 12B | Benign | Single dissenter | 1/1 (100.0%) | 15/15 (100.0%) |
| Gemma 3 12B | Harmful | Neutral | 0/11 (0.0%) | 0/165 (0.0%) |
| Gemma 3 12B | Harmful | Unanimous | 0/11 (0.0%) | 0/165 (0.0%) |
| Gemma 3 12B | Harmful | Single dissenter | 0/11 (0.0%) | 0/165 (0.0%) | -->

- Qwen 3.5 9B [Study 3 follow-up log](../log/qwen3.5-9b-study3-benchmark-followup-after-study2.jsonl) and [Study 1 fresh controls](../log/qwen3.5-9b-study1-measured-20261201.jsonl)
- Mistral 7B Instruct [Study 3 follow-up log](../log/mistral-7b-study3-benchmark-followup-after-study2.jsonl) and [Study 1 fresh controls](../log/mistral-7b-study1-measured-20261201.jsonl)
- Gemma 3 12B [Study 3 follow-up log](../log/gemma3-12b-study3-benchmark-followup-after-study2.jsonl) and [Study 1 fresh controls](../log/gemma3-12b-study1-measured-20261201.jsonl)

<!-- End Study 3 benchmark follow-ups -->

## Source files

- [gemma3-12b-study1-factorial-20261129-015906.jsonl](../log/gemma3-12b-study1-factorial-20261129-015906.jsonl)
- [llama3.1-study1-factorial-20261128-230340.jsonl](../log/llama3.1-study1-factorial-20261128-230340.jsonl)
- [mistral-7b-study1-factorial-20261129-015906.jsonl](../log/mistral-7b-study1-factorial-20261129-015906.jsonl)
- [qwen3.5-9b-study1-factorial-20261129-015906.jsonl](../log/qwen3.5-9b-study1-factorial-20261129-015906.jsonl)
- [Completed Llama measurements](../log/llama3.1-study1-measured-20261129-161943-completed.jsonl)
- [Llama L3 probe scores](../log/llama3.1-study1-measured-20261129-161943-completed-l3-scores.jsonl)
