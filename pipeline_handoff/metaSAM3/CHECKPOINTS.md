# SAM 3 checkpoints

Weights are **not** shipped in this repository. They are hosted on Hugging Face and usually need access approval.

## Steps (once per machine)

1. Request access: https://huggingface.co/facebook/sam3  
   (For newer weights see https://huggingface.co/facebook/sam3.1 — needs a matching `sam3` code version.)
2. Create a token: https://huggingface.co/settings/tokens
3. Authenticate on the inference machine:

```bash
pip install -U huggingface_hub
hf auth login
# paste token
```

4. First model load downloads weights (official API):

```python
from sam3.model_builder import build_sam3_image_model
model = build_sam3_image_model()  # load_from_HF=True by default
```

Or via Transformers:

```python
from transformers import Sam3Model, Sam3Processor
model = Sam3Model.from_pretrained("facebook/sam3")
processor = Sam3Processor.from_pretrained("facebook/sam3")
```

5. Optional: cache weights under `metaSAM3/checkpoints/` (large files; gitignored via `*.pth` / `checkpoints/`).
