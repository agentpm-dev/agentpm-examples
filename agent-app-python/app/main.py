import json
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.tools import Tool
from langchain_core.prompts import ChatPromptTemplate

from app.settings import OPENAI_API_KEY
from app.callbacks import VerboseHandler

# --- 1) Load tools via AgentPM SDK ---
from agentpm import load

# Tool specs: namespace/name@version
print("Loading tools from AgentPM…")
scrape_tool = load("@zack/wikipedia-scrape@0.1.5", with_meta=True)
summarize_tool = load(
    "@zack/summarize-text@0.1.12",
    with_meta=True,
    env={"OPENAI_API_KEY": OPENAI_API_KEY},
)
translate_tool = load(
    "@zack/translate-text@0.1.6", with_meta=True, env={"OPENAI_API_KEY": OPENAI_API_KEY}
)
sentiment_tool = load("@zack/sentiment-analysis@0.1.6", with_meta=True)
resize_tool = load("@zack/resize-image@0.1.7", with_meta=True)


# Map AgentPM callables to LangChain Tools
def make_tool(name: str, fn, description: str):
    return Tool(
        name=name,
        description=description,
        func=lambda s: fn(json.loads(s)),
    )


def _fmt(x):
    return x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)


tool_objs = [scrape_tool, summarize_tool, translate_tool, sentiment_tool, resize_tool]

tools = [
    make_tool(
        t["meta"]["name"],
        t["func"],
        f"{t['meta']['description']} - Inputs: {_fmt(t['meta']['inputs'])}. Outputs: {_fmt(t['meta']['outputs'])}.",
    )
    for t in tool_objs
]

# --- 2) Build a ReAct agent with verbose callbacks ---
llm = ChatOpenAI(
    model_name="gpt-6-luna",
    temperature=None,
    openai_api_key=OPENAI_API_KEY,
    reasoning_effort="none",
)
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a ReAct agent inside an application. The application executes
the Tools below when you emit an Action and Action Input. Use this text protocol
instead of native function calling. Do not invent Observations: emit one Action
and its JSON Action Input, then wait for the application to return the result.

{tools}

Use this format for each Tool call:
Thought: what to do next
Action: one of [{tool_names}]
Action Input: a JSON object matching that Tool's input schema
Observation: the Tool result (provided after the call)

Repeat as needed, then finish with:
Thought: I have the answer
Final Answer: the answer to the question""",
        ),
        ("human", "Question: {input}\nThought:{agent_scratchpad}"),
    ]
)

# Luna does not accept the ReAct helper's default stop-sequence parameter.
agent = create_react_agent(llm, tools, prompt, stop_sequence=False)
executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    callbacks=[VerboseHandler()],
    handle_parsing_errors=(
        "Use the required ReAct format. To call a Tool, return Action: <Tool name> "
        "and Action Input: <JSON object>. To finish, return Final Answer: <answer>."
    ),
)

if __name__ == "__main__":
    # Demo task: end-to-end flow on a Wikipedia URL.
    task = (
        "Given this Wikipedia URL, scrape it, summarize in <= 150 words, "
        "translate the summary to Spanish, run sentiment on the English summary,"
        "and resize the first image to 32x32.\n"
        "URL: https://en.wikipedia.org/wiki/Alan_Turing\n"
        "Return a compact JSON with keys: title, summary_en, summary_es, sentiment resized_image_base64_prefix"
    )
    result = executor.invoke({"input": task})
    print("\n=== FINAL ANSWER ===\n", result["output"])
