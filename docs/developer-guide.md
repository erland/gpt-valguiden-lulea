# Utvecklarguide

Ändra canonical instruktion, policies, Knowledge och vid behov evalsviterna. Ingen handredigering av genererade runtimepaket. De 15 evalsviterna under tests/evals/suites är beteendetester; kör manuellt i varje värdmiljö och dokumentera utfall enligt tests/evals/framework.

Installera Python 3.12 och beroenden: `python -m pip install pyyaml jsonschema`.

```bash
PYTHONDONTWRITEBYTECODE=1 python scripts/lint_gpt_project.py --project-root .
python scripts/build_distributions.py --project-root . --version 1.1.0
python scripts/validate_distributions.py --project-root .
python scripts/validate_generated_delivery.py --project-root . --require-current-targets --project-zip dist/valguiden-project-1.1.0.zip --dist-dir dist
python scripts/validate_domain.py --version 1.1.0
```

Byggmotorfilerna är installerade från GPT Byggaren 1.7.1. CI bygger och validerar alla sex mål. Releasen triggas vid publicerad release och versionen härleds från taggen. Publicera inte utan granskade värdmiljötester; ett byggtest är inte ett evalresultat. Äldre tvåmålsverktyg och instruktioner finns i Git-historiken.
