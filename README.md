
# deIDmachine

deIDmachine is a traceable de-identification application for transforming sensitive source documents into privacy-safe outputs while preserving an auditable relationship between the source evidence, human decisions, and resulting transformations.

The application uses the Epistemic System Architecture (ESA) Construct Model to distinguish:

* source material admitted for examination;
* directly observable identifying information;
* representations that organize related observations;
* assertions about identity, role, and sensitivity; and
* operational decisions that determine how the source is transformed.

## Core flow

```text
Source document
    ↓
Artifact
    ↓
Identifying Anchors
    ↓
Identity Scaffolds
    ↓
Identity, role, and sensitivity Claims
    ↓
Human review decisions
    ↓
Replacement assignments
    ↓
Sanitized output
    ↓
Validation
```

deIDmachine does not treat automated extraction or classification as unquestioned fact. Candidate observations and relationships remain reviewable and traceable to precise locations in the original source.

## Application boundary

ESA defines the epistemic constructs used by deIDmachine:

* Artifact
* Anchor
* Scaffold
* Claim
* Hypothesis
* Theory

deIDmachine specializes the lower portion of that model for de-identification. It also defines application-specific operational objects that are not ESA Constructs, including:

* Job
* Review Decision
* Replacement Assignment
* Transformation Rule
* Output Artifact
* Validation Result

The application does not modify ESA’s Construct Model. Domain specialization occurs within deIDmachine.

## Initial scope

The initial version focuses on assisted de-identification of text-bearing documents.

Its responsibilities are:

1. admit a source document;
2. identify candidate sensitive text spans;
3. preserve precise source provenance;
4. organize related mentions for review;
5. record assertions about referent, role, and sensitivity;
6. obtain or record human review decisions;
7. assign consistent replacements;
8. render a sanitized output; and
9. validate the output for unresolved sensitive material.

The first implementation is intentionally limited to de-identification. Broader classification, archival analysis, semantic construction, or generalized entity-resolution capabilities may be extracted only after repeated implementation demonstrates a stable reusable boundary.

## Design principles

### Traceability

Every observation, assertion, decision, and transformation must remain traceable to the source material from which it arose.

### Human-reviewable inference

Automated systems may propose Anchors, Scaffolds, and Claims, but proposals must remain distinguishable from reviewed decisions.

### Epistemic and operational separation

Representing evidence and asserting what it means are different from deciding how a document should be transformed.

### Consistent replacement

Mentions determined to share a referent should receive coherent role-appropriate replacements across the output.

### Bounded implementation

deIDmachine solves de-identification first. It does not begin as a universal entity, classification, or semantic-construction engine.

## Status

The repository is in initial architecture definition. Data schemas, command-line interfaces, persistence formats, and transformation implementations remain to be specified.
