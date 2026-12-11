# Minimal Skill - Sort Items by Type

The smallest skill that passes `scripts/check_skill.py`. Copy this folder, rename it, and replace the content; keep the shape.

## Definition

- Treat each item as a record with a type field and an age field measured in days.
- Route an item with a missing or unknown type to the unknown category instead of guessing.

## Procedure

- Group items by their type field, and sort each group by age in ascending order.
- Report the unknown category count beside the groups, never silently dropped.
- Read [Grouping detail](references/grouping.md) for the tie-breaking rule.

## Finding more capabilities

- Search the skill and tool catalogues of your environment for an existing sorting or grouping skill before extending this one.
