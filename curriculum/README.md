# Prompt Engineering for Canadian Energy & Infrastructure Policy

A working adaptation of Anthropic's interactive prompt engineering tutorial, rebuilt so every example and
exercise uses the material this team actually handles: IESO procurements, OEB and CER filings, federal impact
assessment, Crown consultation, municipal support, and project permitting.

## Status

**In progress.** Chapters 0–3 are written and runnable. Chapters 4–9 and the appendices are not yet built.

| # | Chapter | File | Status |
|---|---|---|---|
| 0 | Setup | `00_Setup.ipynb` | Done |
| 1 | Basic Prompt Structure | `01_Basic_Prompt_Structure.ipynb` | Done |
| 2 | Being Clear and Direct | `02_Being_Clear_and_Direct.ipynb` | Done |
| 3 | Assigning Roles | `03_Assigning_Roles.ipynb` | Done |
| 4 | Separating Data from Instructions | — | Pending |
| 5 | Formatting Output | — | Pending |
| 6 | Directing and Exposing Reasoning | — | Pending |
| 7 | Using Examples (Few-Shot) | — | Pending |
| 8 | Grounding and Avoiding Hallucinations | — | Pending |
| 9 | Complex Prompts from Scratch | — | Pending |
| A1 | Chaining Prompts | — | Pending |
| A2 | Tool Use | — | Pending |

## Start here

Open `00_Setup.ipynb`, add your Anthropic API key, run the cells, then work through the chapters in order.

## How this differs from the upstream tutorial

The upstream course was written for Claude 3 Haiku in 2024. Three things have changed in the API since, and
the chapters here are built around the current behaviour rather than the old:

- **`temperature` is rejected.** Current models return a 400 on `temperature`, `top_p` and `top_k`.
  Consistency comes from the prompt, not from a sampling parameter.
- **The model reasons by default.** Adaptive thinking is on, controlled by `output_config={"effort": ...}`.
  Chapter 6 is therefore about directing reasoning and forcing it into an auditable output, not about
  getting the model to reason at all.
- **Assistant prefill was removed.** The old "speaking for Claude" technique returns a 400. Chapter 5 uses
  structured outputs (`output_config={"format": ...}`) and XML scaffolding instead.

## Upstream

Forked from [anthropics/prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial).
The original `Anthropic 1P/` and `AmazonBedrock/` directories are left in place at the repository root as
reference and are not maintained here.
