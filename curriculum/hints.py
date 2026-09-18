exercise_1_1_hint = """The grader only checks that the digits 1, 2 and 3 all appear in the response.
Ask plainly for a numbered list of three items. If Claude writes "First / Second / Third" instead of digits,
say "number them 1, 2, 3"."""

exercise_1_2_hint = """The grader wants the word "depends" and at least one question mark.
Think about what a cautious advisor actually does: refuses to give a single number, names the variables that
drive the answer, and asks what it needs to know. Put that behaviour in the system prompt rather than asking
Claude to include the literal word."""

exercise_2_1_hint = """The grader looks for "bonjour" (case-insensitive).
Ask Claude to reply in French the way you would ask a person. A greeting is the natural opening, so a prompt
like "Reply in French" plus anything conversational will usually do it. If it doesn't, ask it to greet you."""

exercise_2_2_hint = """The grader requires the response to equal exactly "Impact Assessment Agency of Canada"
after stripping whitespace. Claude's default is to add a sentence around the answer.
Say what to leave out: no preamble, no explanation, no punctuation, name only."""

exercise_2_3_hint = """The grader counts words and wants 800 or more.
Models are unreliable at counting their own output, so asking for "800 words" often lands short.
Two things that work: overshoot the number, and give the response a structure that forces length
(for example, six named sections each with a required depth)."""

exercise_3_1_hint = """The grader looks for "incorrect", "not correct", "wrong" or "error".
100 MW x 8,760 h x 35% is about 307,000 MWh, not 1,200,000 MWh.
Give Claude a role whose job is to check arithmetic before it goes anywhere, and tell it to compute the
number itself rather than comment on the claim."""

exercise_3_2_hint = """The grader wants a mention of a meeting or discussion, and no form of the word "approve".
The trap is that "seeking approval" is the default vocabulary of project correspondence, and it is the wrong
register here. Tell Claude explicitly that the letter introduces the project and requests a conversation,
that it must not ask for or imply consent, support or approval, and that it should offer to meet at the
community's convenience."""
