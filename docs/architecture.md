# deIDmachine Architecture

## Purpose

deIDmachine produces privacy-safe representations of sensitive documents while preserving an explicit audit path from the resulting output back to the original source evidence and the decisions that governed each transformation.

The architecture separates three concerns:

1. epistemic construction;
2. human and automated decision-making; and
3. document transformation.

These concerns interact but must not be collapsed into one another.

## Architectural flow

```text
Input
    ↓
Source admission
    ↓
Observation
    ↓
Representation
    ↓
Assertion
    ↓
Review
    ↓
Transformation planning
    ↓
Rendering
    ↓
Validation
    ↓
Export
```

## Epistemic layer

The epistemic layer uses constructs defined by ESA.

### Artifact

The source-bearing document admitted for examination.

Examples:

* psychological evaluation;
* individualized education program;
* clinical note;
* email;
* spreadsheet;
* extracted text representation.

The Artifact is the origin of formal provenance. Admission does not alter the source itself.

### Anchor

A directly verifiable observation tied to a precise location in an Artifact.

Examples:

* `Kelly Jones`;
* `Mrs. Jones`;
* `Mother reported...`;
* a street address;
* a telephone number;
* a date of birth;
* a record identifier.

An Anchor records what appears in the source. It does not independently assert identity, role, sensitivity, or replacement.

### Scaffold

One admissible representational organization of Anchors for examination.

For deIDmachine, the primary initial Scaffold is an identity-oriented organization of potentially related mentions.

Example:

```text
Candidate Person Scaffold

Anchors
- "Kelly Jones" — page 1, paragraph 2
- "Mrs. Jones" — page 3, paragraph 4
- "Mother" — page 5, paragraph 1
- "she" — page 5, paragraph 3

Represented relationships
- lexical similarity
- shared document context
- pronoun continuity
- participation in parent interview
```

The Scaffold makes possible relationships salient. It does not assert that the Anchors definitely share one referent.

Multiple admissible Scaffolds may organize the same Anchors differently.

### Claim

A traceable assertion grounded in one or more Scaffolds and their constituent Anchors.

Examples:

* Anchors A12, A19, A24, and A27 refer to the same person.
* The represented person occupies the role of mother.
* Anchor A12 contains direct identifying information.
* The person represented by Scaffold S4 requires de-identification.

Claims introduce truth commitment and remain contestable, revisable, and traceable.

### Hypothesis and Theory

Hypotheses and Theories are valid ESA Constructs but are not expected to be central to the initial deIDmachine workflow.

An explanatory Hypothesis might be relevant when resolving ambiguous evidence, such as:

> The differing surnames likely reflect a change in family name.

The de-identification workflow should not manufacture explanatory constructs when operational resolution can be completed through Anchors, Scaffolds, and Claims.

## Operational layer

Operational objects belong to deIDmachine rather than the ESA Construct Model.

### Activity

Records a bounded human or automated operation performed during a de-identification Job.

Examples include:

- source admission;
- text extraction;
- candidate Anchor generation;
- Scaffold construction;
- human review;
- Claim creation;
- replacement assignment;
- transformation;
- validation; and
- export.

Activities preserve provenance by identifying the actor or process, inputs, outputs, configuration, software or model version, and execution time.

An Activity records that an operation occurred. It does not independently establish the correctness of its outputs.

### Job

Tracks one execution of the de-identification workflow, including input, status, configuration, review state, and outputs.

### Review Decision

Records a human or authorized process decision concerning a proposed Anchor, Scaffold, Claim, or transformation.

Examples:

* confirm candidate Anchor;
* reject false-positive Anchor;
* merge candidate Scaffolds;
* separate incorrectly grouped mentions;
* accept role Claim;
* reject sensitivity Claim.

A Review Decision does not change the Construct class of the reviewed object.

### Replacement Assignment

Associates an approved sensitive referent or Anchor with an output representation.

Examples:

* `Kelly Jones` → `Mother A`
* `Robert Jones` → `Student A`
* `123 Main Street` → `[ADDRESS REDACTED]`

A Replacement Assignment is an operational instruction, not an epistemic Claim.

### Transformation Rule

Defines how approved Replacement Assignments are applied to a source representation.

Rules may govern:

* direct substitution;
* role-preserving pseudonymization;
* date shifting;
* partial masking;
* structural redaction;
* formatting preservation.

### Output Artifact

The rendered privacy-safe product.

The output may subsequently be admitted into an evidentiary corpus as a new ESA Artifact through a separate act of Selection. It does not automatically become an Artifact merely because it was produced.

### Validation Finding

Records one discrete condition identified during validation of an Output Artifact.

Examples include:

- an unresolved sensitive Anchor;
- an inconsistent replacement;
- a replacement collision;
- a missing document section;
- malformed output; or
- residual identifying information.

A Validation Finding records an individual issue or confirmed condition. It does not by itself determine the overall validation outcome.

### Validation Result

Aggregates the Validation Findings and other validation checks associated with an Output Artifact.

A Validation Result may record:

- overall pass, fail, or review-required status;
- the Findings considered;
- checks completed;
- reviewer sign-off; and
- validation configuration.

The Validation Result is the aggregate outcome; Validation Findings are its individually traceable components.

## Separation of concerns

The following distinctions are architectural invariants.

### Observation is not classification

Detecting a text span records a candidate observation. It does not establish what the text means.

### Representation is not assertion

Grouping mentions into a Scaffold makes a possible relationship available for examination. It does not establish common identity.

### Assertion is not decision

A Claim may state that material is identifying. A Review Decision determines whether the application accepts that Claim for the current job.

### Decision is not transformation

Approval determines what should happen. Transformation Rules determine how it happens.

### Transformation is not validation

Successful rendering does not establish that the result is privacy-safe. Validation remains a distinct operation.

## Initial implementation boundary

The first implementation should support:

```text
one input document
    ↓
text extraction
    ↓
candidate Anchor generation
    ↓
candidate identity Scaffold construction
    ↓
human review
    ↓
Claim confirmation
    ↓
replacement assignment
    ↓
sanitized rendering
    ↓
validation report
```

The architecture does not yet require:

* a generalized semantic-construction engine;
* cross-document identity resolution;
* autonomous explanatory reasoning;
* archive indexing;
* generalized knowledge graphs;
* multiple domain profiles;
* an HTTP service;
* a graphical interface.

These capabilities may be considered after the initial CLI workflow is stable.

