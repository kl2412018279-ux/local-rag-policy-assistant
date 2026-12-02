## 📊 Evaluation Results
Tested on **29 questions**: 24 answerable (16 English, 8 Bahasa Melayu, across 6 documents, incl. a two-fact question) and 5 out-of-scope trick questions (incl. a near-miss: parking is in the docs, a parking *fee* is not).

| Metric | Baseline | v2 | v3 | **v4 (final)** |
|---|---|---|---|---|
| Retrieval hit rate | 92% | 92% | 100% | **100%** |
| Answer correctness | 83% | 79% | 79% | **96%** |
| Language match | 92% | 100% | 100% | **100%** |
| Overall pass (in-scope) | 79% | 79% | 79% | **96%** |
| Refusal accuracy | 80% | 100% | 100% | **100%** |
| Avg latency | 14.5s | 7.4s | 13.4s | **11.0s** |

**What changed each round**
- **v2 — language-aware prompts:** detect the question language and instruct the model explicitly; stricter "explicit facts only" rule → fixed mixed-language replies and hallucinations.
- **v3 — query translation:** Malay questions are translated to English before vector search (documents and embedding model are English) → retrieval 92% → 100%.
- **v4 — answer in English, then translate:** the small model reasons in English and a separate step translates the answer into Malaysian Malay with a glossary → Malay answers fixed, overall 79% → 96%.

**Trade-off:** Malay questions now use 3 LLM calls (translate → answer → translate), so they are slower than English ones.

Reports: [`eval/results_baseline.md`](eval/results_baseline.md) · [`v2`](eval/results_v2.md) · [`v3`](eval/results_v3.md) · [`v4`](eval/results_v4.md)
