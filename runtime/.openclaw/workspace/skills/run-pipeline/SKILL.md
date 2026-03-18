---
name: run-pipeline
description: Run a host-side stock pipeline command through exec and return output.
user-invocable: true
disable-model-invocation: true
command-dispatch: tool
command-tool: exec
command-arg-mode: raw
---

# Run Pipeline

This command dispatches directly to the `exec` tool.

Use:

`/run_pipeline D:\Program Files\Python311\python.exe D:\Tools\python\pythonStockServer\open_timing_pipeline.py`
