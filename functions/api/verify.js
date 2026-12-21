// POST /api/verify  { razorpay_order_id, razorpay_payment_id, razorpay_signature }
// Called by the website right after payment. Checks the payment is genuine,
// emails the download link and returns it so the buyer can download straight away.
import { json, razorpay, verifyPaymentSignature, deliver, configured } from "../../lib/shop.js";

export async function onRequestPost({ request, env }) {
  if (!configured(env)) return json({ error: "not_configured" }, 503);

  let b;
  try {
    b = await request.json();
  } catch {
    return json({ error: "bad_request" }, 400);
  }
  const orderId = String(b.razorpay_order_id || "");
  const paymentId = String(b.razorpay_payment_id || "");
  const signature = String(b.razorpay_signature || "");

  if (!(await verifyPaymentSignature(env, orderId, paymentId, signature))) {
    return json({ error: "bad_signature" }, 400);
  }

  try {
    // Read the order back from Razorpay, so the product and email come from our own records.
    const order = await razorpay(env, `/orders/${encodeURIComponent(orderId)}`);
    const { url, email, emailed } = await deliver(env, request, order, paymentId, false);
    return json({ ok: true, url, email, emailed });
  } catch (e) {
    console.error("Verify failed:", e && e.message);
    // The payment is safe; the webhook will still deliver the email.
    return json({ error: "delivery_failed" }, 502);
  }
}
