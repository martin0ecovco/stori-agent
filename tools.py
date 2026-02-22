import io
import contextlib
import os
import pandas as pd
from langchain.tools import tool

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")


@tool
def query_csv(name_or_id: str) -> str:
    """Look up a user's credit data by name or user_id from the CSV file."""
    df = pd.read_csv(os.path.join(DATA_DIR, "credit_scores.csv"))
    mask = (
        df["name"].str.lower().str.contains(name_or_id.lower())
        | df["user_id"].astype(str).eq(name_or_id)
    )
    results = df[mask]
    if results.empty:
        return f"No user found matching '{name_or_id}'."
    return results.to_string(index=False)


@tool
def run_python(code: str) -> str:
    """Execute Python code with pandas and the credit DataFrame pre-loaded as `df`.
    Use for any analytical question: averages, counts, distributions, filters, rankings.
    Print results with print() or assign to a variable named `result`."""
    df = pd.read_csv(os.path.join(DATA_DIR, "credit_scores.csv"))
    stdout_capture = io.StringIO()
    local_ns = {"df": df, "pd": pd}

    try:
        with contextlib.redirect_stdout(stdout_capture):
            exec(code, local_ns)  # noqa: S102
    except Exception as e:
        return f"Error: {e}"

    output = stdout_capture.getvalue().strip()
    if "result" in local_ns and local_ns["result"] is not None:
        r = str(local_ns["result"])
        if r not in output:
            output = (output + "\n" + r).strip()

    return output if output else "Code executed with no output."


@tool
def read_policies() -> str:
    """Read the credit approval/rejection policies."""
    with open(os.path.join(DATA_DIR, "policies.md"), "r") as f:
        return f.read()
