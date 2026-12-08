# Contributing to ZEPHIRUM-HEP

Thank you for contributing. This project prioritizes reproducibility, traceability, and scientifically bounded claims.

## Before submitting

- Read the scientific scope and validation criteria in `docs/scientific-methodology/validation-scope.md`.
- Open an issue for substantial changes so scope and acceptance criteria are explicit.
- Keep changes focused and use descriptive commit messages.
- Do not commit private, licensed, embargoed, or otherwise restricted experimental data.

## Code and tests

- Add or update automated tests for behavior changes.
- Use explicit units and document assumptions at interfaces.
- Prefer deterministic tests and small synthetic fixtures.
- Clearly label synthetic, simulated, derived, and experimental data.
- A passing software test must not be described as experimental physics validation.

## Reports and provenance

Reports should identify inputs, configuration, software revision, execution status, and output hashes where applicable. Preserve failed and refused outcomes; do not silently discard them.

## Pull requests

A pull request should explain the motivation, changes, validation performed, known limitations, and any compatibility impact. Include reproducible commands and expected results when possible.
