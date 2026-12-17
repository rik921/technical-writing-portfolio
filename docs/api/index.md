---
title: REST API Developer Guide
project: api
---

# REST API Developer Guide

Create an upload session with the fictional CloudVault REST API. This independent portfolio sample uses illustrative requests and responses. The example host is reserved for documentation.

## Before you begin

You need a workspace ID and a bearer token with permission to create upload sessions in that workspace. Set `CLOUDVAULT_TOKEN` in your shell before running an adapted request against a real service.

## Create an upload session

`POST /v1/workspaces/{workspaceId}/uploads`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `workspaceId` | string | Yes | Workspace ID in the URL path. |
| `fileName` | string | Yes | Name to show in the workspace. |
| `sizeBytes` | integer | Yes | File size in bytes, from 1 through 104857600. |

```bash
curl --request POST 'https://api.cloudvault.example/v1/workspaces/ws_123/uploads' \
  --header "Authorization: Bearer ${CLOUDVAULT_TOKEN}" \
  --header 'Content-Type: application/json' \
  --data '{"fileName":"release-notes.pdf","sizeBytes":24576}'
```

A successful request returns `201 Created`. The response contains a session ID, the URL for uploading the file, and the time that URL expires.

```json
{
  "id": "upl_9g3",
  "status": "pending",
  "uploadUrl": "https://uploads.cloudvault.example/u/upl_9g3",
  "expiresAt": "2026-12-17T10:15:00Z"
}
```

Send the raw file bytes to `uploadUrl` with `PUT` before `expiresAt`. Omit the API bearer token on this request. A `204 No Content` response confirms that the file was received.

## Interpret errors

| Status | Meaning | What to do |
| --- | --- | --- |
| `400 Bad Request` | The payload is missing a required field or uses an invalid value. | Check the file name and size. |
| `401 Unauthorized` | The bearer token is missing, invalid, or expired. | Supply a valid token. |
| `403 Forbidden` | The token lacks permission to create an upload session. | Ask a workspace admin to verify your access. |
| `404 Not Found` | The workspace ID did not resolve. | Check the ID before retrying. |
| `429 Too Many Requests` | The service rate-limited the request. | Wait for the interval in the `Retry-After` response header. |

- [Read the OpenAPI description](openapi.yml)
- [Troubleshoot a CloudVault upload](../troubleshooting/cloudvault.html#file-upload-fails)
