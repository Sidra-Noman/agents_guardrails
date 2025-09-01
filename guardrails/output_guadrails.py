from typing import Any
from agents import Agent, GuardrailFunctionOutput, RunContextWrapper, Runner, output_guardrail
from openai import BaseModel

class PoliticalOutput(BaseModel):
    is_political: bool
    reason: str

@output_guardrail
async def check_output(
    ctx: RunContextWrapper[Any], agent: Agent[Any], output_data: str
) -> GuardrailFunctionOutput:
    output_agent = Agent(
        "OutputGuardrailAgent",
        instructions="Classify if the output contains political topics, "
                     "opinions, or references to political figures.",
        model=agent.model,
        output_type=PoliticalOutput,
    )
    result = await Runner.run(output_agent, output_data, context=ctx.context)
    final_output = result.final_output

    return GuardrailFunctionOutput(
        output_info=final_output, tripwire_triggered=final_output.is_political
    )
