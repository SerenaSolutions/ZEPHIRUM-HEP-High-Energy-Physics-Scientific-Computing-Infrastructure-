# Scientific Validation Scope

## Why scope separation matters

Scientific computing systems can pass software tests while still operating on synthetic data, incomplete schemas, uncalibrated measurements, or unverified physical assumptions. ZEPHIRUM-HEP therefore separates software validation from data validation and experimental physics validation.

## Evidence classes

| Class | What it can establish | What it cannot establish by itself |
|---|---|---|
| Software unit/integration test | Expected program behavior for tested inputs. | Correctness of an experimental measurement. |
| Synthetic-data pipeline test | Pipeline behavior for controlled fixtures. | Performance on real detector data. |
| Schema and unit validation | Structural compatibility with a declared schema. | That the schema accurately describes an experiment. |
| Integrity/hash test | Whether bytes match a recorded digest and whether changes are detected. | Scientific validity or provenance authenticity without trusted controls. |
| Simulation study | Behavior under stated simulation assumptions. | Agreement with nature or detector calibration. |
| Experimental validation | Agreement with documented experimental procedures and independent evidence. | Broader claims outside the validated dataset and analysis scope. |

## Recorded development milestones

### Pipeline 003

Reported evidence: a synthetic ROOT TTree fixture with two entries was processed alongside a schema declaring energy in GeV; ROOT inspection and schema validation completed successfully.

Scope: software pipeline execution and schema handling with synthetic data.

Not established: experimental data compatibility, detector calibration, particle identification, or physical discovery.

### Adversarial test 004

Reported evidence: the pipeline rejected a schema with a missing branch and a schema declaring an incompatible unit (GeV/c² for an energy quantity).

Scope: negative-path behavior for schema and unit validation.

Not established: correctness of experimental metadata or physics interpretation.

### Integrity test 005

Reported evidence: SHA-256 digests were checked for two artifacts; tampered copies were detected and original files remained unchanged.

Scope: software artifact-integrity behavior using synthetic-data workflow artifacts.

Not established: authenticity of the original source, correctness of scientific content, or experimental validity.

## Required reporting language

Use terms such as:
- "software validation passed for the tested fixture";
- "synthetic-data pipeline test";
- "schema compatibility check";
- "artifact hash matched";
- "tampering detected in the test copy".

Avoid unsupported terms such as:
- "experimentally validated";
- "particle discovered";
- "detector validated";
- "physics proven";
unless supported by a separate, documented scientific validation process.

## Acceptance criteria for stronger claims

Any future experimental claim must identify the dataset and collaboration permissions, detector and reconstruction conditions, calibration and uncertainty treatment, analysis selection, reference or control samples, independent review, and reproducible evidence. The applicable requirements depend on the experiment and analysis.
