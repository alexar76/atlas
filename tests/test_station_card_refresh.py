"""Run the shipped detail handler with controlled responses and timers."""

import shutil
import subprocess
from pathlib import Path

import pytest


@pytest.mark.skipif(shutil.which("node") is None, reason="node not available")
def test_card_rechecks_are_bounded_and_cancelled_when_selection_changes():
    source = (Path(__file__).parents[1] / "frontend/public/assets/atlas.js").read_text()
    handler = source[source.index("async function openDetail("):source.index("function flyToPlace(")]
    script = """
const assert = require("node:assert/strict");
const mode = "full", snapshot = {}, COMPLETE_CLUSTERS = new Set(), REGIONAL_PARENTS = new Set();
const el = () => null, pointCache = new Map(), pending = [], points = [];
let detailRequest = null, calls = 0, warming = true;
const setTimeout = fn => pending.push(fn);
const fetch = async () => {
  calls++;
  return {ok: true, json: async () => ({refreshing: warming, has_reading: !warming})};
};
const mergePoints = rows => points.push(...rows);
const paintFromCache = () => {}, renderDetail = () => {};
const tick = async () => {pending.shift()(); await new Promise(resolve => setImmediate(resolve));};
""" + handler + """
(async () => {
  await openDetail("snow-teton");
  assert.equal(points.at(-1).has_reading, false);
  warming = false;
  await tick();
  assert.equal(points.at(-1).has_reading, true);
  assert.equal(pending.length, 0);
  warming = true;
  await openDetail("ea-tide-e70039");
  await openDetail("om-wx-01");
  await tick();
  assert.equal(calls, 4);
  await openDetail("hubeau-paris-01");
  for (let i=0; i<4; i++) await tick();
  assert.equal(calls, 9);
  assert.equal(pending.length, 0);
  await openDetail("sta-01");
  detailRequest.abort();
  await tick();
  assert.equal(calls, 10);
})().catch(err => {console.error(err); process.exitCode = 1;});
"""
    subprocess.run(["node", "-e", script], timeout=15, check=True)
