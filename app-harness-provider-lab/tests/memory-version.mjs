import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import test from 'node:test';

test('Memory process advertises and reads/writes the installed Blueprint version', () => {
  const manifest = JSON.parse(readFileSync('agent.json', 'utf8'));
  const dependency = manifest.memory.find((entry) => entry.name === '@zack/support-customer-state');
  const request = {
    package: dependency.name,
    package_version: dependency.version,
    space: 'customer_state',
    space_model: 'document',
    scope: { user: 'local-fixture-user' },
    record_type: 'customer_state',
    schema_version: '1.0.0',
  };
  const content = {
    display_name: 'Ada',
    support_tier: 'standard',
    preferred_contact_channel: 'email',
    preferred_response_tone: 'concise',
  };
  const envelope = { protocol: 'agentpm-service', version: 1, service: 'memory' };
  const frames = [
    { ...envelope, kind: 'initialize', id: 'init' },
    {
      ...envelope,
      kind: 'request',
      id: 'write',
      method: 'write',
      payload: { ...request, operation: 'create', content },
    },
    {
      ...envelope,
      kind: 'request',
      id: 'read',
      method: 'read',
      payload: { ...request, mode: 'key' },
    },
  ];
  const result = spawnSync(process.execPath, ['runtime/reference-memory-runtime.mjs'], {
    input: `${frames.map((frame) => JSON.stringify(frame)).join('\n')}\n`,
    encoding: 'utf8',
    timeout: 10_000,
  });
  assert.equal(result.status, 0, result.stderr);
  const responses = result.stdout
    .trim()
    .split('\n')
    .map((line) => JSON.parse(line));
  assert.deepEqual(responses[0].result.capabilities.packages, [
    { package: dependency.name, version: dependency.version, ready: true },
  ]);
  assert.equal(responses[1].result.ok, true);
  assert.equal(responses[2].result.ok, true);
  assert.equal(responses[2].result.records.length, 1);
  assert.deepEqual(responses[2].result.records[0].content, content);
  assert.equal(responses[2].result.records[0].package_version, dependency.version);
});
