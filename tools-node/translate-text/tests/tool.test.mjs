import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { once } from "node:events";
import { createServer } from "node:http";
import { test } from "node:test";

async function invoke({ model, status = 200 } = {}) {
  const requests = [];
  const server = createServer(async (request, response) => {
    let body = "";
    for await (const chunk of request) body += chunk;
    requests.push(JSON.parse(body));
    response.writeHead(status, { "Content-Type": "application/json" });
    response.end(
      JSON.stringify(
        status === 200
          ? {
              id: "chatcmpl-fixture",
              object: "chat.completion",
              created: 0,
              model: "gpt-6-luna",
              choices: [
                {
                  index: 0,
                  message: { role: "assistant", content: "Hola mundo" },
                  finish_reason: "stop",
                },
              ],
            }
          : {
              error: {
                message: "Fixture provider failure",
                type: "invalid_request_error",
              },
            },
      ),
    );
  });
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  try {
    const child = spawn(process.execPath, ["dist/index.js"], {
      cwd: new URL("../", import.meta.url),
      env: {
        ...process.env,
        OPENAI_API_KEY: "test-not-a-real-key",
        OPENAI_BASE_URL: `http://127.0.0.1:${server.address().port}/v1`,
        OPENAI_MODEL: model || "",
      },
      stdio: ["pipe", "pipe", "pipe"],
    });
    let stdout = "";
    let stderr = "";
    child.stdout.on("data", (chunk) => (stdout += chunk));
    child.stderr.on("data", (chunk) => (stderr += chunk));
    child.stdin.end(
      JSON.stringify({ text: "Hello world", target_language: "Spanish" }),
    );
    const [code] = await once(child, "close");
    return { code, payload: JSON.parse(stdout), stderr, requests };
  } finally {
    server.closeAllConnections();
    await new Promise((resolve) => server.close(resolve));
  }
}

test("bundled entrypoint sends Luna-compatible request and returns JSON", async () => {
  const result = await invoke();
  assert.equal(result.code, 0);
  assert.equal(result.stderr, "");
  assert.deepEqual(result.payload, { ok: true, translated: "Hola mundo" });
  assert.equal(result.requests.length, 1);
  assert.equal(result.requests[0].model, "gpt-6-luna");
  assert.equal(result.requests[0].reasoning_effort, "none");
  assert.equal("temperature" in result.requests[0], false);
  assert.match(result.requests[0].messages[1].content, /Spanish.*Hello world/s);
});

test("model override reaches the actual client request", async () => {
  const result = await invoke({ model: "fixture-compatible-model" });
  assert.equal(result.code, 0);
  assert.equal(result.requests[0].model, "fixture-compatible-model");
  assert.equal(result.requests[0].reasoning_effort, "none");
});

test("provider failure preserves the JSON error and nonzero exit contract", async () => {
  const result = await invoke({ status: 400 });
  assert.equal(result.code, 1);
  assert.equal(result.payload.ok, false);
  assert.equal(result.payload.error.code, "UNEXPECTED");
  assert.match(result.payload.error.message, /Fixture provider failure/);
});
