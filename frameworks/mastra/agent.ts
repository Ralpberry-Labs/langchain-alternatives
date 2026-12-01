// Mastra: TypeScript agent framework with workflows, memory and a local dev studio.
// npm install, then: npm start
import { Agent } from "@mastra/core/agent";
import { createTool } from "@mastra/core/tools";
import { z } from "zod";
import { MODEL, SYSTEM_PROMPT, USER_PROMPT, getOrderStatus, refundOrder } from "../../shared/support";

const getOrderStatusTool = createTool({
  id: "get_order_status",
  description: "Look up the item, status and shipping state of an order by its ID, e.g. A-1001.",
  inputSchema: z.object({ orderId: z.string() }),
  execute: async ({ orderId }) => getOrderStatus(orderId),
});

const refundOrderTool = createTool({
  id: "refund_order",
  description: "Refund an order that has not shipped yet.",
  inputSchema: z.object({ orderId: z.string(), reason: z.string() }),
  execute: async ({ orderId, reason }) => refundOrder(orderId, reason),
});

export const supportAgent = new Agent({
  id: "support-agent",
  name: "Support Agent",
  instructions: SYSTEM_PROMPT,
  model: `anthropic/${MODEL}`, // provider/model string; reads ANTHROPIC_API_KEY
  tools: { getOrderStatusTool, refundOrderTool },
});

const response = await supportAgent.generate(USER_PROMPT);
console.log(response.text);
