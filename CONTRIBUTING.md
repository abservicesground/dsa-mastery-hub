# Contributing

Thanks for your interest in contributing to DSA Mastery Hub!

## How to Contribute

### Adding a New Problem

1. Create a folder under `problems/` using the format `problem-name/` (lowercase, hyphens instead of spaces).
2. Add a `README.md` following the template in any existing problem folder. Every README must include: problem statement, examples, at least two solution approaches with complexity analysis, a comparison table, key takeaway, and related problems.
3. Add a `solutions.py` with all approaches in one file, clearly labeled with section headers and complexity comments.
4. Include the credit header in `solutions.py` if the problem has a baseline solution from the original repository.

### Improving an Existing Problem

- Add a new approach that offers a meaningful trade-off (don't add approaches that are strictly worse and teach nothing).
- Improve explanations — make them clearer, more precise, or better at building intuition.
- Fix complexity claims that are incorrect or insufficiently justified.
- Add missing related problems.

### Style Guidelines

- Python only (for now).
- Descriptive variable names — no single-letter names except loop counters (`i`, `j`, `k`).
- Comment every non-obvious line.
- Complexity claims must be verifiable. If a claim is subtle, add a sentence proving it.
- Explanations target someone who has seen the topic once — not a beginner, not an expert.
- No vague statements like "this is efficient" — always quantify.

### Process

1. Fork the repo.
2. Create a branch for your changes.
3. Submit a pull request with a clear description of what you changed and why.

## Code of Conduct

Be respectful, be helpful, be accurate. This is a learning resource — prioritize clarity over cleverness.
