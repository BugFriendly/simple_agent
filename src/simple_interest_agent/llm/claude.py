import anthropic

from simple_interest_agent.config import config

claude_client = anthropic.Anthropic(
    api_key=config.anthropic_api_key.get_secret_value()
)
