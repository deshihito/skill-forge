# Templates and a worked example

## Coverage table format

- Write the coverage table as a list with one entry per row, and give each entry the fields member, status and basis in that order.

- Write member as one population member, a group of members that share one treatment, or one interaction combination.

- Write status as covered or out of scope, and write basis as the section that covers the row or the reason the row is out of scope.

- Copy this sample entry and change only its values, keeping the field order, as in member items with a missing type field, status covered, basis the definition layer routes them to the unknown category.

## Design note layout

- Order a design note as population first, coverage table second, four layer split third, unseen member injection plan fourth and checker result fifth.

- Mark every value the user has not decided with the word UNDECIDED where it first appears in the note.

- Close the note with one unnumbered final section after the checker result, and list in it every skipped forge step with its assumption and every trial cell that was tried or never tried.

## Worked four layer example

- Read this example as one row of a larger skill, covering items that carry a type field and an age field and that a run sorts into groups.

- Definition layer for the example holds the meaning of the type field, the meaning of the age field with its unit, the precedence rule for fields that disagree and the unknown category that receives disagreements.

- Procedure layer for the example holds the steps that read the fields, apply the precedence rule and place each item in its group or in the unknown category.

- Tool layer for the example holds a deterministic script that reads the fields and prints the group of each item, so two runs always agree.

- Verification layer for the example holds the gate that every item lands in exactly one group and that the unknown category count is reported.
