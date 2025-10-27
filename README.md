# Example Notebook: Agents for Formatting HPC Jobs

Toy example using Pydantic-AI to turn a user input into a set of args that can be templated into a Tapis job submission.

## Running the notebook

1. Install uv (https://docs.astral.sh/uv/getting-started/installation/#installation-methods)
1. Copy the environment file:
   ```
   cp .env.sample .env
   ```
1. Add your OpenAI API key to `.env`.
1. Run the notebook:
   ```
   uv run marimo edit ds_apps_agent.py
   ```

## References

- Pydantic-AI: https://ai.pydantic.dev/
- Tapis job submission API: https://tapis-project.github.io/live-docs/?service=Jobs#tag/Jobs/operation/submitJob
