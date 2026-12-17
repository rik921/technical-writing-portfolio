---
title: Knowledge Base Articles
project: troubleshooting
description: Diagnose file request access, upload, destination, and notification issues in a SaaS workspace.
---

# Knowledge Base Articles

## Troubleshoot file requests

Start with the symptom you can observe. These independent support samples use an illustrative SaaS file intake workspace and example folders.

| Symptom | First check |
| --- | --- |
| The client cannot open the request | [Check access and expiration](#request-link-does-not-open) |
| The client can open the request but cannot submit a folder or file | [Check the upload](#file-upload-fails) |
| The client says they uploaded, but the file is missing | [Check the destination](#uploaded-file-is-missing) |
| The file arrived, but no email notification did | [Check notification settings](#upload-notification-did-not-arrive) |

### Request link does not open

**Symptom.** The client sees a sign-in prompt they weren’t expecting, or an older link no longer opens.

1. Ask which message the client opened and whether they see a sign-in prompt or an error. Ask for the visible message without the full request URL.
2. For a request emailed through the workspace, check **Sent requests** to confirm the subject and recipient. Review whether the request required sign-in and whether the access window has passed.
3. If the request expired, send a fresh request for the same destination. If sign-in is required, have the client use the intended account.
4. Ask the client to open the latest request and confirm that they reach the upload screen.

### File upload fails

**Symptom.** The request opens, but the client cannot select a folder or the upload stops before completing.

1. If the client tried to select a folder, have them compress it into a ZIP file and upload the ZIP itself. Request links accept files. If they opened an archive in Windows Explorer and tried to drag out its contents, have them extract those files locally first.
2. If an individual file fails, compare its size with the receiving workspace’s plan limit. The limit can vary by plan. Ask the workspace administrator to confirm it if you cannot see the limit.
3. Ask the client to retry with a smaller permitted file, when appropriate. If that succeeds, check the size of the original file before retrying it.
4. Confirm success by checking for the intended file in the request destination.

### Uploaded file is missing

**Symptom.** The client reports completing an upload, but the requester cannot find the file in the expected folder.

1. Compare the message the client used with the request for this submission. A client may have multiple requests open.
2. Check the folder selected at request creation. If the default was used, check the requester’s personal inbox.
3. If the upload was from an older request, check the retention policy for the personal inbox. Your account policy may affect whether the file is still available there.
4. If you find the file, confirm its name and size with the client. If it remains missing, capture the submission time, time zone, filename, and destination for support.

### Upload notification did not arrive

**Symptom.** The file exists in the workspace, but the requester received no upload notification.

1. Confirm the uploaded file is in the request destination. Record the filename and upload time.
2. Check whether **Notify me when files are uploaded** was enabled when the request was created. A copy of the initial request email serves a different purpose.
3. Use **Sent requests** to confirm the request itself. Upload notifications do not appear there.
4. If notifications were enabled and the email is still missing, check spam or quarantine before escalating.

### What to include when escalating

Provide the request subject, approximate upload time and time zone, browser version, file size, destination folder, and the exact error wording. Remove request URLs, credentials, and client documents from screenshots or notes.

### Related samples

- [Set up a file request](../product/)
- [CloudVault invitation troubleshooting](cloudvault.html#invitation-email-does-not-arrive){: #invitation-email-does-not-arrive }
