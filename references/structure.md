# Structure optimization

## The four layers

- Keep the definition layer first, and give every type, field and role a meaning, a unit and its conditions there.

- State a precedence order in the definition layer when two fields can disagree about the same classification, or route every disagreement to an explicit unknown category, and never leave the choice implicit.

- Keep the procedure layer second, and write each step as an operation over the defined types with its input and output named.

- Keep the tool layer third, and place deterministic scripts under `scripts/` for counting, parsing, diffing, converting and checking.

- Place a step that calls an outside service in the tool layer as well, and mark it as service backed and non deterministic in the definition layer.

- Give every service backed step a selection criterion, a fallback for when the service fails or disagrees, and a verification gate that does not trust its raw output, and leave the choice of service as UNDECIDED when the user has not chosen one.

- Keep the verification layer last, and state the numeric or observable gate that decides whether the work passed.

## File layout

- Keep the method in `SKILL.md` and the name, title, description and category in `skill.yaml` beside it.

- Keep long or conditional detail in `references/` and link each reference from the section that needs it, in both directions when the reference also names the body.

- Keep helper scripts in `scripts/` and call them by their full path from the body.

## Signs the structure is wrong

- Rewrite a section when a procedure step has to explain what a field means, because that meaning belongs in the definition layer.

- Split a section when one bullet carries two ideas or when a reader must hold an earlier section in mind to follow a later one.

- Move a step into a script when two runs of the same step could give different answers, because that step is mechanical and not a judgment.
