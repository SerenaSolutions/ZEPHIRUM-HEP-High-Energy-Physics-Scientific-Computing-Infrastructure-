# ZEPHIRUM-HEP
## High Energy Physics Scientific Computing Infrastructure

ZEPHIRUM-HEP is an auditable, modular software infrastructure for scientific data workflows in High Energy Physics (HEP).

The project is being developed around ROOT data inspection, physics-schema validation, hypothesis-based particle kinematic reconstruction, reproducible pipeline orchestration, and cryptographic integrity verification of generated artifacts.

> **Scientific scope:** software validation and reproducibility are not equivalent to experimental physics validation. Results obtained with synthetic fixtures demonstrate software behavior only. They do not establish detector calibration, particle identification, experimental discovery, or validation against real collision data.

## Objectives

- Inspect ROOT files and record structural metadata without modifying source data.
- Validate data schemas, required branches, and declared physical units.
- Calculate invariant-mass quantities from explicitly supplied four-vector inputs and mass hypotheses.
- Orchestrate pipeline stages with manifests, logs, exit-status checks, and traceable reports.
- Verify artifact integrity using cryptographic hashes and controlled tamper-detection tests.
- Preserve assumptions, provenance, validation evidence, and limitations alongside results.

## Evidence baseline

The following milestones are recorded from the development evidence supplied by the project team. The original report files and source code have not yet been imported into this repository; they must be transferred and checked before being treated as repository artifacts.

| Milestone | Reported software-level evidence | Scope limitation |
|---|---|---|
| Pipeline 003 | Synthetic ROOT TTree fixture, schema validation, successful pipeline process completion. | Synthetic data only; not experimental physics validation. |
| Adversarial test 004 | Rejection of a schema with a missing branch and a schema with an incompatible declared unit. | Tests validation behavior, not detector or physics correctness. |
| Integrity test 005 | SHA-256 checks of two artifacts and detection of tampered copies while preserving originals. | Software artifact-integrity test using synthetic data. |

The status `ALL_REQUESTED_PROCESSES_SUCCEEDED` denotes successful completion of requested software processes; it must not be interpreted as scientific validation.

## Intended component architecture

- **ROOT inspection:** metadata and structure inspection for ROOT files.
- **Schema validation:** structural checks for branches, data types, and declared units.
- **Kinematic reconstruction:** calculations from explicit particle hypotheses and momentum inputs.
- **Pipeline orchestration:** stage execution, manifests, logs, and failure propagation.
- **Integrity verification:** artifact hashing and tamper detection.
- **Scientific governance:** provenance, assumptions, validation protocols, and limitations.

## Repository map

```text
.github/                 CI workflows and contribution templates
docs/                    Architecture, methodology, governance, protocols
src/                     Implementation modules (to be imported and verified)
tests/                   Automated tests (to be imported and verified)
data/synthetic/          Synthetic fixtures only
data/schemas/            Schema definitions and examples
examples/                Reproducible usage examples
scripts/                 Maintenance and validation utilities
reports/                 Auditable generated reports (to be imported and verified)
```

This is the target organization, not a claim that all components are already implemented. Directories become authoritative when actual files are committed.

## Engineering and scientific principles

1. **Evidence before claims:** capabilities require tests, reports, or documented external validation.
2. **Provenance:** preserve input identity, software version, configuration, and output hashes where applicable.
3. **Non-destructive inspection:** source scientific data must not be silently modified.
4. **Explicit assumptions:** units, particle hypotheses, and data semantics must be declared.
5. **Fail closed:** invalid schemas, failed subprocesses, or integrity mismatches must not be reported as successful processing.
6. **Reproducibility:** document dependencies, fixtures, commands, and expected outcomes.
7. **Honest scope:** distinguish software correctness, data quality, detector validation, and physical interpretation.

## Implementation status

This repository is at its initial governance and documentation baseline. The original implementation, dependency lockfiles, tests, and audit artifacts are not represented as imported until their actual contents are available and verified. No production-readiness or experimental-validation claim is made.

See [Scientific validation scope](docs/scientific-methodology/validation-scope.md), [architecture overview](docs/architecture/overview.md), and [data governance](docs/data-governance/provenance-and-integrity.md).

## Contributing

Contributions should include tests, reproducibility details, and a clear statement of scientific assumptions. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Security

Please report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).
