# Coverage and population

## Enumerate before writing

- Enumerate the population along four axes before any procedure is written, covering targets, input kinds, operations and exceptions.

- Count a target as the thing the work acts on or counts, such as a file, a record, an account or a song, and count an input kind as a typed field that a target carries or that a run supplies, such as a type field, an age field or a state field.

- Count an operation as a change or a judgment the skill performs on a target, and count an exception as a way a target or a run can fall outside the stated ranges.

- Add the empty case, the oversized case, the malformed case and the interrupted case to the exception axis for every population.

- Derive the axes from the types in the domain, not from the examples that happen to be at hand.

## Fill the coverage table

- Make one row per population member by default, and group members that share the same treatment into one row that lists them.

- Use one row per combination of axes only when the outcome of an operation depends on that combination, and list those interaction rows separately from the grouped rows.

- Group instead of expanding when the full combination would pass about 50 rows, and state which axis drove the grouping.

- Mark each row as covered by a named section of the skill, or as out of scope with the reason written next to it.

- Name planned sections in a design note that precedes any built skill, and name existing sections once the skill is built, and keep the section names identical between the note and the built skill.

- Treat a row with no mark as a defect, and resolve it by covering it or by declaring it out of scope before the skill ships.

## Keep examples in their place

- Use examples only to illustrate a rule that already covers their whole row.

- Label every example as an example, and never let an example carry a condition that the rule itself does not state.

- Replace an example with a second example from a different row when readers could mistake the first one for the scope.
