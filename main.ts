// entry deliverable: copy + validate entry.png into the output directory.
//
// Usage: MAKEFUN_OUTPUT_DIR=/path/to/out node main.ts
// (defaults to ./output when the variable is unset.)
import { promises as fsp } from "node:fs";
import * as path from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1_048_576; // 1 MiB
const MAX_SIDE = 1024; // px per side
const ENTRY_NAME = "entry.png";

interface PngGeometry {
  width: number;
  height: number;
}

interface CopyReport {
  source: string;
  target: string;
  bytes: number;
  geometry: PngGeometry;
  identical: boolean;
}

function hereDir(): string {
  return path.dirname(fileURLToPath(import.meta.url));
}

function parseIhdr(payload: Buffer): PngGeometry {
  if (payload.length < 33) {
    throw new Error("entry.png too short to hold a PNG header");
  }
  if (!payload.subarray(0, 8).equals(PNG_MAGIC)) {
    throw new Error("entry.png is not a PNG file (bad signature)");
  }
  if (payload.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png is not a PNG file (missing IHDR chunk)");
  }
  return {
    width: payload.readUInt32BE(16),
    height: payload.readUInt32BE(20),
  };
}

function checkGeometry(geometry: PngGeometry): void {
  if (geometry.width <= 0 || geometry.height <= 0) {
    throw new Error(`invalid PNG dimensions ${geometry.width}x${geometry.height}`);
  }
  if (geometry.width > MAX_SIDE || geometry.height > MAX_SIDE) {
    throw new Error(
      `entry.png is ${geometry.width}x${geometry.height}, over the ${MAX_SIDE}px limit`,
    );
  }
}

async function deliverEntry(): Promise<CopyReport> {
  const repoRoot = hereDir();
  const source = path.join(repoRoot, ENTRY_NAME);
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? path.join(repoRoot, "output");
  const target = path.join(outDir, ENTRY_NAME);

  const payload = await fsp.readFile(source);
  if (payload.length > MAX_BYTES) {
    throw new Error(`entry.png is ${payload.length} bytes, over the ${MAX_BYTES} byte limit`);
  }
  const geometry = parseIhdr(payload);
  checkGeometry(geometry);

  await fsp.mkdir(outDir, { recursive: true });
  await fsp.copyFile(source, target);

  // Byte-for-byte re-read check: the delivered file must match the source exactly.
  const delivered = await fsp.readFile(target);
  const identical = delivered.equals(payload);
  if (!identical) {
    throw new Error("delivered entry.png differs from the source file");
  }

  return { source, target, bytes: payload.length, geometry, identical };
}

deliverEntry()
  .then((report) => {
    console.log(
      `OK ${ENTRY_NAME}: ${report.geometry.width}x${report.geometry.height}, ` +
        `${report.bytes} bytes, copied to ${report.target}, byte-identical: ${report.identical}`,
    );
  })
  .catch((err: unknown) => {
    console.error(`FAIL: ${err instanceof Error ? err.message : String(err)}`);
    process.exit(1);
  });
