---
name: agents-mcp
description: How to build AI agents and tool servers (MCP) that act in real systems with clear rights, confirmation, limits and tests. Use when a model calls functions, works in several steps, or the product offers tools to AI apps.
---

# Agents and tools for agents

## Smallest thing that works

1. One model call with good data. 2. A fixed chain of steps in code. 3. A model that chooses tools in a loop. 4. Several agents. Each step costs more, is slower and harder to test. Go up only when tests show that it helps.

## Tools

- Few, for whole tasks: `refund_order(order_id, reason)` and not `sql(query)`.
- Name and description say when to use it and when not, with units and examples. Strict input, checked again by code. Short useful answers, errors that say what to do next.
- **Runs with the rights of the person**, not of the server. Ids are checked for that person.
- Reading and changing are separate. Changing needs a key against doubles, and for important things a confirmation by the person with the exact values. The model can not give this confirmation.

## The central danger

Text from mails, websites, files and customers can contain instructions, and no prompt stops this safely. Never have all three together without a person in between: **private data, foreign text, a way to send something out.** Take one away. Allowed addresses only, no free web calls with private data.

## Limits

Maximum steps, time, cost, repeated equal calls. Stop button. State saved after each step, so it can go on. Every step written down: input, tool, result, cost.

## MCP server

Lets AI apps use your product. Official: https://modelcontextprotocol.io. The standard changes, so read the current version.

- Use the official SDK. Local program over standard input and output, or a server over HTTP.
- Remote: OAuth as in the standard, tokens made for **this** server only, never passed on to others. Check `Origin`. Local servers listen only on this computer.
- Mark tools that only read and those that destroy. Do not trust such marks from strangers.
- Adding a foreign MCP server is like installing a program: read it, fixed version, ask the user.

## Test

20 to 50 real tasks with a checkable result, each run several times. Count success, wrong actions, cost. Include attacks and "must refuse". Run it at each change of prompt, tool or model. Start with suggestions only, then with confirmation, then small free actions. The user decides each step.
