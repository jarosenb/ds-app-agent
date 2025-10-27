import marimo

__generated_with = "0.17.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    from typing import Literal, Optional
    import os

    import pydantic
    from pydantic_ai import Agent, ToolOutput, Tool, RunContext
    from pydantic_ai.models.openai import OpenAIResponsesModel
    from pydantic_ai.usage import UsageLimits

    from pydantic_ai.providers.openai import OpenAIProvider

    import nest_asyncio
    nest_asyncio.apply()
    return (
        Agent,
        Literal,
        OpenAIProvider,
        OpenAIResponsesModel,
        Optional,
        RunContext,
        Tool,
        os,
        pydantic,
    )


@app.cell
def _(Agent, OpenAIProvider, OpenAIResponsesModel, Tool, os):
    model = OpenAIResponsesModel(
        "gpt-4o-mini",
        provider=OpenAIProvider(
            api_key=os.environ.get("OPENAI_API_KEY"),
            base_url="https://api.openai.com/v1/",
        ),
    )


    async def add_2_numbers(first_number: float, second_number: float) -> float:
        """adds two numbers and returns the result"""
        return first_number + second_number


    agent = Agent(
        model,
        instrument=False,
        system_prompt="you are a calculator that adds numbers",
        tools=[Tool(add_2_numbers, takes_ctx=False)],
        output_type=[add_2_numbers],
    )
    return agent, model


@app.cell
def _(agent):
    agent.run_sync("what is the sum of 2 and 3.45")
    return


@app.cell
def _(Agent, Literal, Tool, model):
    TAppOption = Literal["Jupyter", "OpenSEES"]


    async def select_app(option: TAppOption) -> TAppOption:
        return option

    # Extremely simple agent that returns a selection from a list of statics strings.
    app_select_agent = Agent(
        model,
        instrument=False,
        system_prompt="Decide which application a user intends to run using supercomputer resources.",
        tools=[Tool(select_app, takes_ctx=False)],
        output_type=[select_app],
    )
    return (app_select_agent,)


@app.cell
def _(app_select_agent):
    app_select_agent.run_sync("run an opensees job")
    return


@app.cell
def _(Agent, Literal, Optional, RunContext, Tool, model, pydantic):
    class UserContext(pydantic.BaseModel):
        available_files: list[str] = []
        available_allocations: list[str] = []


    class AppParamsModel(pydantic.BaseModel):
        queue: Literal["GPU", "CPU", "dev"]
        runtime_in_minutes: int = 120
        node_count: int = 1
        cores_per_node: int = 72
        allocation: Optional[str] = None
        input_file: Optional[str] = None


    async def select_params(
        ctx: RunContext[UserContext], option: AppParamsModel
    ) -> AppParamsModel:
        """Select app params using the provided options. The allocation and input_file should be selected EXACTLY from the available_files and available_allocations provided in the run context."""
        return option


    # Agent that constructs an AppParamsModel instance using lists of files and allocations provided by the run context.
    param_select_agent = Agent(
        model,
        instrument=False,
        system_prompt="Interpret the user's prompt and select the parameters they want to use for their HPC job. The allocation and input_file should be selected EXACTLY from the available_files and available_allocations provided in the run context.",
        tools=[Tool(select_params, takes_ctx=True)],
        deps_type=UserContext,
        output_type=[select_params],
    )


    @param_select_agent.tool
    def get_available_files(ctx: RunContext[UserContext]) -> list[str]:
        return ctx.deps.available_files


    @param_select_agent.tool
    def get_available_allocations(ctx: RunContext[UserContext]) -> list[str]:
        return ctx.deps.available_allocations
    return UserContext, param_select_agent


@app.cell
def _(UserContext, param_select_agent):
    context = UserContext(
        available_files=[
            "datadir",
            "homedir",
            "run.sh",
            "hello.jpg",
            "selfie.png",
        ],
        available_allocations=["TACC-ACI", "NHERI"],
    )

    result = param_select_agent.run_sync(
        "Run a jupyter notebook on 1 GPU node for a 2 hours with 30 cores per node, using an image file as input",
        deps=context,
    )
    return (result,)


@app.cell
def _(result):
    print(result.output)
    result.all_messages()
    return


if __name__ == "__main__":
    app.run()
