# AI Governance Policy

## 1. Purpose and Scope

This AI application is a customer support chatbot.
Its purpose is to answer general customer questions
and provide useful information.

The chatbot must not make important decisions
without human supervision.

## 2. Data Protection

Personal information must be protected before
being sent to the AI model.

The privacy.py module detects and replaces
email addresses and phone numbers with
[EMAIL] and [PHONE].

API keys and passwords must not be stored
in the audit log or GitHub repository.

## 3. Human Oversight

Requests related to financial decisions, loans,
investments, medical diagnoses, legal decisions
and employee termination require human review.

Such requests receive the PENDING_REVIEW status
and must not receive a final AI decision.

## 4. Transparency

Users must be informed that they are interacting
with an AI chatbot.

AI-generated responses may contain errors
and should not be considered professional advice.

## 5. Audit Logging

The application records the following events:

- User request received
- PII masking triggered
- Human review requested
- AI response generated
- Governance control triggered

Each event contains a timestamp and event type.
Sensitive information must not be logged.

## 6. Incident Reporting

Security and governance incidents should be
reported to the project administrator.

The administrator should investigate the incident,
review audit logs and implement corrective actions.

## 7. Automated Governance Checks

GitHub Actions must verify that governance
documents exist and all governance tests pass.

Failed tests must cause the CI pipeline to fail.
