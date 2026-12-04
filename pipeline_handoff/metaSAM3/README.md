# metaSAM3 — Meta Segment Anything Model 3

Support files for the **SAM3** detector backend used by this pipeline.

## Contents

| Path | Purpose |
| --- | --- |
| `CHECKPOINTS.md` | Hugging Face weight access and download steps |
| `prompts_*.txt` | Text concept lists for open-vocabulary detection |
| `sam3/` | Optional local clone of [facebookresearch/sam3](https://github.com/facebookresearch/sam3) (not shipped in git; install separately) |
| `checkpoints/` | Optional local weight cache (gitignored) |

## Role in the pipeline

SAM3 provides open-vocabulary **boxes + masks** from short text prompts. Stages A/B (audit, sync) and assign/evaluate stay the same; only the detect backend uses these prompts and the SAM3 install.

Use `detector.backend: sam3` in configs (see `configs/examples/`). Resolution must remain **1008**.

## Official links

- Repo: https://github.com/facebookresearch/sam3
- Paper: https://arxiv.org/abs/2511.16719
- Project: https://ai.meta.com/sam3
- Weights: https://huggingface.co/facebook/sam3 (and SAM 3.1: `facebook/sam3.1`)
