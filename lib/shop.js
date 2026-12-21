// Shared helpers for checkout, delivery and downloads.
// Runs on Cloudflare Pages Functions. Secrets come from the Pages project settings.

// Products you sell as downloads. Amounts are in paise (₹299 = 29900).
// To launch a new PDF: upload the file to the R2 bucket, then set live: true.
export const PRODUCTS = {
  "future-kids": {
    name: "Future Kids: Colour the World of Tomorrow (Printable PDF)",
    amount: 29900,
    file: "future-kids-printable.pdf",
    downloadName: "Future Kids - Printable PDF.pdf",
    live: true,
  },
  "hanuman-chalisa": {
    name: "Bajrangbali's Lovely Lessons: A Colouring Book for Kids (Printable PDF)",
    amount: 29900,
    file: "bajrangbalis-lovely-lessons-printable.pdf",
    downloadName: "Bajrangbalis Lovely Lessons - Printable PDF.pdf",
    live: true,
  },
};

const LINK_DAYS = 7; // how long a download link keeps working

export function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json", "cache-control": "no-store" },
  });
}

const enc = new TextEncoder();

async function hmacHex(secret, message) {
  const key = await crypto.subtle.importKey(
    "raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]
  );
  const sig = await crypto.subtle.sign("HMAC", key, enc.encode(message));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

// Constant-time comparison of two hex strings.
function safeEqual(a, b) {
  if (typeof a !== "string" || typeof b !== "string" || a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

// Razorpay checkout success: HMAC_SHA256(order_id + "|" + payment_id, key_secret)
export async function verifyPaymentSignature(env, orderId, paymentId, signature) {
  const expected = await hmacHex(env.RAZORPAY_KEY_SECRET, `${orderId}|${paymentId}`);
  return safeEqual(expected, signature);
}

// Razorpay webhook: HMAC_SHA256(raw body, webhook secret)
export async function verifyWebhookSignature(env, rawBody, signature) {
  const expected = await hmacHex(env.RAZORPAY_WEBHOOK_SECRET, rawBody);
  return safeEqual(expected, signature || "");
}

function b64url(str) {
  return btoa(str).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
function unb64url(str) {
  return atob(str.replace(/-/g, "+").replace(/_/g, "/"));
}

// A download token says which product and until when, signed so nobody can forge one.
export async function makeDownloadToken(env, product) {
  const exp = Math.floor(Date.now() / 1000) + LINK_DAYS * 24 * 3600;
  const body = b64url(`${product}.${exp}`);
  const sig = await hmacHex(env.DOWNLOAD_SECRET, body);
  return `${body}.${sig}`;
}

export async function readDownloadToken(env, token) {
  const [body, sig] = String(token || "").split(".");
  if (!body || !sig) return null;
  const expected = await hmacHex(env.DOWNLOAD_SECRET, body);
  if (!safeEqual(expected, sig)) return null;
  let product, exp;
  try {
    [product, exp] = unb64url(body).split(".");
  } catch {
    return null;
  }
  if (!PRODUCTS[product] || Number(exp) < Date.now() / 1000) return null;
  return { product, exp: Number(exp) };
}

export function siteUrl(env, request) {
  return (env.SITE_URL || new URL(request.url).origin).replace(/\/+$/, "");
}

function rzpAuth(env) {
  return "Basic " + btoa(`${env.RAZORPAY_KEY_ID}:${env.RAZORPAY_KEY_SECRET}`);
}

export async function razorpay(env, path, init = {}) {
  const res = await fetch(`https://api.razorpay.com/v1${path}`, {
    ...init,
    headers: { authorization: rzpAuth(env), "content-type": "application/json", ...(init.headers || {}) },
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(`Razorpay ${res.status}: ${JSON.stringify(data)}`);
  return data;
}

function esc(s) {
  return String(s || "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

// Sends the download email. Resend's Idempotency-Key makes sure the buyer gets it once,
// even though both the checkout page and the webhook ask for it.
export async function sendDownloadEmail(env, { to, name, product, url, paymentId }) {
  const p = PRODUCTS[product];
  const hello = name ? `Hi ${esc(name.split(" ")[0])},` : "Hi,";
  const html = `<!doctype html><html><body style="margin:0;background:#FFF7EA;font-family:Arial,Helvetica,sans-serif;color:#1D2B64">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FFF7EA;padding:28px 12px"><tr><td align="center">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:520px;background:#ffffff;border-radius:18px;padding:30px">
<tr><td style="font-size:20px;font-weight:bold;padding-bottom:6px">The Little Book House</td></tr>
<tr><td style="font-size:16px;line-height:1.6;padding:10px 0">${hello}<br><br>Thank you for your order! Your copy of <b>${esc(p.name)}</b> is ready.</td></tr>
<tr><td style="padding:14px 0"><a href="${url}" style="display:inline-block;background:#1D2B64;color:#ffffff;text-decoration:none;font-weight:bold;font-size:17px;padding:14px 28px;border-radius:999px">Download your PDF</a></td></tr>
<tr><td style="font-size:14px;line-height:1.6;color:#4A5170">This link works for ${LINK_DAYS} days, so save the file to your phone or computer once it downloads. It's for your family's personal use.<br><br>Any problem? Just reply to this email.<br><br>Payment ID: ${esc(paymentId)}</td></tr>
<tr><td style="font-size:13px;color:#4A5170;padding-top:18px">thelittlebookhouse.nayonika.co &middot; @thelittlebookhouse.co on Instagram</td></tr>
</table></td></tr></table></body></html>`;
  const res = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: {
      authorization: `Bearer ${env.RESEND_API_KEY}`,
      "content-type": "application/json",
      "idempotency-key": `delivery-${paymentId}`,
    },
    body: JSON.stringify({
      from: env.FROM_EMAIL || "The Little Book House <books@nayonika.co>",
      to: [to],
      reply_to: env.REPLY_TO || "contact@nayonika.co",
      subject: `Your download: ${p.name}`,
      html,
    }),
  });
  if (!res.ok && res.status !== 409) {
    throw new Error(`Resend ${res.status}: ${await res.text()}`);
  }
}

// Shared by checkout and webhook: given a paid order, build the link and email it.
// strictEmail: the webhook passes true so Razorpay retries if the email fails.
// The checkout page passes false so the buyer always gets their download straight away.
export async function deliver(env, request, order, paymentId, strictEmail = true) {
  const notes = order.notes || {};
  const product = notes.product;
  if (!PRODUCTS[product]) throw new Error(`Unknown product on order ${order.id}`);
  const token = await makeDownloadToken(env, product);
  const url = `${siteUrl(env, request)}/download/${token}`;
  let emailed = false;
  if (notes.email) {
    try {
      await sendDownloadEmail(env, { to: notes.email, name: notes.name, product, url, paymentId });
      emailed = true;
    } catch (e) {
      console.error("Email failed:", e && e.message);
      if (strictEmail) throw e;
    }
  }
  return { url, product, email: notes.email, emailed };
}

export function configured(env) {
  return Boolean(
    env.RAZORPAY_KEY_ID && env.RAZORPAY_KEY_SECRET && env.DOWNLOAD_SECRET && env.RESEND_API_KEY && env.BOOKS
  );
}
