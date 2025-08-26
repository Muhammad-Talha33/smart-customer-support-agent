from typing import Any
from agents import Agent, GuardrailFunctionOutput, RunContextWrapper, Runner, TResponseInputItem, input_guardrail
from pydantic import BaseModel

from my_confg.gemini_confg import MODEL


class CheckInput(BaseModel):
    is_negative_input:bool


@input_guardrail
async def check_input(
    ctx: RunContextWrapper[Any], agent: Agent[Any], input_data: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
    # print("input_data : ", input_data)

    input_agent = Agent(
        "InputGuardrailAgent",
        instructions="Check and verify if user input is offensive or negative.",
        model=MODEL,
        output_type=CheckInput,
    )
    result = await Runner.run(input_agent, input_data, context=ctx.context)
    # final_output = result.final_output
    # print(final_output)

    return GuardrailFunctionOutput(
        output_info=result.final_output, tripwire_triggered= result.final_output.is_negative_input
    )
