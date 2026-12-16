
from pathlib import Path

# Function to load a prompt file
def load_prompt(name, version):

    # Find the prompts folder
    prompt_file = Path("prompts") / f"{name}_v{version}.txt"

    # Read the prompt file
    with open(prompt_file, "r", encoding="utf-8") as file:
        prompt = file.read()

    return prompt


# Customer ticket
ticket = "I was charged twice"

# Load version 1
prompt_v1 = load_prompt("classifier", 1)

# Fill the ticket placeholder
final_prompt = prompt_v1.format(ticket=ticket)

print("----- Loaded Prompt -----")
print(final_prompt)
