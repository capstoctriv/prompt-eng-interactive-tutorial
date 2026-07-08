# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

This is Anthropic's Prompt Engineering Interactive Tutorial: a set of Jupyter notebooks that teach prompt engineering through lessons and graded exercises. There is no application code, build system, or test suite — the "product" is the notebooks themselves, and changes are almost always edits to notebook cells or their supporting `hints.py` files.

The tutorial exists in two parallel editions that must be kept in sync content-wise but use different SDKs:

- **`Anthropic 1P/`** — uses the Anthropic first-party Python SDK (`anthropic.Anthropic(api_key=...)`) directly against the Anthropic API.
- **`AmazonBedrock/`** — the same course adapted for AWS Bedrock, itself split into two SDK variants:
  - `AmazonBedrock/boto3/` — calls Bedrock via raw `boto3` (`bedrock-runtime` client, manual JSON request/response bodies).
  - `AmazonBedrock/anthropic/` — calls Bedrock via the Anthropic SDK's `AnthropicBedrock` client (same `messages.create` interface as the 1P edition).

Each of the three notebook sets (`Anthropic 1P`, `AmazonBedrock/boto3`, `AmazonBedrock/anthropic`) contains the **same 9 chapters + appendix**, numbered identically (`00_Tutorial_How-To.ipynb` through `10_4_Appendix_Search_and_Retrieval.ipynb`). When editing lesson content, prose, or exercises in one chapter, check whether the equivalent chapter in the other edition(s) needs the same change — the wording and exercises are intentionally near-identical across editions, differing mainly in the API setup cell.

## Repository structure

```
README.md                          # 1P edition course overview + table of contents
Anthropic 1P/
  00_Tutorial_How-To.ipynb         # API key setup, get_completion() helper, usage notes
  01..09_*.ipynb                   # one notebook per chapter (lesson + exercises)
  10_*_Appendix_*.ipynb            # appendix: chaining, tool use, search & retrieval
  hints.py                         # exercise_N_M_hint / exercise_N_M_solution string constants
AmazonBedrock/
  README.md                        # Bedrock edition overview
  CONTRIBUTING.md                  # AWS-samples contribution guidelines (issues/PRs, code of conduct)
  LICENSE
  requirements.txt                 # pinned deps: boto3, botocore, awscli, anthropic
  cloudformation/workshop-v1-final-cfn.yml  # SageMaker notebook instance CFN template for running the workshop on AWS
  boto3/          *.ipynb                   # same chapters, raw boto3 Bedrock calls; imports hints from utils/
  anthropic/      *.ipynb                   # same chapters, AnthropicBedrock client; imports hints from utils/
  utils/hints.py                            # shared hints/solutions module used by BOTH boto3/ and anthropic/ editions
```

## How the notebooks are wired together

Every chapter notebook depends on a one-time setup step performed in `00_Tutorial_How-To.ipynb` for that edition, using Jupyter's `%store` magic to persist variables across notebooks in the same kernel/session:

- **Anthropic 1P**: sets `API_KEY` and `MODEL_NAME`, then `%store` them. Every subsequent notebook's setup cell does `%store -r API_KEY` / `%store -r MODEL_NAME` and defines a local `get_completion(prompt, system_prompt="")` using `anthropic.Anthropic(api_key=API_KEY).messages.create(...)`.
- **AmazonBedrock/boto3**: sets `MODEL_NAME` (a Bedrock model ID like `anthropic.claude-3-haiku-20240307-v1:0`) and `AWS_REGION` (from the active `boto3.Session()`), stores both, and each notebook defines `get_completion(prompt)` that builds a JSON body and calls `bedrock.invoke_model(...)`.
- **AmazonBedrock/anthropic**: same stored `MODEL_NAME`/`AWS_REGION`, but `get_completion` uses `AnthropicBedrock(aws_region=AWS_REGION).messages.create(...)`.

Because of `%store`, notebooks within one edition must be run **in order, starting from `00_...ipynb`**, within the same Jupyter session — running a later chapter fresh in a new kernel without first running `00` (or without a prior `%store` in that kernel) will fail on `%store -r`.

Exercise cells follow a consistent pattern — when adding or modifying an exercise, preserve this shape:
```python
# Prompt - this is the only field you should change
PROMPT = "[Replace this text]"

response = get_completion(PROMPT)

def grade_exercise(text):
    # regex/substring check against expected content
    ...

print(response)
print("\n--------------------------- GRADING ---------------------------")
print("This exercise has been correctly solved:", grade_exercise(response))
```
Each graded exercise has a matching hint (and sometimes a solution) constant named `exercise_<chapter>_<number>_hint` / `_solution`. There are only two hints files in the repo:
- `Anthropic 1P/hints.py`, imported locally, e.g. `from hints import exercise_1_1_hint; print(exercise_1_1_hint)`.
- `AmazonBedrock/utils/hints.py`, imported as a package from **both** `AmazonBedrock/boto3/` and `AmazonBedrock/anthropic/` notebooks, e.g. `from utils import hints; print(hints.exercise_1_1_hint)`. Keep this file's constants correct for both Bedrock editions since they share it.

Keep hint/solution text consistent with whatever the grading regex in the exercise cell actually checks for.

## Working with notebooks

There is no notebook-wide build, lint, or test command in this repo — validate changes by opening the notebook and re-running cells top to bottom (`Shift+Enter`), or executing headlessly, e.g.:
```bash
jupyter nbconvert --to notebook --execute "Anthropic 1P/01_Basic_Prompt_Structure.ipynb" --output /tmp/out.ipynb
```
Running exercise cells requires a live API key (Anthropic 1P) or configured AWS credentials with Bedrock model access (AmazonBedrock editions), so full execution isn't always possible in a sandboxed environment — in that case, review notebook JSON/cell source directly for correctness (matching prompt/grading/hint wiring) rather than claiming the exercise was verified end-to-end.

Notebooks are stored as JSON; prefer making targeted cell-content edits (matching the existing markdown/code cell boundaries) over regenerating a notebook wholesale, to avoid churning unrelated metadata/output fields in the diff.

`AmazonBedrock/requirements.txt` pins exact versions (`boto3==1.34.74`, `anthropic==0.21.3`, etc.) — the tutorial targets **Claude 3 Haiku** (`claude-3-haiku-20240307` / `anthropic.claude-3-haiku-20240307-v1:0`) at `temperature=0.0` throughout, for deterministic, cheap responses. If you touch a model name or version pin, check whether other notebooks/README chapter references need the same update.
