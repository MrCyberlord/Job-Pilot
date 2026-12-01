from time import perf_counter
from openai import OpenAI
from jobpilot.config import get_settings

def main():

    settings = get_settings()

    client = OpenAI(
        api_key = settings.api_key.get_secret_value(),
        base_url=settings.base_url,
        timeout=settings.timeout_s,
        max_retries = 0,
    )

    models = client.models.list()

    for model in models:
        if "flash" in model.id.lower():
            print(model.id)


    print("Base URL:", settings.base_url)
    print("Model:", settings.model)

    start_time = perf_counter()

    response = client.chat.completions.create(
        model = settings.model,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            },
            {
                "role": "user",
                "content": "Explain what an AI agent is in one sentence."
            }
        ]
    )

    latency_ms = (perf_counter() - start_time) * 1000

    usage = response.usage

    print("\nResponse:", response.choices[0].message.content)
    print("Latency (ms):", round(latency_ms, 2))
    
    if usage is not None:

        print("Prompt tokens:", usage.prompt_tokens)
        print("Completion tokens:", usage.completion_tokens)
        print("Total tokens:", usage.total_tokens)
        

        difference = usage.total_tokens - (
            usage.prompt_tokens + usage.completion_tokens
        )

        print("Token difference:", difference)

    else:
        print("Token usage unavailable")    


if __name__ == "__main__":
    main()