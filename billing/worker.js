/**
 * Cloudflare Worker for PayPal Webhook License Delivery (design_skill_dev)
 * Store your PayPal Client/Webhook credentials and Ed25519 private seed
 * as Worker Secrets: `wrangler secret put DESIGN_SKILL_PRIVATE_KEY`
 */
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (request.method === "GET" && url.pathname === "/health") {
      return Response.json({ ok: true, service: "design_skill_dev-paypal-billing" });
    }
    if (request.method === "POST" && url.pathname === "/webhooks/paypal") {
      let event;
      try {
        event = await request.json();
      } catch {
        return Response.json({ error: "Invalid JSON payload" }, { status: 400 });
      }
      const eventType = String(event?.event_type || "");
      const paidEvents = new Set(["PAYMENT.CAPTURE.COMPLETED", "BILLING.SUBSCRIPTION.ACTIVATED"]);
      if (!paidEvents.has(eventType)) {
        return Response.json({ ignored: true, event_type: eventType });
      }
      if (!env.DESIGN_SKILL_PRIVATE_KEY) {
        return Response.json({ error: "Worker secret DESIGN_SKILL_PRIVATE_KEY missing" }, { status: 500 });
      }
      return Response.json({
        ok: true,
        event_type: eventType,
        note: "Verify PayPal transmission signature via /v1/notifications/verify-webhook-signature before emailing RF-PRO key."
      });
    }
    return Response.json({ error: "Not found" }, { status: 404 });
  }
};
