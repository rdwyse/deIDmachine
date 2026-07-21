# ESA De-identification Profile

## Purpose

This document defines how deIDmachine applies the ESA Construct Model within the de-identification domain.

It does not redefine ESA Constructs. It specifies the domain content that deIDmachine may express through those Constructs and identifies operational objects that remain outside the Construct Model.

## Construct mapping

| ESA Construct | Producing behavior | deIDmachine use                                                                                |
| ------------- | ------------------ | ---------------------------------------------------------------------------------------------- |
| Artifact      | Selection          | Admit a source-bearing document for examination                                                |
| Anchor        | Observation        | Record a directly verifiable candidate sensitive span at a precise source location             |
| Scaffold      | Representation     | Organize related Anchors for identity, role, similarity, chronology, or contextual examination |
| Claim         | Assertion          | Assert referent identity, role, sensitivity, or another proposition warranted by a Scaffold    |
| Hypothesis    | Explanation        | Explain ambiguous or conflicting identity evidence when necessary                              |
| Theory        | Integration        | Not expected in the initial de-identification workflow                                         |

## Artifact profile

A deIDmachine Artifact may include:

* original document;
* normalized text extraction;
* page image;
* structured document representation;
* attachment admitted as an independent source.

The specific source representation must preserve sufficient provenance to locate subsequent Anchors.

A transformed output is not automatically an ESA Artifact. It becomes one only if admitted through Selection for subsequent examination.

## Anchor profile

A deID Anchor must identify:

* the observable source content;
* the Artifact from which it was observed;
* a reproducible source location; and
* the observation activity that produced it.

Candidate Anchor categories may include:

* person name;
* organization;
* geographic location;
* street address;
* telephone number;
* email address;
* date;
* identifier;
* age;
* professional role;
* family role;
* pronoun or indirect reference;
* other policy-defined sensitive content.

Category assignment should not obscure the distinction between the observable text and assertions made about it.

For example:

```text
Observable text:
"Kelly Jones"

Possible asserted category:
Person name
```

The text occurrence is an Anchor. The proposition that it is a person name may be represented as a Claim when the distinction matters.

## Scaffold profile

The initial Scaffold type is a candidate identity Scaffold.

It may organize Anchors using represented features such as:

* textual similarity;
* shared name components;
* pronoun chains;
* document section;
* syntactic relationship;
* family relationship;
* professional relationship;
* chronological continuity;
* participation in the same event;
* proximity within the source;
* shared identifier;
* model-generated similarity score.

These features organize evidence for examination. They do not independently establish shared identity.

An identity Scaffold may be:

* proposed;
* reviewed;
* revised;
* split;
* merged;
* superseded; or
* retained alongside an alternative Scaffold.

Review state does not alter its Construct class.

## Claim profile

Claims relevant to de-identification may include:

### Referent Claims

* These Anchors refer to the same individual.
* These Anchors refer to different individuals.
* This pronoun refers to the person represented by Scaffold S3.

### Role Claims

* This person is the student.
* This person is the student's mother.
* This person is a teacher.
* This organization is the student's school.

### Sensitivity Claims

* This Anchor contains direct identifying information.
* This combination of Anchors creates indirect identifying risk.
* This date is protected under the active de-identification policy.
* This role reference may remain unmodified.

### Transformation-relevant Claims

* This mention must be treated consistently with other mentions of the same referent.
* This identifier cannot be safely retained in the output.
* This temporal relationship must be preserved after date transformation.

Claims remain distinct from approval and replacement instructions.

## Operational objects outside ESA

The following are deIDmachine application objects and must not be introduced as additional ESA Constructs:

* Job;
* candidate status;
* review queue item;
* reviewer decision;
* replacement assignment;
* pseudonym;
* transformation rule;
* renderer;
* validation finding;
* export package.

These objects may reference ESA Constructs and their provenance.

## Example

### Artifact

```text
Psychological evaluation, page 1 through page 12
```

### Anchors

```text
A1: "Kelly Jones" — page 1, paragraph 2
A2: "Mrs. Jones" — page 3, paragraph 4
A3: "Mother" — page 5, paragraph 1
A4: "she" — page 5, paragraph 3
```

### Scaffold

```text
S1: Candidate identity organization

Members:
- A1
- A2
- A3
- A4

Represented relationships:
- Jones surname correspondence
- parent-interview context
- pronoun continuity
- shared narrative role
```

### Claims

```text
C1: A1, A2, A3, and A4 refer to the same person.
C2: The person represented through S1 is the student's mother.
C3: A1 and A2 contain direct identifying information.
C4: Mentions represented through S1 require consistent treatment.
```

### Operational decisions

```text
D1: Accept C1.
D2: Accept C2.
D3: Accept C3.
D4: Assign pseudonym "Mother A."
D5: Replace A1 and A2 with "Mother A."
D6: Preserve contextually appropriate generic references for A3 and A4.
```

### Output

```text
A sanitized document in which direct identifying mentions are replaced consistently while role and narrative meaning remain intelligible.
```

## Profile invariants

1. Every Anchor remains traceable to a precise location in an admitted Artifact.
2. A Scaffold organizes Anchors without asserting what their relationships mean.
3. Shared referent, role, and sensitivity are expressed as Claims.
4. Review approval does not change the Construct class of an object.
5. Replacement Assignments and Transformation Rules remain outside ESA.
6. Automated proposals remain distinguishable from reviewed conclusions.
7. Revision does not erase provenance.
8. Alternative Scaffolds and contradictory Claims may coexist until resolved operationally.
9. Domain specialization does not add, remove, or redefine ESA Construct classes.

