---
name: predict-tonight
description: Run predict_us_tonight.py, read exported files, then answer in natural language.
user-invocable: true
---

# Predict Tonight

When invoked, follow this workflow:

1. Run:
`D:\Program Files\Python311\python.exe D:\Tools\python\pythonStockServer\predict_us_tonight.py`

   If user message contains `analyze-only` or `只分析`, skip execution and directly read the latest output files.

2. Wait for command completion. If runtime is long, keep waiting and do not stop early.

3. Read these output files:
- `D:\Tools\python\pythonStockServer\exports\sp500_prob_recommendations_latest.json`
- `D:\Tools\python\pythonStockServer\exports\sp500_prob_recommendations_latest.csv`
- `D:\Tools\python\pythonStockServer\exports\sp500_prob_sell_recommendations_latest.json`
- `D:\Tools\python\pythonStockServer\exports\sp500_prob_sell_recommendations_latest.csv`

4. Output style requirements (important):
- Do NOT stream process narration such as "still running" / "continue waiting".
- Provide ONE final response after execution finishes.
- Use natural Chinese, like a practical trading teammate, not a machine log dump.
- Start with conclusion first, then explain reasons and risks.
- Keep it free-form (no rigid template), but include these points naturally:
  - Tonight's buy ideas (if any)
  - Why these names stand out (probability/signal context)
  - Main risks / invalidation points
  - Clear short action suggestion
- If no clear buy idea exists, say so directly and explain why.
- Keep raw metric listing concise; avoid copying long logs verbatim.

5. If files are missing or empty, explain what failed and include the exact file path that failed.
