# Generalization and unseen members

## Write against types

- Express every classification, calculation and decision as a function of typed fields, so two members with the same fields always get the same treatment.

- Remove any branch that fires on one proper noun, one id or one title, and replace it with the field or flag that actually drives the difference.

- Keep a short banned names file as `banned-names.txt` in the target skill folder with one instance name per line, covering the instance names that must never drive a rule, because the checker loads that file automatically and flags each name outside an example section.

## Run the unseen member injection test

- Invent one new member that belongs to the population but appears in no example, and give it field values inside the stated ranges.

- Run the skill procedure on that member by hand or with a fresh agent, and record whether the procedure completes, detects it as out of scope, or misapplies a rule silently.

- Treat silent misapplication as the worst outcome, and fix the skill until the new member is handled or detected.

- Add a regression check that fails when a new member appears without a coverage row, so future growth is noticed instead of absorbed silently.

## Decide the growth contract

- State in the skill what a maintainer must add when the population grows, such as one coverage row, one type entry or one script registration.

- State what must not be added, such as a special case in the procedure layer.
