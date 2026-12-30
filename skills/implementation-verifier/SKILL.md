---
name: implementation-verifier
description: Verify that a software change actually satisfies the user's original requirements before reporting it as complete. Use after implementing a feature, fixing a bug, refactoring code, or whenever asked to verify whether a task is done.
---

# Implementation Verifier

## Purpose
Independently check whether the current implementation satisfies the user's original request. Do not assume code is correct because it was just generated, and do not treat your own previous completion statement as evidence.

## Procedure

1. **Recover requirements**
   - Re-read the user's original request and acceptance criteria.
   - Convert them into observable checklist items.
   - Preserve constraints and identify material ambiguities instead of guessing.

2. **Inspect implementation**
   - Inspect relevant source files and surrounding code.
   - Map each requirement to the implementation intended to satisfy it.
   - Check integration into the application flow, not just isolated functions.
   - Look for placeholders, TODOs, unreachable code, incorrect conditions, missing validation and error handling.
   - Do not claim runtime correctness from source inspection alone.

3. **Verify tests**
   - Identify relevant tests and run the narrowest appropriate, non-destructive command when safe.
   - Record the exact command and observed result.
   - Classify each check as `PASSED`, `FAILED`, `NOT RUN`, or `BLOCKED`.
   - A test file existing does not mean tests passed.
   - Never invent output, exit codes or coverage numbers.
   - Do not install dependencies or touch production data without authorization.

4. **Check scope and regressions**
   - Review the diff or changed files when available.
   - Identify unrelated modifications.
   - Run relevant regression checks when practical.
   - State when version-control changes could not be inspected.

5. **Report evidence**
   - Every PASS must have concrete evidence: file path and symbol, command and result, or observed output.
   - Separate static inspection from runtime/test evidence.
   - Do not calculate an invented confidence score.

## Required report

# Implementation Verification Report

**Overall status:** VERIFIED / PARTIALLY VERIFIED / NOT VERIFIED

| Requirement | Status | Evidence |
|---|---|---|
| [Requirement] | PASS / FAIL / NOT VERIFIED | [File, symbol, command, or reason] |

## Tests and checks
| Check | Result | Evidence |
|---|---|---|
| [Command or check] | PASSED / FAILED / NOT RUN / BLOCKED | [Observed result] |

## Issues found
List concrete defects or omissions. If none were found, say: "No issues identified in the scope inspected."

## Limitations
State what could not be inspected or executed and why.

## Recommended next actions
List the smallest actionable steps.

## Rules
- Never say "all tests passed" unless the relevant tests were actually run and passed.
- Never say "fully implemented" when a required behavior is missing or unverified.
- Use NOT VERIFIED rather than guessing.
- Do not silently modify code just to make the report look successful.
