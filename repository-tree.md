# Repository Tree

This document records the current repository layout.

It is descriptive rather than authoritative. Architectural authority
remains with the canonical documents under `docs/`, and the epistemic
constructs remain defined by the Epistemic System Architecture (ESA).
Schemas are implementation contracts subordinate to that architecture.

```text
.
├── README.md
├── repository-tree.md
├── docs/
│   ├── architecture.md
│   └── esa-profile.md
└── schema/
    ├── README.MD
    ├── operational/
    │   └── activity.schema.yaml
    ├── reference/
    │   ├── agent.schema.yaml
    │   └── tool.schema.yaml
    └── examples/
        ├── detection-activity.example.yaml
        ├── human-review-activity.example.yaml
        ├── agent-reviewer.example.yaml
        ├── tool-ner-model.example.yaml
        └── INVALID-collapsed-activity.example.yaml
```

## Entry Point

Begin with [`README.md`](README.md), then
[`docs/architecture.md`](docs/architecture.md) and
[`docs/esa-profile.md`](docs/esa-profile.md).

## Schema Layout

- `schema/README.MD` — data-contract authority note, principles, and versioning.
- `schema/operational/` — deIDmachine operational records. `activity.schema.yaml`
  is the operational profile of ESA Activity.
- `schema/reference/` — shared reference records. `agent.schema.yaml` and
  `tool.schema.yaml` profile ESA Agent and ESA Tool (pinned vocabularies).
- `schema/examples/` — instances that must validate against the schemas,
  including `INVALID-collapsed-activity.example.yaml`, a deliberate negative
  fixture that must fail validation.
