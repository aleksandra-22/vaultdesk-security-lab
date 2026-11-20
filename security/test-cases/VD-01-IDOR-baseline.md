
# VD-01 — IDOR: Document Access

## Objective
Determine whether an authenticated user can access another user's document by manipulating the document ID.

## Test Setup
- User A: Document owner
- User B: Unauthorized user
- Endpoint: GET /documents/{document_id}/

## Test Steps
1. Log in as User A.
2. Upload a document.
3. Record its document ID.
4. Log in as User B.
5. Navigate to User A's document URL.

## Expected Result
The application denies access and returns HTTP 404.

## Actual Result
User B successfully accessed User A's document by navigating directly to its URL and manipulating the document ID. The endpoint returned HTTP 200 and displayed the document information despite User B not having been granted access.

## Initial Assessment
The document-detail endpoint does not properly enforce authorization. An authenticated user can access another user's document by supplying its document ID, without owning the document or having been granted access through the sharing functionality.

The vulnerability was successfully reproduced using two separate user accounts.

## Status
Vulnerability confirmed. Test failed.
