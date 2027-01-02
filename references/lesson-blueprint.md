# Lesson Blueprint Reference

Read this reference during Phase 4 while writing individual lessons. Every lesson must teach *reasoning*—why the code is structured this way and how parts interact—rather than rote memorization.

## Teaching Voice and Principles

- **Simple, natural, conversational English.** Write like a calm, helpful senior teammate sitting beside the learner—not a formal textbook or spec sheet. Use short sentences, everyday verbs ("uses", "checks", "saves", "skips"), and active "you" voice. Replace stiff phrasing ("encapsulates", "utilizes", "facilitates", "cross-cutting primitives") with plain words. Define technical terms right when they first appear, and record them in `glossary.md`.
- **No clutter or robotic filler.** Avoid stacking bold emphasis, alerts, or dense jargon on top of each other. One clear idea per paragraph beats five cramped clauses.
- **Relatable analogies without oversimplifying.** Open unfamiliar concepts with a concrete everyday comparison, note briefly where the analogy stops being true, and move smoothly into the real code.
- **Two-beat "How this repo uses `<Concept>`" callouts.** Prevent "tutorial shock" whenever a concept behaves a specific way in this repository:
  - *Beat 1 (foundations):* When defining the concept, add one short line previewing this repo's twist (for example: *"In this repo, serializers only check input and format output—they never call `.save()`."*).
  - *Beat 2 (first real code lesson):* Add a compact 4–6 line **`How this repo uses <Concept>`** block comparing what tutorials usually show versus what *this* repo actually does, naming exact file paths, why the repo chose that approach, and any quirk.
- **Real repo examples before toy demos.** Use actual endpoints, models, payloads, and tests from the inspected repository instead of invented generic examples whenever a small repo example exists. Always label any invented snippet clearly as an illustration or an exercise.
- **Small examples before big systems.** When introducing a complex rule, formula, or data structure, walk through one tiny concrete example (including by hand on paper when helpful) before showing the full implementation.
- **Patient and reassuring about errors.** Normalize mistakes and error messages. Teach learners how to read failure output calmly (identify the file, line, and final cause) and change one thing at a time.

## Standard Six-Part Lesson Structure

Include these six sections in order in every lesson:

### 1. Read

- Explain the core idea in plain language before asking the learner to run commands or read dense files.
- Answer three questions: what this piece does, why it exists, and how it fits into the bigger picture.
- Use small summary tables (for types, options, routes, rules, or trade-offs) and simple text flow diagrams when they reduce cognitive load.
- For complex files, preview the overall design in 2 to 4 short steps before breaking down the implementation.

### 2. Do

- Give exact, unambiguous steps the learner can follow on their own machine:
  - Which repository file(s) to open (relative path and line range)
  - What command(s) to run (copied or adapted accurately from inspected manifests/docs)
  - What small read-only inspection, tracing exercise, or isolated scratch exercise to perform
- Never ask the learner to overwrite real repository files during a learning exercise; direct hands-on edits to a separate scratch folder or temporary copy.
- When a lesson is purely conceptual or paper-based, say explicitly that there is nothing to type or run in this lesson and provide a brief hand-worked exercise instead.

### 3. Check

- State concretely how the learner knows the step succeeded:
  - Exact output pattern or key lines to look for (verified if actually executed; clearly labeled as expected behavior derived from code/tests if not executed locally)
  - Observable state change, return value, or passing test indicator
- For test-focused lessons, include at least one safe "break it mentally or in a scratch copy" prediction exercise showing which check catches which failure.

### 4. Line by line

- Walk through real repository code by line or small logical line range, referencing exact line numbers from the inspected file.
- For long files, split the walkthrough into clearly named pieces so learners never lose context.
- Go beyond restating the text of each line:
  - Explain **why** a check, guard, ordering, default, or abstraction is there
  - Trace how **data and control** move through the code
  - Point out subtle edge cases, security boundaries, or failure modes prevented
  - Connect back to earlier lessons and forward to where this piece is called next
- If a lesson contains no code to inspect (for example, an orientation or pen-and-paper lesson), explain briefly why **Line by line** is skipped for that lesson.

### 5. If it didn't work

- Provide a compact Markdown table with two columns: **You see** and **Fix**.
- Cover 2 to 5 realistic mistakes, missing prerequisites, path mismatches, environment issues, or configuration errors specific to this lesson.
- Give the root cause and concrete next step for each row.
- If a lesson has no runnable step, list common conceptual misunderstandings instead (or state briefly why troubleshooting does not apply).

### 6. Quiz

- Write 2 to 4 short questions that check comprehension, prediction, or design reasoning (not trivia memorization).
- Mix question types:
  - "Why does X happen before Y?"
  - "What happens if this input is empty, invalid, or zero?"
  - "Which file or check would catch this bug?"
- Place answers at the **very end of the lesson**, after the navigation links, inside a collapsible HTML details/summary block titled `Quiz answers`. Give concise, reasoned answers that reinforce *why* each answer is right.

## Grounding Rules for Excerpts

- Place a source marker HTML comment immediately above every verbatim code block copied from the repository, recording the relative path from the repository root and the 1-based inclusive line range.
- Never silently trim or alter lines inside a marked source block; if you need to show parts of a long file, split it into multiple numbered pieces with accurate line ranges.
- Never invent line numbers, symbol names, outputs, or hidden behavior.
- If an external dependency, environment variable, database, or service is unavailable locally, note it clearly in **Do** and **Check** so the learner knows what is verified versus expected.

## End-of-Part Verification Lessons

Close major implementation parts with a focused verification lesson that:

- Summarizes which automated tests, linters, or checks cover the part
- Lists what each key test or check *proves* in a compact table (`Location | Check | Proves`)
- Shows how to run the checks safely (without modifying project files)
- Connects the finished part to the next part in the roadmap
