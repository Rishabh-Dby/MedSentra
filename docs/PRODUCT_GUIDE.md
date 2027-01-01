# MedSentra — Product Guide

## 1. Overview

MedSentra is an AI-powered pharmaceutical safety investigation platform designed to assist pharmacovigilance professionals in investigating adverse drug events and potential drug safety concerns.

It provides a structured environment to process adverse event reports, retrieve relevant medical information, examine evidence, investigate potential safety patterns, and prepare investigation reports.

The platform is intended to improve the efficiency, consistency, and traceability of pharmaceutical safety investigations.

## 2. The Users

### Pharmacovigilance Officer
- Submits and manages adverse event reports.
- Reviews extracted case information.
- Investigates individual adverse event cases.
- Examines drug information and supporting evidence.
- Prepares investigation reports.

### Medical Reviewer
- Reviews investigation findings.
- Examines supporting and conflicting medical evidence.
- Identifies unsupported conclusions and investigation limitations.
- Records professional medical assessments.

### Drug Safety Analyst
- Examines information across multiple adverse event reports.
- Investigates recurring patterns and potential safety signals.
- Reviews analytical findings and their supporting information.

### System Administrator
- Manages user accounts and permissions.
- Maintains supported system configuration.
- Oversees administrative operations.

## 3. Core Product Workflows

### 3.1 Adverse Event Report Processing

A user submits an adverse event report to MedSentra.

The system:
1. Registers the submitted report.
2. Preserves its original content.
3. Extracts relevant patient, medication, adverse event, and other available information.
4. Organizes extracted information into structured fields.
5. Identifies missing, uncertain, or potentially inconsistent information.

The Pharmacovigilance Officer reviews the extracted information and corrects it where necessary.

### 3.2 Medical Terminology Normalization

Reported medical terms may use different names, expressions, or abbreviations.

MedSentra aims to:
1. Identify relevant medical terms.
2. Find potential standardized equivalents.
3. Associate supported terms with standardized representations.
4. Preserve the original reported terminology.
5. Identify ambiguous or unresolved mappings for review.

### 3.3 Drug Information Investigation

Investigators need reliable information about suspected medications.

MedSentra aims to retrieve relevant drug information, preserve source references, organize the retrieved information, and identify incomplete or conflicting details.

Retrieved information must remain distinguishable from information originally supplied in the adverse event report.

### 3.4 Medical Evidence Discovery

Investigators may need scientific publications, medical literature, safety communications, and other relevant documents.

The system helps discover and organize this information.

Investigators can:
- Examine publication details and source references.
- Review relevant excerpts or available content.
- Identify supporting and conflicting evidence.
- Record the relevance of evidence to an investigation.
- Identify unavailable or incomplete sources.

A retrieved document is not automatically considered reliable or relevant merely because it matches a search query.

### 3.5 Individual Safety Investigation

An individual investigation focuses on a particular adverse event report.

The investigator examines:
- Patient and case information.
- Suspected medications.
- Reported adverse events.
- Relevant drug information.
- Supporting and conflicting medical evidence.
- Missing information and investigation limitations.

The system organizes the available information and helps the investigator document findings.

### 3.6 Cross-Report Safety Investigation

A Drug Safety Analyst can examine multiple adverse event reports to identify recurring patterns or potential safety signals.

The investigation may examine:
- Repeated adverse events.
- Commonly reported medications.
- Similar patient or case characteristics.
- Patterns across different reports.
- Supporting and conflicting evidence.

Observed reporting patterns must not automatically be interpreted as incidence, prevalence, or proof of causality. Spontaneous reporting datasets have limitations such as under-reporting, duplicate reports, and reporting bias.

Potential safety signals require further professional assessment.

### 3.7 Professional Review

Medical reviewers examine investigation findings and supporting evidence.

They can:
- Review the information used to generate findings.
- Examine source references.
- Identify unsupported interpretations.
- Record uncertainties and limitations.
- Accept, reject, or request further investigation of findings.
- Record professional medical assessments.

Automated findings and professional assessments must remain distinguishable.

### 3.8 Investigation Reporting

MedSentra aims to generate structured investigation reports containing relevant:
- Case information.
- Suspected medications and adverse events.
- Drug information.
- Medical evidence.
- Investigation findings.
- Professional assessments.
- Limitations and unresolved questions.

Generated reports must preserve traceability to the information used during the investigation and remain subject to the applicable review process.

## 4. Important Product Principles

### Preserve Original Information
Original submitted reports must not be silently overwritten by extracted, corrected, or normalized information.

### Maintain Traceability
Investigators should be able to identify where important information and findings originated.

### Represent Uncertainty
Missing, conflicting, incomplete, and uncertain information must not be presented as confirmed facts.

### Separate Automated and Professional Findings
The system must clearly distinguish automated processing results from observations and assessments recorded by professionals.

### Keep Professionals in Control
MedSentra supports investigation and evidence examination. It does not replace qualified professional judgment.

## 5. Scope

### Included in the Initial MVP

- Adverse event report management.
- Structured case information extraction.
- Medical terminology normalization.
- User review and correction of extracted information.
- Drug information retrieval.
- Medical evidence discovery.
- Individual safety investigation.
- Cross-report pattern investigation.
- Investigation finding review.
- Professional medical assessment.
- Investigation report generation.
- User and permission management.
- System configuration.

### Outside the Initial MVP

- Autonomous clinical diagnosis or treatment recommendations.
- Autonomous establishment of drug-event causality.
- Autonomous regulatory report submission.
- Complete integration with enterprise pharmacovigilance platforms.
- Large-scale, real-time global safety surveillance.
- Unrestricted multilingual report processing.

## 6. Important Limitations

- External information sources may be incomplete, outdated, inaccessible, or conflicting.
- Extracted information may contain errors and requires appropriate review.
- Medical terminology mappings may be ambiguous.
- Evidence retrieval does not guarantee scientific reliability.
- Cross-report patterns do not independently establish causality or population-level risk.
- AI-generated outputs may contain unsupported or incorrect information.

These limitations must be visible to users where they affect an investigation.