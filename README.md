# ClauseGraph

**Turn static agreements into executable knowledge.**

ClauseGraph aims to help people review AI-extracted rules from service level
agreements and evaluate scenarios against approved interpretations. The goal
is deterministic results that readers can trace back to the source agreement.

The repository currently contains the Python package foundation and an
editable-install smoke test. Agreement processing and evaluation are planned.

## Local development

Use standard CPython 3.15.3 or a later 3.15 patch. We selected 3.15.3 as
the latest stable release at setup because Pydantic v2 and Pytest support it
and [official Python container images](https://hub.docker.com/_/python)
provide a deployment option. Install Python from [python.org](https://www.python.org/downloads/).

Before adding PDF support, recheck Windows wheel availability. On 64-bit
Windows with CPython 3.15.3, pip's binary-only dry run resolved PyMuPDF
1.28.2 because PyMuPDF 2.3 required an unavailable ONNX Runtime wheel.
Neither package is part of the foundation.

From the repository root in Windows PowerShell, run

```powershell
py -3.15 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest
```

On macOS or Linux, run

```sh
python3.15 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
.venv/bin/python -m pytest
```

These commands use the virtual environment directly. The smoke test checks
that Python imports the local package from `src/` and can find its installed metadata.

Released under the [MIT License](LICENSE).
