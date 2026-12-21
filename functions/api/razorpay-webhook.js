// POST /api/razorpay-webhook
// Backup delivery: Razorpay calls this when an order is paid, even if the buyer
// closed the page before it finished. Subscribe it to the "order.paid" event.
import { json, verifyWebhookSignature, deliver } from "../../lib/shop.js";

export async function onRequestPost({ request, env }) {
  const raw = await request.text(); // must be the raw body for the signature check
  const signature = request.headers.get("x-razorpay-signature");
  if (!env.RAZORPAY_WEBHOOK_SECRET || !(await verifyWebhookSignature(env, raw, signature))) {
    return json({ error: "bad_signature" }, 400);
  }

  let event;
  try {
    event = JSON.parse(raw);
  } catch {
    return json({ error: "bad_json" }, 400);
  }

  if (event.event !== "order.paid") return json({ ok: true, ignored: event.event });

  const order = event.payload?.order?.entity;
  const payment = event.payload?.payment?.entity;
  if (!order || !payment) return json({ ok: true, ignored: "no_order" });

  try {
    await deliver(env, request, order, payment.id);
    return json({ ok: true });
  } catch (e) {
    console.error(e);
    return json({ error: "delivery_failed" }, 500); // Razorpay will retry
  }
}
