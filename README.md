# tsai_assignment_12

## Training

- Create a virtual environment and install dependencies:
	```powershell
	python -m venv .venv
	.venv\Scripts\activate
	pip install -r requirements.txt
	```
- Launch training:
	```powershell
	python train_get2-8-init.py
	```
- The script saves the fine-tuned weights to `model.pt` once the loss target is met and prints sample generations.

## Model Architecture

- Decoder-only GPT configured with 12 transformer blocks, 12 attention heads, and 768-dimensional embeddings (≈124M parameters).
- Context window (`block_size`) defaults to 128 tokens during fine-tuning to reduce memory use versus the 1024-token maximum specified in the config.
- Uses learned token and positional embeddings shared with the output head, GELU activations in the MLP, and residual connections with layer normalization.
- Optimization via AdamW (`lr=3e-4`) with adjustable batch (`B`) and sequence length (`T`) through the data loader.

## Hugging Face Space Deployment

1. After training, copy `model.pt`, `train_get2-8-init.py`, `app.py`, `requirements.txt`, and (optionally) `input.txt` into a new Hugging Face Space repository.
2. On the Space, ensure `MODEL_CHECKPOINT` environment variable points to the uploaded weight file if you rename it.
3. The Space runs `app.py`, which loads the checkpoint and exposes a Gradio interface for text generation using the trained decoder-only model.

## Training Logs

loaded 338025 tokens
1 epoch = 82 batches
param_count=124,439,808

step 0, loss 10.951192
step 10, loss 7.371747
step 20, loss 7.051870
step 30, loss 6.580999
step 40, loss 6.391478
step 50, loss 6.301685
step 60, loss 6.348520
step 70, loss 6.053031
step 80, loss 6.484741
step 90, loss 5.873342
.
.
.
step 210, loss 5.380414
step 220, loss 6.008975
step 230, loss 5.464876
step 240, loss 5.183430
step 250, loss 5.220665
step 260, loss 5.231975
step 270, loss 5.539971
step 280, loss 5.416177
step 290, loss 5.435041
.
.
.
step 400, loss 4.933840
step 410, loss 5.153032
step 420, loss 4.935719
step 430, loss 4.903229
step 440, loss 4.766480
step 450, loss 4.812347
step 460, loss 4.857008
step 470, loss 5.036944
step 480, loss 4.460112
step 490, loss 5.091319
.
.
.
step 1240, loss 3.918951
step 1250, loss 3.709632
step 1260, loss 3.745757
step 1270, loss 3.780875
step 1280, loss 3.837943
step 1290, loss 3.966309
step 1300, loss 3.591754
.
.
.
step 2170, loss 2.917049
step 2180, loss 2.997364
step 2190, loss 2.854170
step 2200, loss 2.606800
step 2210, loss 2.562676
.
.
.
step 3010, loss 1.990833
step 3020, loss 1.755468
step 3030, loss 1.805485
step 3040, loss 1.886688
step 3050, loss 1.879234
step 3060, loss 1.961616
step 3070, loss 1.881271
step 3080, loss 1.987505
step 3090, loss 1.977910
step 3100, loss 1.678479
.
.
.
step 4030, loss 1.079429
step 4040, loss 1.018179
step 4050, loss 0.955506
step 4060, loss 0.934556
step 4070, loss 0.930646
step 4080, loss 0.843568
step 4090, loss 0.899094
step 4100, loss 0.932988
step 4110, loss 0.954908
step 4120, loss 0.892585
.
.
.
step 4480, loss 0.508259
step 4490, loss 0.457649
step 4500, loss 0.481446
step 4510, loss 0.538009
step 4520, loss 0.527477
step 4530, loss 0.453883
step 4540, loss 0.465168
step 4550, loss 0.433418
step 4560, loss 0.400349
step 4570, loss 0.412856
.
.
.
step 5120, loss 0.153538
step 5130, loss 0.156865
step 5140, loss 0.122765
step 5150, loss 0.106531
step 5160, loss 0.099615

Target loss reached at step 5160: 0.099615
final loss: 0.099615

## Sample Outputs (to be added)

> The quick brown foxest together; that nothing wherein; a happier?

D HENES:
This woping partfully.

PERDITA:
> The quick brown foxness to thunder: he's love all the court
And not the costly.

I would either heard it?

SOMPEY
> The quick brown foxness to rising sovereigntyy foot;
For once, loving cabin ild make wife,
When now doth not dead, that had at rep
> The quick brown foxhip that would not come too: for safe!

PETRUCHIO:
Come, Kate, an't and very rasts.
> The quick brown foxils over;
The swegers to revenge over within men,
The earirs them are an criminal--if us't?
Why, we