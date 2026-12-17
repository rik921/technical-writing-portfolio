---
title: REST API Developer Guide
project: api
description: Integrate a file upload using signed URLs, idempotent requests, and upload status checks.
---

# REST API Developer Guide

## Upload a file with the CloudVault API

CloudVault is a fictional file storage service. This independent writing sample defines a complete, illustrative upload contract. The `.example` hosts, credentials, and responses demonstrate the integration without connecting to a live service.

| Step | Request | Success |
| --- | --- | --- |
| 1. Start a session | `POST /v1/workspaces/{workspaceId}/uploads` | `201 Created` with a signed upload URL and session ID |
| 2. Send the file | `PUT {uploadUrl}` | `204 No Content` |
| 3. Verify receipt | `GET /v1/workspaces/{workspaceId}/uploads/{uploadId}` | `200 OK` with status `uploaded` and a file ID |

[Download the OpenAPI 3.0 description](openapi.yml)

## Before you begin

For an implementation of this contract, you need a workspace ID and a bearer token with access to create and read upload sessions in that workspace. The examples use a POSIX shell, cURL, and a text file. The file must be between 1 byte and 100 MiB (104,857,600 bytes).

Load your token into the `CLOUDVAULT_TOKEN` environment variable using your secret manager. Send it only to the API host. The upload host uses the signed URL as its credential.

## Quickstart

### 1. Create an upload session
{: #create-an-upload-session }

Create a 13-byte test file and reserve an upload session for it. Use a fresh idempotency key for each logical upload. The sample key illustrates the format.

```bash
printf 'Hello world!\n' > sample.txt
API_BASE='https://api.cloudvault.example/v1'
WORKSPACE_ID='ws_123'
IDEMPOTENCY_KEY='13b17312-fa54-4e53-a321-ef8f06ddd9e2'

curl --silent --show-error --fail-with-body \
  --request POST "${API_BASE}/workspaces/${WORKSPACE_ID}/uploads" \
  --header "Authorization: Bearer ${CLOUDVAULT_TOKEN}" \
  --header "Idempotency-Key: ${IDEMPOTENCY_KEY}" \
  --header 'Content-Type: application/json' \
  --data-binary '{"fileName":"sample.txt","sizeBytes":13}'
```

Example `201 Created` response body:

```json
{
  "id": "upl_9g3",
  "status": "pending",
  "uploadUrl": "https://uploads.cloudvault.example/u/upl_9g3?signature=example",
  "expiresAt": "2030-01-01T12:15:00Z"
}
```

Save `id` for the status request. Use the entire `uploadUrl`, including its query string, before `expiresAt`. Keep the URL out of application logs and support tickets.

### 2. Send the file bytes

Set `UPLOAD_URL` to the URL returned by step 1. The example URL below is illustrative. Send the file directly as binary data. The receiving service checks that the byte count matches the session.

```bash
UPLOAD_URL='https://uploads.cloudvault.example/u/upl_9g3?signature=example'

curl --silent --show-error --fail-with-body \
  --request PUT "${UPLOAD_URL}" \
  --header 'Content-Type: application/octet-stream' \
  --data-binary '@sample.txt' \
  --write-out '\nHTTP %{http_code}\n'
```

A successful request returns `204 No Content`. The body is empty. cURL prints `HTTP 204` because the example uses `--write-out`. For an existing file, use its actual byte count when creating the session and send that same file unchanged.

### 3. Verify receipt

Set `UPLOAD_ID` to the session ID returned by step 1. Use the bearer token again because this request goes to the API host.

```bash
UPLOAD_ID='upl_9g3'

curl --silent --show-error --fail-with-body \
  --header "Authorization: Bearer ${CLOUDVAULT_TOKEN}" \
  "${API_BASE}/workspaces/${WORKSPACE_ID}/uploads/${UPLOAD_ID}"
```

Example `200 OK` response body:

```json
{
  "id": "upl_9g3",
  "status": "uploaded",
  "fileId": "fil_7a2",
  "expiresAt": "2030-01-01T12:15:00Z"
}
```

Store `fileId` as the reference to the completed file. The upload ID identifies the session.

## Endpoint reference

### Create a session

`POST /v1/workspaces/{workspaceId}/uploads`

| Input | Location | Required | Description |
| --- | --- | --- | --- |
| `workspaceId` | Path | Yes | ID of the workspace receiving the file. |
| `Authorization` | Header | Yes | `Bearer <token>`. |
| `Idempotency-Key` | Header | Yes | A client-generated key, 1–128 characters, scoped to the workspace and retained for 24 hours. |
| `fileName` | JSON body | Yes | Display name, 1–255 characters. Supply a filename without directory components. |
| `sizeBytes` | JSON body | Yes | Integer byte count from 1 through 104,857,600. |

The response includes a session ID, a signed upload URL, and its expiration timestamp in UTC. Repeating the request with the same key and the same body during the retention window returns the original `201` response, including its original expiration. Reusing that key with different input returns `409 Conflict`.

### Upload the bytes

`PUT {uploadUrl}`

Send `Content-Type: application/octet-stream` and the raw file bytes. The signed URL authorizes only this upload session. The upload endpoint returns `204` on success. If the session already contains the file, check its status and use the resulting file ID.

### Read session status

`GET /v1/workspaces/{workspaceId}/uploads/{uploadId}`

| Status | Meaning | Next step |
| --- | --- | --- |
| `pending` | The service has not confirmed receipt. | Send the file if the signed URL is still valid. |
| `uploaded` | The service received the file. The response includes `fileId`. | Save the file ID and stop retrying. |
| `expired` | The signed URL expired before the upload completed. | Create a new session with a fresh idempotency key. |

## Interpret errors

Error bodies contain a machine-readable `code`, a human-readable `message`, and a `requestId` for support. Use the code to select the recovery action.

```json
{
  "code": "SIZE_MISMATCH",
  "message": "The uploaded byte count differs from the session size.",
  "requestId": "req_4k9"
}
```

| HTTP status | Example code | What to do |
| --- | --- | --- |
| `400 Bad Request` | `INVALID_REQUEST` | Check the request body, filename, byte count, and idempotency key. |
| `400 Bad Request` | `SIZE_MISMATCH` | Send bytes matching the original size, or start a new session for the changed file. |
| `401 Unauthorized` | `UNAUTHENTICATED` | Refresh or replace the API bearer token. |
| `403 Forbidden` | `FORBIDDEN` | Verify workspace permissions. |
| `403 Forbidden` | `UPLOAD_URL_INVALID` | Verify the complete signed URL. If the session expired, start a new one. |
| `404 Not Found` | `NOT_FOUND` | Confirm the workspace and session IDs. |
| `409 Conflict` | `IDEMPOTENCY_CONFLICT` | Reuse the original body for a retry. Use a new key for a different upload. |
| `409 Conflict` | `ALREADY_UPLOADED` | Read the session status and store its `fileId`. |
| `415 Unsupported Media Type` | `UNSUPPORTED_MEDIA_TYPE` | Send the file as `application/octet-stream`. |
| `429 Too Many Requests` | `RATE_LIMITED` | Wait the number of seconds in `Retry-After` before retrying. |
| `503 Service Unavailable` | `UNAVAILABLE` | Retry within a bounded backoff window using the rules below. |

### Recover after a timeout

- **Session creation timed out.** Retry with the original body and idempotency key while the key is still retained.
- **File transfer timed out.** Read the session status before retrying. If it is `uploaded`, keep the returned file ID. If it is `pending` and the URL is valid, retry the PUT with the same file. If it is `expired`, start a new session.
- **A status request failed temporarily.** Retry with exponential backoff and a limit on attempts. If the service returns `Retry-After`, respect that delay.

For a support escalation, provide the request ID, session ID, HTTP status, timestamp, and operation. Keep tokens and signed URLs private.

[CloudVault upload troubleshooting](../troubleshooting/cloudvault.html#file-upload-fails)
