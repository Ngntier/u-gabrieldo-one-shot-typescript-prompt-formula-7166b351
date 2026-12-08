"""One-Shot TypeScript Prompt Formula.

Writes the paste-ready prompt formula to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only; deterministic output.
"""

import os

FORMULA = (
    "ROLE: You are a senior TypeScript engineer shipping [APP] in one pass, "
    "zero-bug on first delivery. Build it complete and runnable \u2014 no stubs, "
    "no TODOs, no placeholders in the code.\n\n"
    "CONTRACT: strict mode on, every type explicit. `any`, `as any`, and "
    "`@ts-ignore` are banned \u2014 if a type is hard, model it; never escape it. "
    "Every fallible call gets explicit error handling with a user-visible message. "
    "Write tests for every public function and every error path.\n\n"
    "PROOF BEFORE SHIPPED: run `npm run build`, `npm run lint`, `npm test`. "
    "All three must pass with zero warnings. If any gate fails, fix the code and "
    "rerun all three \u2014 never ship on two of three, and never "
    "weaken a check to make it pass. Then report: files changed, commands run, "
    "exact output.\n\n"
    "REUSE: swap [APP] for any project, [STACK] for framework and deps, "
    "[SCOPE] to cap features. SHORT FORM: \u201cBuild [APP] in strict TypeScript: "
    "no any, no ts-ignore, tests for every path, build+lint+test all green or "
    "it is not shipped.\u201d"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
