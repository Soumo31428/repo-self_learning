# Teaching method

## Start from what the learner knows
Teach a foundation (language, web, database, framework) only if this project uses it and the learner lacks it. Teach it just before it is needed, with a tiny example, then show where the project uses it.

## One idea per lesson
A lesson fits one sitting. State its time estimate and prerequisites. Explain every new word the first time and add it to the glossary.

## Order inside a lesson
- **Read:** the idea in simple words, with an everyday comparison if it helps.
- **Do:** one of: trace a call, predict then run a practice file, change a copy of a function, or find where something is defined.
- **Check:** the expected answer or output. If you did not run it, label it "Predicted, not run".
- **Line by line:** short focused snippets (usually 5-30 lines) from the real project, then what each line does and why.
- **If it didn't work:** likely mistakes and fixes.
- **Quiz:** 3 questions, including one "what breaks if...?". Answers hidden in `<details>`.

## Real code
Put a source marker directly above every snippet copied from the project:

    <!-- source: path/from/repo/root.py:10-18 -->

The lines below it must match the file exactly. Show only what the lesson explains. Snippets without a marker are your own examples and must be called examples.

## Practice files
Keep them in the module's `practice/` folder, small and standalone, with no network, database or secrets. Do not import project modules.

## Proof of understanding
Each module ends with: "Without looking, explain <flow> from input to output." The learner sends it for checking before moving on.

## Honesty
"Why" a design was chosen is often a guess. Say "likely" unless a comment, doc or commit states it.
