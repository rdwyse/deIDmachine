# deIDmachine Data Contracts

This directory contains the machine-readable data contracts used by deIDmachine.

The schemas define how application records are represented, validated, linked, versioned, and exchanged between stages of the de-identification workflow.

They are implementation contracts. They do not independently redefine the deIDmachine architecture or the Epistemic System Architecture.

## Authority

The relevant authority boundaries are:

* **ESA** defines the epistemic constructs used by deIDmachine, including Artifact, Anchor, Scaffold, and Claim.
* **deIDmachine architecture** defines how those constructs are specialized for de-identification and how they interact with application-specific operational objects.
* **This directory** defines the machine-readable representation of those constructs and operational objects within deIDmachine.

When a schema conflicts with the documented architecture, the architecture is authoritative and the schema must be corrected.

Schemas may constrain representation more narrowly than the architecture when required for implementation, but they must not silently change the meaning of an architectural construct.

## Initial contract set

The initial schema set is divided into three groups.

### Shared components

Shared definitions used across multiple schemas, such as:

* identifiers;
* timestamps;
* source locations;
* provenance references;
* record status;
* schema versions;
* revision references; and
* integrity hashes.

### Epistemic records

Representations of ESA Constructs specialized for deIDmachine:

* Artifact;
* Anchor;
* Scaffold; and
* Claim.

Hypothesis and Theory remain valid ESA Constructs but are outside the initial deIDmachine contract set.

### Operational records

deIDmachine defines the following application-specific operational objects:

- Job
- Activity
- Review Decision
- Replacement Assignment
- Transformation Rule
- Output Artifact
- Validation Finding
- Validation Result

## Proposed organization

```text
schema/
├── README.md
├── common/
│   └── common.schema.yaml
├── epistemic/
│   ├── artifact.schema.yaml
│   ├── anchor.schema.yaml
│   ├── scaffold.schema.yaml
│   └── claim.schema.yaml
├── operational/
│   ├── job.schema.yaml
│   ├── activity.schema.yaml
│   ├── review-decision.schema.yaml
│   ├── replacement-assignment.schema.yaml
│   ├── transformation-rule.schema.yaml
│   ├── output-artifact.schema.yaml
│   ├── validation-finding.schema.yaml
│   └── validation-result.schema.yaml
└── examples/
    └── single-document-job.yaml
```

This structure may be revised as implementation reveals stable boundaries. New directories should not be introduced merely to mirror every architectural term. A schema should receive an independent file when it represents a separately validated record with its own lifecycle or reference identity.

## Contract principles

### Strict validation

Persisted records should reject undocumented fields.

Schemas should normally use:

```yaml
additionalProperties: false
```

or the JSON Schema 2020-12 equivalent appropriate to the schema’s composition.

Unexpected fields should produce validation failures rather than silently expanding the contract.

### Stable, non-semantic identifiers

Record identifiers must be stable and must not depend on mutable or sensitive content.

Identifiers should not embed:

* personal names;
* source text;
* filenames containing protected information;
* assigned roles;
* document titles; or
* current classification decisions.

Human-readable labels may be stored separately when useful.

### Explicit references

Relationships between records should be expressed through identifiers rather than nested duplication when the referenced object has its own identity and lifecycle.

For example:

```yaml
anchor_id: ANCH-...
artifact_id: ART-...
produced_by: ACT-...
```

A reference establishes linkage. It does not by itself establish that the referenced assertion or decision has been accepted.

### Source traceability

Every Anchor must remain traceable to a precise location in a specific source representation.

A source location should identify, as applicable:

* the Artifact;
* the source representation;
* page or section;
* start offset;
* end offset;
* offset unit; and
* an integrity value for the observed span or source representation.

Offsets must not be assumed to transfer across representations such as:

* original PDF text;
* OCR output;
* normalized text;
* Markdown;
* HTML; or
* rendered output.

### Observation does not contain accepted meaning

An Anchor records what is observable in the admitted source representation.

An Anchor must not itself establish:

* that a span is a person name;
* that multiple spans refer to the same person;
* that a person occupies a particular role;
* that the content is sensitive;
* that the content must be replaced; or
* which replacement should be used.

Automated detector output may be associated with an Anchor as a proposal, but the proposal must remain distinguishable from a reviewed Claim or Review Decision.

### Representation does not establish identity

A Scaffold organizes Anchors into one admissible representation for examination.

Membership in a Scaffold does not by itself establish that all included Anchors share a referent.

The contract must permit:

* competing Scaffolds;
* revised memberships;
* merged or separated candidate groupings; and
* traceable bases for proposed membership.

### Claims carry truth commitment

A Claim records an explicit assertion grounded in one or more Anchors or Scaffolds.

Examples include:

* multiple Anchors refer to the same person;
* a represented person occupies the role of mother;
* an Anchor contains identifying information;
* a represented referent requires de-identification.

Claims must remain independently identifiable, reviewable, revisable, and traceable to their supporting evidence.

### Decisions remain operational

A Review Decision records whether deIDmachine accepts, rejects, modifies, or defers a proposal for the current workflow.

A Review Decision does not change the epistemic class of the reviewed object.

For example:

* accepting an Anchor does not turn it into a Claim;
* accepting a Claim does not turn it into a Replacement Assignment;
* approving a replacement does not establish that transformation succeeded.

### Transformation remains separate from validation

Replacement Assignments and Transformation Rules specify what should be changed and how the change should be applied.

Transformation events record what was actually done.

Validation records whether the resulting output satisfies the required privacy and integrity conditions.

Successful rendering must not be treated as successful validation.

## Record lifecycle

Schemas should represent lifecycle state explicitly rather than encoding it through file placement or inferred absence.

Possible states may include:

```text
proposed
accepted
rejected
superseded
applied
validated
failed
```

Not every record type will use every state.

Lifecycle values must be defined within the schema for the relevant record rather than assumed globally when their meanings differ.

## Provenance

Every generated or reviewed record should identify the Activity that produced it.

An Activity may represent:

* source admission;
* text extraction;
* automated detection;
* Scaffold generation;
* human review;
* Claim creation;
* replacement assignment;
* transformation;
* validation; or
* export.

At minimum, provenance should preserve:

* activity identifier;
* activity type;
* actor or process;
* timestamp;
* relevant software or model version;
* input references; and
* output references.

Human and automated actions must remain distinguishable.

## Versioning

Each schema file is the canonical current definition of its named deIDmachine contract and is revised in place. Git preserves the schema’s revision history.

Schemas and persisted records carry explicit contract-version identifiers so that records can be validated against the contract under which they were created. Contract versions identify compatibility; they do not replace Git as the repository’s historical record.

A second schema version is introduced only when deIDmachine intentionally supports multiple incompatible contract generations simultaneously. Git history alone is the authoritative record of superseded schema definitions.

## Examples

The `examples/` directory contains complete records and workflow packages that validate against the schemas.

The first required example is a single-document de-identification job showing:

```text
source Artifact
    ↓
extracted representation
    ↓
candidate Anchors
    ↓
candidate Scaffold
    ↓
Claims
    ↓
Review Decisions
    ↓
Replacement Assignments
    ↓
transformation
    ↓
Output Artifact
    ↓
Validation Result
```

Examples are subordinate to the schemas. They illustrate valid use but do not create additional contract rules.

## Validation

All committed example records must validate against their declared schemas.

Schema validation should eventually check:

* JSON Schema validity;
* local `$ref` resolution;
* consistent schema-draft declarations;
* identifier format;
* required provenance;
* reference integrity within workflow packages;
* schema-version compatibility; and
* example synchronization.

Cross-record semantic validation may require application logic beyond JSON Schema.

Examples include:

* an Anchor referencing a nonexistent Artifact;
* a Review Decision targeting a missing Claim;
* a Replacement Assignment based on a rejected decision;
* an output span that cannot be traced to a transformation event; or
* a validation result referring to the wrong output representation.

## Development boundary

The first contracts should support one local command-line workflow operating on one text-bearing document.

The initial schema set does not need to support:

* cross-document identity resolution;
* generalized knowledge graphs;
* archive indexing;
* multi-tenant services;
* HTTP transport;
* graphical interfaces;
* autonomous explanatory reasoning; or
* generalized ESA persistence outside de-identification.

Those capabilities may be considered only after repeated implementation demonstrates a stable need and a clear contract boundary.
