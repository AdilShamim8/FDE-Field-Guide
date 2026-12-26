# Requirements document template

Turns an agreed problem statement into requirements a reviewer can check. Each
requirement is a numbered, testable statement with one verification method. Anything
untestable is a goal, not a requirement, and is labeled as one.

## Header

- Customer, unit, and sponsoring stakeholder:
- Problem statement reference (link or date):
- Author, date, and version:

## Goals (not requirements - outcomes the customer wants)

- Goal 1 (measured how, by whom):
- Goal 2:

## Requirements

Number every requirement. Format: the system shall + observable behavior + under
stated conditions.

- R1. The system shall + :
  - Verification method (test, inspection, demonstration):
  - Source (interview date, document, or regulation):
  - Acceptance owner:
- R2. The system shall + :
  - Verification method:
  - Source:
  - Acceptance owner:

## Non-functional requirements

- Performance (metric, target, and how it will be measured):
- Security and access (who may do what, enforced where):
- Data (what is stored, where it goes, retention, deletion):
- Compliance constraints (regulation named by the customer, verified how):
- Operability (who runs it, on-call expectations, upgrade window):

## Open questions and assumptions

- A1. Assumption + the question that will confirm or kill it:
- Q1. Open question + owner + date needed:

## Evidence note

Requirements inherit the evidence tier of their sources. A requirement sourced from an
interview is a recorded stakeholder request; a requirement sourced from a regulation
names the regulation and the clause. Requirements contain no ROI projections.
