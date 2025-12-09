import pytest
from vagus.core.llm import query_model

# Test query_model with streaming enabled
def test_query_model_stream(mocker):
    mock_completion_chunk_1 = mocker.Mock()
    mock_completion_chunk_1.choices = [mocker.Mock()]
    mock_completion_chunk_1.choices[0].delta.content = "Hello"

    mock_completion_chunk_2 = mocker.Mock()
    mock_completion_chunk_2.choices = [mocker.Mock()]
    mock_completion_chunk_2.choices[0].delta.content = ", world!"

    mock_completion_chunk_3 = mocker.Mock()
    mock_completion_chunk_3.choices = [mocker.Mock()]
    mock_completion_chunk_3.choices[0].delta.content = None # End of stream

    mock_completion = mocker.Mock(
        return_value=iter([mock_completion_chunk_1, mock_completion_chunk_2, mock_completion_chunk_3])
    )
    mocker.patch('vagus.core.llm.completion', new=mock_completion)
    
    # Patch the new util functions
    mocker.patch('vagus.core.llm.calculate_metrics', return_value={"cost": 0.0})
    mocker.patch('vagus.core.llm.display_metrics')

    messages = [{"role": "user", "content": "test"}]
    
    # Unpack tuple result
    text, metrics = query_model("test-model", messages, stream_output=True)

    assert text == "Hello, world!"
    assert metrics == {"cost": 0.0}
    
    mock_completion.assert_called_once_with(
        model="test-model", messages=messages, temperature=0.7, stream=True
    )

# Test query_model with streaming disabled
def test_query_model_no_stream(mocker):
    mock_completion_chunk_1 = mocker.Mock()
    mock_completion_chunk_1.choices = [mocker.Mock()]
    mock_completion_chunk_1.choices[0].delta.content = "Hello"

    mock_completion_chunk_2 = mocker.Mock()
    mock_completion_chunk_2.choices = [mocker.Mock()]
    mock_completion_chunk_2.choices[0].delta.content = ", world!"

    mock_completion_chunk_3 = mocker.Mock()
    mock_completion_chunk_3.choices = [mocker.Mock()]
    mock_completion_chunk_3.choices[0].delta.content = None

    mock_completion = mocker.Mock(
        return_value=iter([mock_completion_chunk_1, mock_completion_chunk_2, mock_completion_chunk_3])
    )
    mocker.patch('vagus.core.llm.completion', new=mock_completion)
    
    # Patch the new util functions
    mocker.patch('vagus.core.llm.calculate_metrics', return_value={"cost": 0.0})
    mocker.patch('vagus.core.llm.display_metrics')

    messages = [{"role": "user", "content": "test"}]
    
    # Unpack tuple result
    text, metrics = query_model("test-model", messages, stream_output=False)

    assert text == "Hello, world!"
    assert metrics == {"cost": 0.0}

    mock_completion.assert_called_once_with(
        model="test-model", messages=messages, temperature=0.7, stream=True
    )
