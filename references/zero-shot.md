# Zero-shot verification

## Run the trial

- Give a fresh agent the skill folder and nothing else, with no summary, no chat history and no hints from the author.

- Pick trial tasks from three kinds of coverage cell, covering one known case, one unseen case and one edge case from the exception axis.

- Let the agent finish or stall on its own, and do not answer its questions during the trial because each question marks a gap in the skill.

## Log the defects

- Record each defect with the cell it came from, the line of the skill the agent was following and what the agent did instead.

- Classify each defect as a missing definition, a missing procedure step, a missing tool or a missing gate.

- Write the defect log as a list in the trial output folder in a file named `defects.md`, with one entry per defect and the fields cell, skill section, expected, actual and class in that order.

- Read the cell field as the coverage row or the trial task kind where the defect surfaced, and name the skill under trial when its own coverage rows do not apply.

- Record the cells that a round tried and the cells it never tried in the closing section of the design note, and treat a round with a single trial task as valid when that record is present.

- Fix defects in that layer, and avoid patching the trial task itself.

## Stop conditions

- Repeat the trial after each fix round, and use a different fresh agent for each round.

- Stop after three rounds, and report any cell that still fails with the defect log attached instead of shipping the skill as complete.

- Record the passing cells and the round count in the delivery report, and name any cell that was never tried.
