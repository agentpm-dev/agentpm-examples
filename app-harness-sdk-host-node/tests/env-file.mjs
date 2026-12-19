import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import test from 'node:test';

test('loads .env.local and preserves a terminal CLI override', () => {
  const cwd = mkdtempSync(join(tmpdir(), 'harness-env-file-'));
  const configured = join(cwd, 'missing-configured-agentpm');
  const terminal = join(cwd, 'missing-terminal-agentpm');
  writeFileSync(join(cwd, '.env.local'), `AGENTPM=${configured}\n`);
  try {
    for (const override of [undefined, terminal]) {
      const env = { ...process.env, NO_COLOR: '1' };
      delete env.AGENTPM;
      if (override) env.AGENTPM = override;
      const result = spawnSync(
        process.execPath,
        [
          '--import',
          import.meta.resolve('tsx'),
          fileURLToPath(new URL('../src/main.ts', import.meta.url)),
          '--preflight-only',
        ],
        { cwd, env, encoding: 'utf8', timeout: 15_000 },
      );
      assert.notEqual(result.status, 0);
      assert.match(
        result.stderr,
        new RegExp((override ?? configured).replace(/[.*+?^${}()|[\]\\]/g, '\\$&')),
      );
    }
  } finally {
    rmSync(cwd, { recursive: true, force: true });
  }
});
