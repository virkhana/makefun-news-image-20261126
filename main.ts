// news-image-20261126: the front page of Thursday 26 November 2026.
//
// The picture is already painted and lives in this repository as
// entry.png. This program does one job only: carry that picture to the
// folder the grader reads, and prove the copy arrived byte for byte.
// Node 22, standard library only. No network, no clock, no writes
// anywhere else.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_SIGNATURE = Buffer.from([
  0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
]);

function hashOf(data) {
  return createHash("sha256").update(data).digest("hex");
}

function run() {
  const root = dirname(fileURLToPath(import.meta.url));
  const sourcePath = join(root, "entry.png");
  if (!existsSync(sourcePath)) {
    throw new Error(`missing ${sourcePath}`);
  }
  const bytes = readFileSync(sourcePath);
  // 1 MiB cap, per the competition gate: the image must fit in it.
  if (bytes.length < 1 || bytes.length > 1048576) {
    throw new Error(
      `entry.png is ${bytes.length} bytes, outside the 1..1048576 range`,
    );
  }
  if (!bytes.subarray(0, PNG_SIGNATURE.length).equals(PNG_SIGNATURE)) {
    throw new Error("entry.png does not begin with the PNG signature");
  }

  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  const destPath = join(outDir, "entry.png");
  mkdirSync(outDir, { recursive: true });
  writeFileSync(destPath, bytes);

  const copy = readFileSync(destPath);
  const before = hashOf(bytes);
  const after = hashOf(copy);
  if (before !== after) {
    throw new Error(`copy mismatch: ${before} != ${after}`);
  }
  console.log(`OK: entry.png (${bytes.length} bytes) -> ${destPath}`);
  console.log(`sha256 ${before}`);
}

run();
