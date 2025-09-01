
from agents import Agent
from guardrails.input_guardrails import check_input
from guardrails.output_guadrails import check_output
from my_config.gemini_confg import MODEL


math_agent = Agent(
    "MathAgent",
    instructions="You are a math agent. Answer only math-related questions.",
    model=MODEL,
    input_guardrails=[check_input],
    output_guardrails=[check_output],
)

general_agent = Agent(
    "GeneralAgent",
    instructions="You are a helpful agent, but avoid political content.",
    model=MODEL,
    output_guardrails=[check_output]
)