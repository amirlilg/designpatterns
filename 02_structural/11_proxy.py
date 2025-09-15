import time

class LanguageModel:
    """The common interface for both the Real LLM and its Proxy."""
    def query(self, prompt: str) -> str:
        raise NotImplementedError

class LargeLanguageModel(LanguageModel):
    """The 'Real Subject': a heavy object that is slow to initialize."""
    def __init__(self, model_name: str):
        self.model_name = model_name
        self._load_model()

    def _load_model(self):
        """Simulates a long loading process."""
        print(f"Loading large model '{self.model_name}' into memory...")
        time.sleep(5) # Simulate 5 seconds of loading
        print(f"'{self.model_name}' loaded successfully!")

    def query(self, prompt: str) -> str:
        print(f"Querying {self.model_name}: '{prompt}'")
        return f"Response from {self.model_name} for '{prompt}'"
    
class LLMProxy(LanguageModel):
    """The 'Proxy': controls access and creation of the Real Subject."""
    def __init__(self, model_name: str):
        self.model_name = model_name
        self._real_llm = None # The real object is not created yet

    def query(self, prompt: str) -> str:
        """
        The key method: it creates the real LLM only on the first call.
        """
        if self._real_llm is None:
            print("Proxy: First query received. Initializing the real LLM now.")
            self._real_llm = LargeLanguageModel(self.model_name)
        
        # All subsequent calls are simply forwarded to the real object.
        return self._real_llm.query(prompt)

# --- Client Code ---
print("--- Using the Proxy ---")
# 1. Creating the proxy is instantaneous. The real model is NOT loaded yet.
start_time = time.time()
llm_proxy = LLMProxy("Gemini-Pro-Large")
print(f"Proxy created in {time.time() - start_time:.2f} seconds. No model loaded.")

# 2. The first call to 'query' will trigger the 5-second loading process.
start_time = time.time()
print("\nMaking the first query...")
response1 = llm_proxy.query("What is the capital of France?")
print(f"Response: {response1}")
print(f"Second query completed in {time.time() - start_time:.2f} seconds.")


# 3. All subsequent calls are fast because the real model is already loaded.
print("\nMaking a second query...")
start_time = time.time()
response2 = llm_proxy.query("What is the speed of light?")
print(f"Response: {response2}")
print(f"Second query completed in {time.time() - start_time:.2f} seconds.")