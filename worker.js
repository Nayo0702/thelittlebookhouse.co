// Entry point for the Cloudflare Worker.
// Static pages (index.html, img/, ...) are served automatically from the assets.
// Only requests that don't match a file reach this code: checkout and downloads.
import { onRequestPost as createOrder } from "./functions/api/create-order.js";
import { onRequestPost as verify } from "./functions/api/verify.js";
import { onRequestPost as webhook } from "./functions/api/razorpay-webhook.js";
import { onRequestGet as download } from "./functions/download/[token].js";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname;
    const post = request.method === "POST";

    if (post && path === "/api/create-order") return createOrder({ request, env });
    if (post && path === "/api/verify") return verify({ request, env });
    if (post && path === "/api/razorpay-webhook") return webhook({ request, env });

    const m = path.match(/^\/download\/([^/]+)$/);
    if (m && request.method === "GET") {
      return download({ request, env, params: { token: decodeURIComponent(m[1]) } });
    }

    return env.ASSETS.fetch(request);
  },
};
