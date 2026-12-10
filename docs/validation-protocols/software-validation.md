# Software Validation Protocol

## Objective

Define a repeatable minimum protocol for validating software behavior without conflating it with experimental physics validation.

## Test layers

1. **Unit tests:** individual parsers, validators, calculations, and hash utilities.
2. **Integration tests:** component interactions using controlled fixtures.
3. **Adversarial tests:** missing branches, incompatible units, malformed inputs, duplicate identifiers, failed subprocesses, and altered artifacts.
4. **Reproducibility checks:** rerun documented commands in a clean environment and compare expected outputs.
5. **Independent review:** inspect methods, evidence, assumptions, and limitations separately from the implementation author.

## Required test record

Each test report should include a unique identifier, purpose, scope, input classification, input hashes, software revision, environment, command, expected behavior, observed behavior, exit status, output artifact references, and limitations.

## Outcome vocabulary

Use explicit outcomes such as `PASS`, `FAIL`, `REFUSED`, and `NOT_RUN`. Do not convert a refusal or skipped stage into a successful scientific result.

## Scientific boundary

A successful software-validation protocol demonstrates only the tested software properties under the stated conditions. It does not establish detector performance, experimental reproducibility, or physical conclusions.
