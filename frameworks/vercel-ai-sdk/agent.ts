// Vercel AI SDK: generateText with tools and a stop condition for the tool loop.
// npm install, then: npm start
import { anthropic } from "@ai-sdk/anthropic";
import { generateText, isStepCount, tool } from "ai";
import { z } from "zod";
import { MODEL, SYSTEM_PROMPT, USER_PROMPT, getOrderStatus, refundOrder } from "../../shared/support";

const { text } = await generateText({
  model: anthropic(MODEL),
  system: SYSTEM_PROMPT,
  prompt: USER_PROMPT,
  tools: {
    get_order_status: tool({
      description: "Look up the item, status and shipping state of an order by its ID, e.g. A-1001.",
      inputSchema: z.object({ orderId: z.string() }),
      execute: async ({ orderId }) => getOrderStatus(orderId),
    }),
    refund_order: tool({
      description: "Refund an order that has not shipped yet.",
      inputSchema: z.object({ orderId: z.string(), reason: z.string() }),
      execute: async ({ orderId, reason }) => refundOrder(orderId, reason),
    }),
  },
  stopWhen: isStepCount(8), // without a stop condition the call ends after the first tool step
});

console.log(text);
