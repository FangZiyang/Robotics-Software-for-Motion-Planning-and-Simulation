# A State-of-the-Practice Study of Robotics Software for Motion Planning and Simulation

This repository contains the LaTeX source, figures, supporting measurement data,
and compiled report for Ziyang Fang's Master of Engineering project at McMaster
University.

The study examines 28 open-source robotics software packages using a
State-of-the-Practice methodology. It covers candidate selection, commonality
analysis, repository and documentation measurements, cross-domain comparison,
and anonymized developer evidence.

## Report

The current compiled report is available as
[`Robotics-Software-State-of-Practice.pdf`](Robotics-Software-State-of-Practice.pdf).

The LaTeX entry point is [`main.tex`](main.tex). Chapters are kept in separate
files and included from the entry point.

## Supporting material

- `measurement-data/` contains the public measurement tables and figure-generation script.
- `examples/software-list-counting-result.xlsx` contains the candidate mention-count ranking.
- `examples/sofware-counting-webs.csv` records the candidate-discovery source catalogue.
- `examples/llm-discovery-reproducibility.md` documents the auxiliary LLM discovery step.
- `figures/` contains the figures used by the report.

Mention counts are discovery signals, not measures of software quality or
adoption. Repository measurements are snapshots and should be interpreted with
their collection dates and the limitations described in the report.

## Build

The project builds through Docker; a local TeX installation is not required.
From PowerShell, run:

```powershell
.\build-pdf.ps1
```

The full command sequence and the faster editing build are documented in
[`BUILD.md`](BUILD.md).

## Data and privacy

Only public research artifacts and anonymized, aggregate developer evidence are
included. Recruitment contacts, consent and ethics working files, interview
working materials, supervisor feedback, translations, and local review reports
are intentionally excluded from this public repository.
