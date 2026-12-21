// GET /download/<token>
// Checks the signed link and sends the PDF from the private R2 bucket.
import { PRODUCTS, readDownloadToken } from "../../lib/shop.js";

export async function onRequestGet({ params, env }) {
  const info = await readDownloadToken(env, params.token);
  if (!info) {
    return new Response(
      `<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Link expired</title><body style="font-family:Arial,sans-serif;background:#FFF7EA;color:#1D2B64;text-align:center;padding:60px 20px">
<h1>This download link has expired</h1><p>No worries! Email <a href="mailto:contact@nayonika.co">contact@nayonika.co</a> with your payment ID and we'll send a fresh link.</p>
<p><a href="/">Back to The Little Book House</a></p></body>`,
      { status: 410, headers: { "content-type": "text/html; charset=utf-8" } }
    );
  }

  const p = PRODUCTS[info.product];
  const obj = await env.BOOKS.get(p.file);
  if (!obj) return new Response("File not found. Please email contact@nayonika.co.", { status: 404 });

  return new Response(obj.body, {
    headers: {
      "content-type": "application/pdf",
      "content-disposition": `attachment; filename="${p.downloadName}"`,
      "content-length": String(obj.size),
      "cache-control": "private, no-store",
      "x-robots-tag": "noindex",
    },
  });
}
