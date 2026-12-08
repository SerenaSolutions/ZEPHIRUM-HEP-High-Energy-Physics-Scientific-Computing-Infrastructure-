# Architecture Overview

## Purpose

ZEPHIRUM-HEP is intended to provide a modular, auditable software path for selected scientific data operations in High Energy Physics.

## Logical components

1. **Input inspection:** inspect file format and structural metadata, including ROOT trees or ntuples, without changing the source.
2. **Schema validation:** compare observed structures with declared schemas, including required branches and units.
3. **Kinematic reconstruction:** calculate quantities such as invariant mass from explicitly supplied momentum components and mass hypotheses.
4. **Pipeline orchestration:** execute stages, capture logs and exit codes, and create manifests linking inputs and outputs.
5. **Integrity verification:** compute cryptographic digests and detect unexpected artifact changes.
6. **Reporting:** produce machine-readable and human-readable records of outcomes, assumptions, and limitations.

## Data flow

```text
Scientific input
   |
   v
Non-destructive inspection
   |
   v
Schema and unit validation
   |
   v
Optional hypothesis-based reconstruction
   |
   v
Pipeline manifest + logs + reports
   |
   v
Artifact integrity verification
```

A stage must not imply that downstream scientific interpretation is valid merely because upstream software checks passed.

## Failure semantics

Invalid input, incompatible units, failed subprocesses, or integrity mismatches should result in explicit failure or refusal. A process-completion status is a software execution statement, not a physics conclusion.

## Implementation boundary

This document defines the intended architecture. Each component becomes implemented functionality only when its source, tests, and documented interfaces are committed and reviewed.
