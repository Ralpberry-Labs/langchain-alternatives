// TypeScript twin of shared/support.py: same data, prompts and tool behavior.

export const MODEL = process.env.AGENT_MODEL ?? "claude-opus-5-5";

type Order = { item: string; status: string; shipped: boolean; total: number };

export const ORDERS: Record<string, Order> = {
  "A-1001": { item: "Trail running shoes", status: "processing", shipped: false, total: 89.0 },
  "A-1002": { item: "Rain jacket", status: "in transit", shipped: true, total: 140.0 },
};

export const REFUNDS: { orderId: string; reason: string; amount: number }[] = [];

export const SYSTEM_PROMPT =
  "You are a customer support agent for an outdoor gear shop. " +
  "Use get_order_status to look up orders before answering. " +
  "Only refund an order if it has not shipped; otherwise explain that the customer can return it after delivery. " +
  "Reply in two or three short sentences.";

export const USER_PROMPT = "Where is order A-1001? If it hasn't shipped, refund it because I changed my mind.";

const money = (n: number) => "$" + n.toFixed(2);

export function getOrderStatus(orderId: string): string {
  const order = ORDERS[orderId.trim().toUpperCase()];
  if (!order) return `No order found with ID ${orderId}.`;
  const shipped = order.shipped ? "has shipped" : "has not shipped yet";
  return `Order ${orderId}: ${order.item}, status '${order.status}', ${shipped}, total ${money(order.total)}.`;
}

export function refundOrder(orderId: string, reason: string): string {
  const key = orderId.trim().toUpperCase();
  const order = ORDERS[key];
  if (!order) return `Cannot refund: no order ${orderId}.`;
  if (order.shipped) return `Cannot refund ${orderId}: it has already shipped. The customer can return it after delivery.`;
  if (REFUNDS.some((r) => r.orderId === key)) return `Order ${orderId} was already refunded.`;
  REFUNDS.push({ orderId: key, reason, amount: order.total });
  order.status = "refunded";
  return `Refunded ${money(order.total)} for order ${orderId}. Reason recorded: ${reason}.`;
}
