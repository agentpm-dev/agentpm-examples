import "dotenv/config";
import { load } from "@agentpm/sdk";
import { pull } from "langchain/hub";
import { AgentExecutor, createOpenAIToolsAgent } from "langchain/agents";
import { ChatOpenAI } from "@langchain/openai";
import { DynamicStructuredTool } from "@langchain/core/tools";
import { type ChatPromptTemplate } from "@langchain/core/prompts";
import { type Serialized } from "@langchain/core/load/serializable";
import { BaseCallbackHandler } from "@langchain/core/callbacks/base";
import { JSONSchemaToZod } from "@dmitryrechkin/json-schema-to-zod";

const OPENAI_API_KEY = process.env.OPENAI_API_KEY ?? "";

// ——— Verbose callbacks (similar to your Python VerboseHandler)
class TerseHandler extends BaseCallbackHandler {
  name = "TerseHandler";
  #t0 = 0;
  #toolName = "tool";

  // LLM
  async handleLLMStart(_llm: any, prompts: string | any[]) {
    const p = prompts?.[prompts.length - 1] ?? "";
    console.log(`🤖 LLM start: ${p.slice(0, 140)}…`);
  }
  async handleLLMEnd() {
    console.log("🤖 LLM end");
  }

  // Tools
  async handleToolStart(
    _serialized: Serialized,
    input: string,
    _runId: string,
    _parentRunId?: string,
    tags?: string[],
    metadata?: Record<string, unknown>,
    runName?: string,
  ) {
    this.#t0 = Date.now();
    this.#toolName =
      runName ||
      String(metadata?.toolName || "") ||
      tags?.find((tag) => tag.startsWith("tool:"))?.slice(5) ||
      "tool";
    console.log(`🛠️ ${this.#toolName} ← ${input.slice(0, 200)}`);
  }

  async handleToolEnd(
    output: unknown,
    _runId: string,
    _parentRunId?: string,
    tags?: string[],
  ) {
    const ms = Date.now() - this.#t0;
    const toolName =
      tags?.find((tag) => tag.startsWith("tool:"))?.slice(5) || this.#toolName;
    const value = typeof output === "string" ? output : JSON.stringify(output);
    console.log(`✅ ${toolName} → ${value.slice(0, 240)} (${ms}ms)`);
  }

  // Chains/agents
  async handleChainStart(
    chain: Serialized,
    _inputs: any,
    runId: any,
    parentRunId?: string,
    tags?: string[],
  ) {
    // Only log the run that has no parent AND is your top agent
    if (
      !parentRunId &&
      (chain?.name?.includes?.("AgentExecutor") || tags?.includes("root"))
    ) {
      console.log(`🔗 Agent start (${runId})`);
    }
  }

  async handleChainEnd(
    _outputs: any,
    runId: any,
    parentRunId?: string,
    tags?: string[],
  ) {
    if (!parentRunId && tags?.includes("root")) {
      console.log(`🔗 Agent end (${runId})`);
    }
  }

  // (optional) errors
  async handleToolError(e: Error) {
    console.log(`🛑 ${this.#toolName} error:`, e.message);
  }
  async handleLLMError(e: Error) {
    console.log(`🛑 LLM error:`, e?.message ?? e);
  }
}

// ——— Helper: make LangChain tools from AgentPM callables
function makeTool(
  name: string,
  fn: (args: unknown) => Promise<unknown> | unknown,
  description: string,
  inputs: any,
) {
  // ReAct agents pass a **string**; we’ll accept either JSON string or plain
  return new DynamicStructuredTool({
    name,
    description,
    schema: JSONSchemaToZod.convert(inputs),
    metadata: { toolName: name },
    tags: [`tool:${name}`],
    func: async (input) => {
      try {
        const out = await fn(input);
        return typeof out === "string" ? out : JSON.stringify(out);
      } catch (e: any) {
        return JSON.stringify({ ok: false, error: String(e?.message ?? e) });
      }
    },
  });
}

// ——— Load tools from AgentPM (same set as Python)
async function loadAllTools() {
  console.log("Loading tools from AgentPM…");
  const scrape = await load("@zack/wikipedia-scrape@0.1.5", { withMeta: true });
  const summarize = await load("@zack/summarize-text@0.1.12", {
    withMeta: true,
    env: { OPENAI_API_KEY },
  });
  const translate = await load("@zack/translate-text@0.1.6", {
    withMeta: true,
    env: { OPENAI_API_KEY },
  });
  const sentiment = await load("@zack/sentiment-analysis@0.1.6", {
    withMeta: true,
  });
  const resize = await load("@zack/resize-image@0.1.7", { withMeta: true });

  // const objs = [scrape, summarize];
  const objs = [scrape, summarize, translate, sentiment, resize];

  const tools = objs.map((t: any) =>
    makeTool(
      t.meta.name,
      t.func,
      `${t.meta.description} - Inputs: ${JSON.stringify(t.meta.inputs)}. Outputs: ${JSON.stringify(t.meta.outputs)}.`,
      t.meta.inputs,
    ),
  );

  return { tools };
}

async function main() {
  const { tools } = await loadAllTools();

  // LLM
  const llm = new ChatOpenAI({
    model: "gpt-6-luna",
    temperature: undefined,
    modelKwargs: { reasoning_effort: "none" },
    apiKey: OPENAI_API_KEY,
  });

  // Prompt (React)
  const prompt = await pull<ChatPromptTemplate>("hwchase17/openai-tools-agent");

  // Agent + executor
  const handler = new TerseHandler();
  const agent = await createOpenAIToolsAgent({ llm, tools, prompt });
  const executor = new AgentExecutor({ agent, tools, callbacks: [handler] });

  // Demo task (same as Python)
  const task = [
    "Given this Wikipedia URL, scrape it, summarize in <= 150 words,",
    "translate the summary to Spanish, run sentiment on the English summary,",
    "and resize the first image to 32x32.",
    "URL: https://en.wikipedia.org/wiki/Alan_Turing",
    "Return a compact JSON with keys: title, summary_en, summary_es, sentiment_label, resized_image_base64_prefix",
  ].join(" ");

  const result = await executor.invoke(
    { input: task },
    { callbacks: [handler], tags: ["root"] },
  );

  console.log("\n=== FINAL ANSWER ===\n", result.output);
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
