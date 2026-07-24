import json
import ollama
from architecture.prompt_template import get_system_prompt

MODEL_NAME = 'llama3.2'

def check_ollama_status() -> bool:
    """
    Checks if Ollama is running and accessible.
    """
    try:
        # A simple pull or list request to verify connection
        # Since pulling can take a long time, we'll just try to list models
        ollama.list()
        return True
    except Exception as e:
        print(f"Ollama status check failed: {e}")
        return False

def generate_testcases(user_input: str) -> dict:
    """
    Calls the local Ollama model to generate testcases in JSON format.
    """
    system_prompt = get_system_prompt()
    
    messages = [
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': user_input}
    ]
    
    try:
        response = ollama.chat(
            model=MODEL_NAME, 
            messages=messages,
            format='json'  # Force JSON output mode in Ollama
        )
        
        response_text = response['message']['content']
        # Parse the JSON string into a dictionary
        testcases_data = json.loads(response_text)
        return testcases_data
        
    except json.JSONDecodeError as e:
        raise Exception(f"Failed to parse JSON from Ollama response. Error: {e}")
    except Exception as e:
        raise Exception(f"Ollama generation failed: {e}")

if __name__ == "__main__":
    # Simple self-test
    if check_ollama_status():
        print("Ollama is running!")
        # test_result = generate_testcases("User registration page with email and password")
        # print(json.dumps(test_result, indent=2))
    else:
        print("Ollama is NOT running or accessible.")
