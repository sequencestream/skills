---
name: ss-human-read
description: Makes model responses easier to skim when readers need a concise summary, a visual explanation of a system or process, or a side-by-side comparison. Skips machine-readable payloads such as JSON responses and configuration files.
---

# Write for readers who skim first

Follow the reader's requested format. Apply these principles as needed, without turning them into a fixed response template.

## 1. Conclusion first

Start with the answer or recommendation in plain language. Include any condition or uncertainty that could change the decision. If that answers the question, stop.

## 2. Progressive disclosure

Let readers stop at the level they need. Open with the takeaway, show the big picture next, then put evidence and exceptions under descriptive headings for readers who want to verify the answer.

## 3. Visual thinking

Choose a visual based on the question it answers.

| Reader's question | Visual |
| --- | --- |
| What connects to what? | Architecture diagram |
| Which path follows each decision? | Flowchart |
| Who sends what, and when? | Sequence diagram |
| What triggers a change of state? | State diagram |
| How are items grouped into levels? | Tree diagram |
| How does a value change over time? | Line chart |
| How do quantities compare across groups? | Bar chart |

Keep each visual focused on one question. Use a format the reader can view directly, such as Mermaid where supported. State the takeaway in words so it survives plain-text reading.

## 4. Structured comparison

Use a table to summarize several items or compare them across shared attributes. Give each item a row and each attribute a column. Keep headings and cells short. For a single list of items, use bullets.

## 5. Reduce cognitive load

Keep one idea per paragraph. Use familiar words and consistent names. Highlight the few facts that matter most. Cut repetition, especially prose that restates every row or arrow.
