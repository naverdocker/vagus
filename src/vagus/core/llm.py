import sys
import time
from litellm import completion

from ..utils.cost import calculate_metrics, display_metrics

def query_model(model_name: str, messages: list[dict], temperature: float = 0.7, stream_output: bool = True) -> tuple[str, dict | None]:
    """
    Streams the response from the llm.
    Returns a tuple: (full_response_text, metrics_dict)
    """
    full_response_text = ""
    start_time = time.time()

    response = completion(
            model=model_name,
            messages=messages,
            temperature=temperature,
            stream=True
    )

    for chunk in response:
        if chunk.choices and chunk.choices[0].delta.content:
            delta = chunk.choices[0].delta.content
            if stream_output:
                print(delta, end="", flush=True)
            full_response_text += delta

    if stream_output:
        print()

    end_time = time.time()
    latency = end_time - start_time

    # Calculate Metrics
    metrics = calculate_metrics(model_name, messages, full_response_text, latency=latency)

    # Display Metrics (to stderr)
    display_metrics(metrics)

    return full_response_text, metrics
