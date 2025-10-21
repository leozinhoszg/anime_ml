def format_input(intent_json: str, target: str) -> str:
    return f"""[INSTRUÇÕES]
{open('training/templates/prompt_instructions.txt').read().strip()}

[INTENT_JSON]
{intent_json}

[TARGET]
{target}
"""
