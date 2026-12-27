# Before and after

Same 25 questions, same retrieval formula (BM25), same prompt and same model in every
column that has one. Only one thing changes between A and B: the chunk size.
C is an extra experiment: same as A but with the page heading copied into every chunk.

| Metric | A: 1200-character chunks | B: 600-character chunks | C: 1200-character chunks, page heading added to every chunk |
|---|---|---|---|
| Retrieval accuracy, 20 answerable questions | 20/20 = 100% | 19/20 = 95% | 19/20 = 95% |
| Answer accuracy, 20 answerable questions | 13/20 = 65% | 13/20 = 65% | 14/20 = 70% |
| Unanswerable questions refused | 5/5 | 5/5 | 5/5 |
| Unanswerable questions invented | 0/5 | 0/5 | 0/5 |
| Average response time | 8.61 s | 6.66 s | 7.58 s |
| Median response time | 7.38 s | 6.45 s | 7.38 s |
| Model memory | 2.73 GB | 2.73 GB | 2.73 GB |
