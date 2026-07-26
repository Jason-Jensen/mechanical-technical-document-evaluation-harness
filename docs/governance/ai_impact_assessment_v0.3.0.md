# AI Impact Assessment

**Assessment ID:** AIMS-IA-001

**Version:** 0.3.0

**Date:** 2026-07-26

## 1. Scope and Systems

This assessment covers:

- `AIS-001`: generative-AI assistance used for project planning, research,
  coding, testing, documentation, and repository operations;
- `AIS-002`: the deterministic package-assurance evaluator that constrains and
  evaluates candidate artifacts but does not call an AI model; and
- `AIS-003`: future model-based extraction or agent capabilities, currently
  prohibited and not implemented.

## 2. Intended Benefits

- reduce repetitive review and implementation effort;
- find structured package inconsistencies earlier;
- produce traceable evidence for qualified human review;
- preserve failure states and reduce unsupported confidence;
- improve project learning through durable tests and controls; and
- support a bounded future audit service if technical and human evidence is
  sufficient.

## 3. Affected Parties

- project owner and maintainers;
- qualified engineering reviewers;
- future clients and document-control personnel;
- engineers, fabricators, operators, and others who could rely on package
  release information; and
- data or intellectual-property owners whose material could enter the workflow.

No current output is authorized to make an autonomous safety-critical decision.

## 4. Material Adverse Impacts

| Impact | Mechanism | Current control |
|---|---|---|
| Unsafe reliance on a wrong or incomplete result | Hallucination, false negative, missing authority, or automation bias | Human sign-off boundary, evidence-linked findings, explicit states, release holds |
| Unnecessary delay or review burden | False positives or low-value findings | Clean-package tests, exact evidence, reviewer feedback objectives |
| Loss of accountability | AI action presented as human or engineering approval | Named roles, immutable records, no autonomous release |
| Confidentiality, privacy, or IP harm | Unauthorized material uploaded, retained, or reproduced | Source authorization gate, data classification, stop condition, no supplied standard in Git |
| Security compromise or manipulated output | Prompt injection, untrusted artifacts, credentials, dependencies, or tools | Treat content as data, least privilege, bounded tools, CI and review |
| Inability to reproduce or contest a result | Model/provider/environment changes or missing evidence | Versioned changes, fingerprints, stable paths, preservation, challenge route |
| Misleading performance claim | Contaminated benchmark or tool failure reported as semantic accuracy | Isolated custody, failed-run preservation, separate failure states, claim boundary |
| Unequal or inaccessible treatment | Review priority or future model behavior disadvantages a group | Stakeholder review requirement, fairness/accessibility assessment before external use |
| Evidence exposure or mutation through a review interface | Arbitrary paths, old runs, external content, or write actions enter a presentation layer | Fixed synthetic scenarios, in-memory run registry, containment and allowlists, read-only views, loopback binding |
| Stored evidence is presented incorrectly | A user interface recomputes, hides, or reinterprets the evaluator state or hold | UI derives from the immutable result, displays control counts and evidence, and keeps the human boundary visible |
| Draft redline is mistaken for an approved drawing change | A persuasive annotation is applied without accepted evidence or qualified review | Original drawing remains immutable; redline is a versioned sidecar linked to a finding, lens, evidence region, method, and reviewer disposition |
| Review-lens label implies competence or independence that does not exist | Several prompts or one model are presented as senior, quality, or independent engineering review | Each lens has a declared authority and benchmark; independence requires documented provider, configuration, evidence, evaluator, and qualified-reviewer separation |
| Standards review invents or misapplies a requirement | Restricted text, wrong edition, missing jurisdiction, or model inference is treated as a code check | Licensed exact requirements, declared applicability, deterministic comparison, competent review, and a separate gate are mandatory |

## 5. System Decisions

### AIS-001: active with controls

Generative AI may assist work within accepted scope. It cannot accept its own
high-risk work, release the product, make engineering sign-off, invent source
authority, or use restricted data without authorization. Material output is
verified through tests, evidence inspection, and human review.

### AIS-002: active deterministic control component

The package evaluator is not represented as AI. Its deterministic behavior,
explicit result states, immutable outputs, and independent execution reduce
AI-producer risk. D-120 supplies accepted exact-family synthetic benchmark
evidence. D-125 authorizes a loopback-only local presentation adapter over the
five accepted development scenarios. The adapter does not change evaluator
semantics, accept client data, or authorize release.

### P5.4 local presentation change

The local Audit Explorer adds an internal review surface for the project owner,
maintainers, and supervised demonstration reviewers. It introduces no new data
class, affected external group, engineering authority, or evaluator rule. Its
benefit is easier inspection of state, holds, control outcomes, findings,
staged inputs, and the four immutable outputs.

Reasonably foreseeable harms are automation bias, evidence being shown without
its limitation, local-file disclosure through path traversal, mutation of
source or prior evidence, and an inaccessible or misleading layout. D-125
controls these through fixed scenario identifiers, loopback and same-origin
serving, no upload or path input, a current-process run registry, file
containment and allowlists, read-only source views, exact stored-result fields,
visible human authority, focused security tests, and desktop/mobile browser
review. This is internal usability evidence, not a broad accessibility,
security-certification, or external stakeholder claim.

### AIS-003: prohibited pending a new gate

PDF/CAD extraction, generic agents, RAG, hosted APIs, databases, autonomous
redlining, reward models, and production model use remain outside v0.3.0.
Authorization requires a new impact assessment, threat model, data and supplier
review, benchmark, monitoring plan, and owner decision.

### P6.0 manufacturer multimodal definition

D-127 selects a manufacturer reviewing a BOM and mechanical drawing as the
initial product hypothesis and authorizes definition work only. The intended
first job is to identify costly package inconsistencies before purchasing,
fabrication, or assembly acts and to show the exact drawing and BOM evidence.

P6.0 defines a self-authored guarded-drive demonstrator, candidate-observation
contract, deterministic authority boundary, benchmark, improvement loop, and
draft-redline sidecar. Package assurance is the first review lens.
Manufacturability, engineering consistency, senior mechanical design, quality
and inspection, and code or standards review are later separately gated
lenses. A lens label does not establish competence or independent assurance.

No model call, PDF or CAD parser, external artifact ingestion, evaluator rule,
public upload, client-data use, automatic drawing change, or release authority
is added by P6.0. `AIS-003` therefore remains `blocked_not_authorized`.

## 6. Residual Impact Decision

Current internal development use is acceptable only with the recorded controls
and human authority. External release is not acceptable while `AIR-003` and the
blocked D-124 qualified-human and real-world gate remain open.

The assessment is reviewed after any material system, provider, data,
deployment, affected-party, incident, or regulatory change and before every
release candidate.
