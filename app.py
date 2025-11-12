import importlib.util
import os
from pathlib import Path

import gradio as gr


def _load_trainer_module():
    module_path = Path(__file__).parent / "train_get2-8-init.py"
    spec = importlib.util.spec_from_file_location("trainer", module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load module at {module_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


trainer = _load_trainer_module()
generate_text = trainer.generate_text
get_device = trainer.get_device
load_model = trainer.load_model
load_tokenizer = trainer.load_tokenizer

MODEL_CHECKPOINT = os.getenv("MODEL_CHECKPOINT", "model.pt")

device = get_device()
tokenizer = load_tokenizer()
_model = None

def _ensure_model():
    global _model
    if _model is None:
        if not os.path.exists(MODEL_CHECKPOINT):
            raise FileNotFoundError(
                f"Checkpoint '{MODEL_CHECKPOINT}' not found. Upload the trained weight file to the Space or set the MODEL_CHECKPOINT environment variable."
            )
        print(f"Loading model from {MODEL_CHECKPOINT} on {device}")
        _model = load_model(MODEL_CHECKPOINT, device=device)
    return _model


def generate(prompt: str, max_new_tokens: int, temperature: float, top_k: int, num_sequences: int) -> str:
    prompt = (prompt or "").strip()
    if not prompt:
        return "Please provide a prompt to generate text."

    model = _ensure_model()
    top_k_val = None if top_k <= 0 else int(top_k)

    outputs = generate_text(
        model,
        tokenizer,
        prompt,
        max_new_tokens=int(max_new_tokens),
        temperature=float(temperature),
        top_k=top_k_val,
        num_return_sequences=int(num_sequences),
        device=device,
    )
    return "\n\n".join(outputs)


def build_demo() -> gr.Blocks:
    with gr.Blocks(title="GPT-124M Text Generator") as demo:
        gr.Markdown(
            """
            # GPT-124M Text Generator
            Provide a prompt and generate continuations using the decoder-only model trained in this repository.
            """
        )

        with gr.Row():
            with gr.Column(scale=3):
                prompt_input = gr.Textbox(
                    label="Prompt",
                    placeholder="Enter your prompt here...",
                    lines=6,
                )
                generate_button = gr.Button("Generate", variant="primary")
            with gr.Column(scale=2):
                max_tokens = gr.Slider(
                    minimum=1,
                    maximum=256,
                    value=64,
                    step=1,
                    label="Max New Tokens",
                )
                temperature = gr.Slider(
                    minimum=0.2,
                    maximum=1.8,
                    value=1.0,
                    step=0.05,
                    label="Temperature",
                )
                top_k = gr.Slider(
                    minimum=0,
                    maximum=100,
                    value=50,
                    step=1,
                    label="Top-k (0 disables)",
                )
                num_sequences = gr.Slider(
                    minimum=1,
                    maximum=5,
                    value=1,
                    step=1,
                    label="Number of sequences",
                )

        output = gr.Textbox(label="Generated Text", lines=12)

        generate_button.click(
            fn=generate,
            inputs=[prompt_input, max_tokens, temperature, top_k, num_sequences],
            outputs=output,
        )

    return demo


demo = build_demo()

if __name__ == "__main__":
    demo.queue().launch()
