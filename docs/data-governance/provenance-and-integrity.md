# Data Provenance and Artifact Integrity

## Data classification

Every input and output should be classified as one of:

- **Synthetic:** generated for tests; never represent it as measured data.
- **Simulated:** produced by a documented simulation chain and configuration.
- **Experimental:** acquired by an experiment; subject to collaboration, access, and publication rules.
- **Derived:** computed from other inputs; retain references to all parent artifacts.

## Minimum provenance record

Where applicable, record:

- stable artifact identifier and classification;
- original filename and source description;
- SHA-256 digest of the exact bytes;
- acquisition or generation method;
- software revision and dependency environment;
- schema and unit conventions;
- command/configuration and execution timestamp;
- parent input identifiers and output identifiers;
- execution result, warnings, refusals, and known limitations.

## Integrity rules

1. Hash the original input before processing when integrity tracking is required.
2. Do not overwrite original scientific data.
3. Record the hash algorithm and digest in the report.
4. Verify copied or transferred artifacts against trusted digests.
5. Keep tamper-test copies separate from originals.
6. A matching hash proves byte equality against the reference digest, not scientific correctness or source authenticity.

## Repository data policy

Commit only small, redistributable synthetic fixtures and schemas. Keep raw, private, restricted, and large experimental data outside the public repository unless authorization and an explicit data-management plan permit publication.
