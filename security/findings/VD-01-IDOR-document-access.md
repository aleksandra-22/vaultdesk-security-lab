# VD-01 — Insecure Direct Object Reference (IDOR)

## Overview

- **Category:** Broken Access Control
- **Vulnerability:** Insecure Direct Object Reference (IDOR)
- **CWE:** CWE-639 — Authorization Bypass Through User-Controlled Key
- **OWASP:** A01:2021 — Broken Access Control
- **Severity:** Medium (provisional)
- **Status:** Confirmed

## Affected Functionality

Document detail page.

**Endpoint:** `GET /documents/{document_id}/`

## Description

The document detail endpoint does not properly enforce authorization when retrieving documents.

An authenticated user can manipulate the document ID in the URL to access documents belonging to other users, without owning them or having been granted access through the document-sharing functionality.

The application verifies that the requested document exists but does not verify whether the requesting user is authorized to access it.

## Preconditions

- The attacker has a valid VaultDesk account.
- Another user has uploaded a document.
- The attacker knows or obtains the document ID.

## Steps to Reproduce

1. Log in to VaultDesk using User A's account.
2. Upload a document.
3. Obtain the document ID from its URL.
4. Log out and authenticate as User B.
5. Navigate to the document detail URL using User A's document ID.
6. Observe the application's response.

## Expected Result

The application should deny access to documents unless the authenticated user owns the document or has been explicitly granted access.

## Actual Result

User B successfully accessed User A's document by manipulating the document ID in the URL.

## Root Cause

The document retrieval query does not include ownership or sharing-permission restrictions.

As a result, document access is determined solely by the supplied document ID rather than the authenticated user's authorization.

## Security Impact

An authenticated attacker may access document information belonging to other users without authorization.

Depending on the information stored in the documents, this could result in unauthorized disclosure of sensitive or confidential information.

## Recommended Remediation

- Enforce server-side authorization checks when retrieving documents.
- Restrict access to documents owned by the authenticated user or explicitly shared with them.
- Apply authorization checks consistently across all endpoints that access document resources.
- Return an appropriate error response when access is denied.

## Evidence

- HTTP request and response: To be attached.
- Screenshots: To be attached where relevant.
- Reproduction details: Confirmed using two separate user accounts.

## Retest

Pending remediation and verification in the secure implementation.
