// Serve the demo page on http://127.0.0.1:8000/ (npm run demo). Node only, so it runs the same
// in a Codespace, on macOS, and on Windows.

import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const TYPES = { ".html": "text/html; charset=utf-8", ".svg": "image/svg+xml", ".png": "image/png", ".css": "text/css" };

const server = createServer(async (request, response) => {
  const name = decodeURIComponent(new URL(request.url, "http://localhost").pathname);
  const file = path.join(ROOT, name.endsWith("/") ? `${name}index.html` : name);
  const type = TYPES[path.extname(file)];
  if (!type || !file.startsWith(ROOT + path.sep)) {
    response.writeHead(404).end("Not found\n");
    return;
  }
  try {
    const body = await readFile(file);
    response.writeHead(200, { "Content-Type": type, "Cache-Control": "no-store" }).end(body);
  } catch {
    response.writeHead(404).end("Not found\n");
  }
});

server.listen(8000, "127.0.0.1", () => {
  console.log("Serving demo/ at http://127.0.0.1:8000/ (Ctrl+C to stop)");
});
