// POST /api/create-order  { product, name, email, phone }
// Creates a Razorpay order for the right amount and returns what the checkout needs.
import { PRODUCTS, json, razorpay, configured } from "../../lib/shop.js";

export async function onRequestPost({ request, env }) {
  if (!configured(env)) return json({ error: "not_configured" }, 503);

  let body;
  try {
    body = await request.json();
  } catch {
    return json({ error: "bad_request" }, 400);
  }
  const product = String(body.product || "");
  const name = String(body.name || "").trim().slice(0, 80);
  const email = String(body.email || "").trim().toLowerCase().slice(0, 120);
  const phone = String(body.phone || "").replace(/[^\d+]/g, "").slice(0, 15);

  const p = PRODUCTS[product];
  if (!p || !p.live) return json({ error: "not_available" }, 400);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ error: "bad_email" }, 400);

  try {
    const order = await razorpay(env, "/orders", {
      method: "POST",
      body: JSON.stringify({
        amount: p.amount,
        currency: "INR",
        receipt: `lbh_${Date.now()}`,
        notes: { product, name, email, phone },
      }),
    });
    return json({
      key: env.RAZORPAY_KEY_ID,
      orderId: order.id,
      amount: p.amount,
      name: p.name,
      prefill: { name, email, contact: phone },
    });
  } catch (e) {
    console.error(e);
    return json({ error: "order_failed" }, 502);
  }
}
