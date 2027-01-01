# MedSentra

**An AI-powered pharmaceutical safety investigation platform.**

MedSentra is designed to help pharmacovigilance professionals investigate adverse drug events, examine medical evidence, and identify potential drug safety concerns.

## The Problem

Pharmaceutical safety investigations involve information scattered across adverse event reports, drug references, medical literature, and safety communications.

Investigators often need to manually:
- Extract relevant information from adverse event reports.
- Research suspected medications and reported adverse events.
- Find and examine supporting medical literature.
- Compare information across multiple reports.
- Document investigation findings and their supporting evidence.

This process can be time-consuming and makes it difficult to maintain consistent investigation records and traceability.

## What MedSentra Does

MedSentra aims to bring these activities into one investigation workflow.

1. **Report Management** — Collect and organize adverse event reports.
2. **Information Extraction** — Identify relevant patient, medication, and adverse event information.
3. **Medical Terminology** — Standardize medical terms while preserving original information.
4. **Drug Research** — Retrieve relevant drug information from external sources.
5. **Evidence Discovery** — Find medical literature and safety information relevant to an investigation.
6. **Safety Investigation** — Examine individual cases and potential patterns across multiple reports.
7. **Professional Review** — Allow qualified professionals to examine findings and record assessments.
8. **Investigation Reporting** — Prepare structured reports with supporting evidence and limitations.

## How It Works

At a high level, an investigation follows this workflow:

**Report Submission → Information Extraction → Information Review → Drug and Evidence Research → Safety Investigation → Professional Review → Investigation Report**

The workflow is intended to help investigators organize information and examine potential safety concerns without replacing professional judgment.

## Who Is It For?

- Pharmacovigilance Officers
- Medical Reviewers
- Drug Safety Analysts
- System Administrators

## Important Safety Boundaries

MedSentra is an investigative support platform, not an autonomous medical decision-making system.

It does not:
- Independently establish drug-event causality.
- Make clinical diagnosis or treatment decisions.
- Autonomously submit regulatory safety reports.

Professional judgments remain the responsibility of qualified individuals.

## Project Scope

The initial version focuses on the core pharmaceutical safety investigation workflow, including report processing, evidence discovery, investigation support, professional review, and reporting.

Large-scale surveillance, complete enterprise integrations, and autonomous regulatory workflows are outside the initial scope.

## Technology

Technology and model choices will be selected and evaluated against the project's functional, data, security, and performance requirements. The technical architecture and implementation details will be documented separately.

## Project Status

MedSentra is under active development. Features described above represent the intended system capabilities; implementation and validation will be completed incrementally.

## Documentation

- [Product Guide](docs/PRODUCT_GUIDE.md)
- [Technical Guide](docs/TECHNICAL_GUIDE.md)
- [Development Guide](docs/DEVELOPMENT_GUIDE.md)