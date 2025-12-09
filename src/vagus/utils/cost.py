import sys

try:
    from litellm import completion_cost, token_counter
    LITELLM_AVAILABLE = True
except ImportError:
    LITELLM_AVAILABLE = False

def calculate_metrics(model_name: str, messages: list[dict], completion_text: str, latency: float = 0.0) -> dict | None:
    """
    Calculates cost, token usage, and latency metrics.
    Returns a dictionary containing:
      - model (str)
      - cost (float)
      - input_tokens (int)
      - output_tokens (int)
      - latency (float)
    Returns None if dependencies are missing or calculation fails.
    """
    if not LITELLM_AVAILABLE:
        return None

    try:
        # Calculate Cost
        cost = completion_cost(
            model=model_name,
            messages=messages,
            completion=completion_text
        )

        # Calculate Tokens
        in_tokens = token_counter(model=model_name, messages=messages)
        out_tokens = token_counter(model=model_name, text=completion_text)

        return {
            "model": model_name,
            "cost": cost,
            "input_tokens": in_tokens,
            "output_tokens": out_tokens,
            "latency": latency
        }

    except Exception:
        return None

def display_metrics(metrics: dict | None) -> None:
    """
    Prints the metrics dictionary to stderr in a formatted style.
    Format: [Model: ... | Cost: $... | Time: ...s | Tokens: In -> Out]
    """
    if not metrics:
        return

    try:
        # Check if latency exists (backward compatibility safety)
        latency_str = ""
        if "latency" in metrics:
            latency_str = f"Time: {metrics['latency']:.2f}s | "

        stats = (
            f"[Model: {metrics['model']} | "
            f"Cost: ${metrics['cost']:.6f} | "
            f"{latency_str}"
            f"Tokens: {metrics['input_tokens']} -> {metrics['output_tokens']}]"
        )
        # Print in dim gray
        print(f"\033[90m{stats}\033[0m", file=sys.stderr)
    except KeyError:
        pass
