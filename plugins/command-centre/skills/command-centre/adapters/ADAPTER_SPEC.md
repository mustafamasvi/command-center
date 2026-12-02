# Writing an adapter

An adapter maps one vendor's connector onto the capabilities in ../references/capabilities.md. Copy this layout into `adapters/<vendor>.md`.

```
# <Vendor> adapter
Status: tested | beta | community (who tested it, on what date)

## Detect
Tool names or description words that show this connector is connected.

## Capabilities
For each capability it provides: the tool to call, the arguments that matter, how to page, and which result fields map to contract fields.

## Links
How to build an https link the person can click to open the item.

## Known limits
What the vendor or a common tenant setting blocks, and the fallback.

## Admin request
The connector's name in the Claude directory and the read scopes to ask IT for.
```

Rules for adapters:
- Read only. List no tool that sends, edits or deletes.
- Observe one real call of each tool before writing its argument names. Never guess an argument name.
- Never paste real results into the adapter. Describe shapes, not data.
- A pull request that adds or changes an adapter says who ran a full setup with it and on which plan.
