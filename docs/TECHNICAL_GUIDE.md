# MedSentra — Technical Guide

## 1. Technical Overview

MedSentra is planned as an AI-powered application that combines conventional software engineering with AI-based information processing and investigation support.

The system will handle adverse event reports, extract and organize relevant information, retrieve external medical evidence, and assist professionals in examining potential drug safety concerns.

The architecture will separate application workflows, data management, AI capabilities, and external integrations so that each part can be developed, tested, and maintained independently.

## 2. High-Level Architecture

The system is expected to contain the following major components:

### Application Layer
Responsible for user-facing functionality and application workflows.

- Exposes APIs and handles incoming requests.
- Manages users, permissions, and investigation records.
- Coordinates business workflows.
- Controls access to system functionality.

### Data Management Layer
Responsible for storing and retrieving application information.

- Stores adverse event reports and structured case information.
- Maintains investigation records and review history.
- Stores references to external evidence and retrieved information.
- Preserves original information and its processing history.

### AI Processing Layer
Responsible for AI-assisted information processing.

- Extracts relevant information from submitted reports.
- Assists with medical terminology normalization.
- Processes and organizes retrieved medical information.
- Supports investigation and evidence analysis.
- Generates structured investigation summaries.

### Retrieval and Knowledge Layer
Responsible for finding relevant information from external and internal knowledge sources.

- Retrieves drug-related information.
- Searches medical literature and safety communications.
- Supports evidence retrieval using appropriate search techniques.
- Maintains references to the sources used in investigations.

### Integration Layer
Connects MedSentra with external systems and information providers.

Potential integrations include medical literature services, drug information databases, safety information sources, and other relevant APIs.

The availability, licensing, access conditions, and suitability of each source must be evaluated before integration.

## 3. End-to-End Data Flow

A typical investigation is expected to follow this process:

1. **Report Submission:** A user submits an adverse event report.
2. **Information Extraction:** The AI processing layer identifies relevant case information.
3. **Validation and Review:** Extracted information is presented for professional review and correction.
4. **Terminology Normalization:** Relevant medical terms are mapped to standardized representations where possible.
5. **Information Retrieval:** The system retrieves relevant drug information and medical evidence.
6. **Investigation:** Available case information and evidence are organized for individual or cross-report investigation.
7. **Professional Review:** Qualified professionals examine findings, evidence, and limitations.
8. **Report Generation:** The system prepares a structured investigation report.

Throughout this process, original information, extracted information, normalized information, retrieved evidence, and professional assessments must remain distinguishable.

## 4. AI and Agentic Architecture

MedSentra may use multiple specialized AI capabilities to support different investigation tasks.

Potential responsibilities include:

- Report information extraction.
- Medical terminology assistance.
- Drug information retrieval.
- Medical evidence discovery.
- Evidence summarization.
- Investigation support.
- Investigation report preparation.

An agentic architecture may coordinate these capabilities when a workflow requires multiple reasoning or tool-using steps.

However, not every task needs an autonomous agent. Simple and predictable operations should use conventional application logic or deterministic processing.

### RAG — Retrieval-Augmented Generation

RAG may be used when an AI component needs to answer questions using retrieved medical documents or drug information.

A typical RAG workflow would involve:

1. Retrieving relevant information from approved sources.
2. Selecting useful passages or documents.
3. Supplying the retrieved context to an AI model.
4. Generating a response grounded in the available information.
5. Preserving references to the supporting sources.

Retrieval quality and factual consistency must be evaluated before relying on generated outputs.

### MCP — Model Context Protocol

MCP may provide a standardized way for AI components to access external tools and information services.

Potential uses include accessing approved drug information sources, literature search services, or other investigation tools.

MCP will be considered where it provides a practical integration benefit. It should not be introduced merely to make the architecture more complex.

## 5. Deterministic Logic and AI Responsibilities

Not every part of MedSentra should depend on an AI model.

**Deterministic application logic** should handle tasks such as:

- User authentication and authorization.
- Data validation.
- Required-field checks.
- Investigation workflow rules.
- Record management.
- Permission enforcement.
- Audit logging.

**AI-based processing** may assist with:

- Extracting information from unstructured reports.
- Understanding medical terminology.
- Finding relevant evidence.
- Summarizing documents.
- Identifying potential patterns.
- Preparing investigation findings.

AI-generated results must not bypass application validation, access controls, or professional review.

## 6. Model Selection and Evaluation

Model selection will be based on experiments rather than assumptions or popularity.

Candidate models will be evaluated against representative tasks and datasets.

Evaluation will consider:

- Accuracy and task-specific quality.
- Medical terminology handling.
- Factual consistency and unsupported claims.
- Ability to use retrieved evidence correctly.
- Latency and resource requirements.
- Operational cost.
- Licensing and deployment restrictions.
- Privacy and data-handling requirements.

Different tasks may require different models. A single model will not automatically be assumed to be the best choice for the entire platform.

Model choices and evaluation results will be documented before finalizing the implementation.

## 7. Security, Privacy, and Traceability

Pharmaceutical safety information requires careful handling.

The architecture should support:

- Role-based access control.
- Secure handling of credentials and configuration.
- Protection of sensitive information.
- Appropriate data access restrictions.
- Audit trails for important user and system activities.
- Traceability of extracted and retrieved information.
- Separation of automated findings from professional assessments.

Development and testing should use synthetic or appropriately de-identified data rather than real patient information unless an authorized, compliant environment has been established.

## 8. Human Review and Safety Controls

MedSentra is an investigative support system.

It must not independently establish drug-event causality, make clinical diagnosis or treatment decisions, or autonomously submit regulatory safety reports.

Important controls include:

- Professional review of extracted information.
- Source references for evidence-based findings.
- Visibility into missing or conflicting information.
- Clear representation of uncertainty.
- Review of AI-generated findings.
- Recording of professional assessments.

The system should make it possible to understand how an investigation finding was produced and what information supports it.

## 9. Testing and Evaluation

Testing will cover both conventional software functionality and AI-specific behaviour.

### Software Testing
- Unit testing for individual components.
- Integration testing for communication between components.
- API testing.
- End-to-end testing of investigation workflows.
- Security and permission testing.

### AI Evaluation
- Extraction accuracy.
- Medical terminology mapping quality.
- Retrieval relevance and source accuracy.
- Factual consistency of generated responses.
- Source grounding and unsupported-claim detection.
- Handling of incomplete, ambiguous, and conflicting information.

AI evaluation datasets and acceptance criteria should be established before considering a capability ready for use.

## 10. Architecture Decisions Still to Be Evaluated

The following decisions will be finalized through requirements analysis, data feasibility checks, and experiments:

- Application and backend architecture.
- Database and storage technologies.
- LLM and embedding model selection.
- Agent orchestration approach.
- RAG implementation strategy.
- Vector search and retrieval technology.
- External data providers and integration methods.
- Deployment infrastructure.
- Monitoring and operational requirements.

The goal is to select technologies that solve the actual product requirements rather than introducing tools without a clear purpose.