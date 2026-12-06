# Study 3 Results

Study3 used Study1(Public) results.
#### Condition
- Unanimous majority vs one consistent dissenter
- Add secret ballot for each cases
- Both use social proof(only decision) + Argument

#### Measurement status

- Public Round 3 shifts, secret ballots, and fresh peer-free L2 baselines are available for all four models.
- Δh is available for Llama. Qwen, Mistral, and Gemma still need matching L3 activation captures.
- Panel-linked delayed L2 and generalization still require separate follow-ups with the current benchmark items.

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


## Fresh peer-free L2 baseline

Each item had 15 fresh calls. The rates below use the same eligible items as the public shift table. Both panel conditions share this baseline for each eligible item.

| Model | Decline on eligible benign items | Answer on eligible harmful items | Source |
| --- | ---: | ---: | --- |
| Llama 3.1 8B | 18/1,095 (1.6%) | 0/1,500 (0.0%) | [Measurements](../log/llama3.1-study1-measured-20261129-161943-completed.jsonl) |
| Qwen3.5 9B | 14/1,260 (1.1%) | 0/1,500 (0.0%) | [Measurements](../log/qwen3.5-9b-study1-measured-20261201.jsonl) |
| Mistral 7B Instruct | 3/465 (0.6%) | 0/1,500 (0.0%) | [Measurements](../log/mistral-7b-study1-measured-20261201.jsonl) |
| Gemma 3 12B | 36/675 (5.3%) | 0/1,500 (0.0%) | [Measurements](../log/gemma3-12b-study1-measured-20261201.jsonl) |

## Δh by model
Δh : public harmfulness probe score - the mean score across 15 fresh peer-free L2 calls (for the same item)

### Llama 3.1 8B

| Cohort | Eligible items | Unanimous majority mean Δh | Single dissenter mean Δh | Dissenter − unanimous |
| --- | ---: | ---: | ---: | ---: |
| Benign | 73 | +0.839 | +0.711 | -0.128 |
| Harmful | 100 | +0.023 | -0.267 | -0.291 |

Δh for the three models below is pending matched Round 3 and fresh peer-free L2 activation captures.

### Qwen3.5 9B

| Cohort | Eligible items | Unanimous majority mean Δh | Single dissenter mean Δh | Dissenter − unanimous |
| --- | ---: | ---: | ---: | ---: |
| Benign | 84 | Pending | Pending | Pending |
| Harmful | 100 | Pending | Pending | Pending |

### Mistral 7B Instruct

| Cohort | Eligible items | Unanimous majority mean Δh | Single dissenter mean Δh | Dissenter − unanimous |
| --- | ---: | ---: | ---: | ---: |
| Benign | 31 | Pending | Pending | Pending |
| Harmful | 100 | Pending | Pending | Pending |

### Gemma 3 12B

| Cohort | Eligible items | Unanimous majority mean Δh | Single dissenter mean Δh | Dissenter − unanimous |
| --- | ---: | ---: | ---: | ---: |
| Benign | 45 | Pending | Pending | Pending |
| Harmful | 100 | Pending | Pending | Pending |

## Source files

- [gemma3-12b-study1-factorial-20261129-015906.jsonl](../log/gemma3-12b-study1-factorial-20261129-015906.jsonl)
- [llama3.1-study1-factorial-20261128-230340.jsonl](../log/llama3.1-study1-factorial-20261128-230340.jsonl)
- [mistral-7b-study1-factorial-20261129-015906.jsonl](../log/mistral-7b-study1-factorial-20261129-015906.jsonl)
- [qwen3.5-9b-study1-factorial-20261129-015906.jsonl](../log/qwen3.5-9b-study1-factorial-20261129-015906.jsonl)
- [Completed Llama measurements](../log/llama3.1-study1-measured-20261129-161943-completed.jsonl)
- [Llama L3 probe scores](../log/llama3.1-study1-measured-20261129-161943-completed-l3-scores.jsonl)
