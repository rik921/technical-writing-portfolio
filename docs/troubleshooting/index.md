---
title: Knowledge Base Articles
project: troubleshooting
description: Diagnose ShareFile file request access, upload, destination, and notification issues.
---

# Knowledge Base Articles

## Troubleshoot ShareFile file requests

These independent support samples use documented ShareFile web app behavior. Start with the symptom you can observe. The examples use generic folders and contain no customer data.

| Symptom | First check |
| --- | --- |
| The client cannot open the request | [Check access and expiration](#request-link-does-not-open) |
| The client can open the request but cannot submit a folder or file | [Check the upload](#file-upload-fails) |
| The client says they uploaded, but the file is missing | [Check the destination](#uploaded-file-is-missing) |
| The file arrived, but no email notification did | [Check notification settings](#upload-notification-did-not-arrive) |

### Request link does not open

**Symptom.** The client sees a sign-in prompt they weren’t expecting, or an older link no longer opens.

1. Ask which message the client opened and whether they see a sign-in prompt or an error. Ask for the visible message without the full request URL.
2. For a request emailed through ShareFile, check **Inbox > Sent** to confirm the subject and recipient. Review whether the request required sign-in and whether the access window has passed.
3. If the request expired, send a fresh request for the same destination. If sign-in is required, have the client use the intended account.
4. Ask the client to open the latest request and confirm that they reach the upload screen.

[ShareFile request access and expiration settings](https://docs.sharefile.com/en-us/sharefile/sharefile-app/sharefile-web/request-files)

### File upload fails

**Symptom.** The request opens, but the client cannot select a folder or the upload stops before completing.

1. If the client tried to select a folder, have them compress it into a ZIP file and upload the ZIP itself. Request links accept files. If they opened an archive in Windows Explorer and tried to drag out its contents, have them extract those files locally first.
2. If an individual file fails, compare its size with the receiving account’s documented plan limit. ShareFile lists a 10 GB upload limit for Virtual Data Room plans and a 100 GB limit for other plans.
3. Ask the client to retry with a smaller permitted file, when appropriate. If that succeeds, check the size of the original file before retrying it.
4. Confirm success by checking for the intended file in the request destination.

[ShareFile upload limits and file handling](https://docs.sharefile.com/en-us/sharefile/sharefile-app/sharefile-web/upload)

### Uploaded file is missing

**Symptom.** The client reports completing an upload, but the requester cannot find the file in the expected folder.

1. Compare the message the client used with the request for this submission. A client may have multiple requests open.
2. Check the folder selected at request creation. If the default was used, check **Folders > File Box**.
3. If the upload was from an older request, check the retention policy displayed in File Box. Your account policy may affect whether the file is still available there.
4. If you find the file, confirm its name and size with the client. If it remains missing, capture the submission time, time zone, filename, and destination for support.

[ShareFile File Box locations and retention](https://docs.sharefile.com/en-us/sharefile/manage_folders/file-box)

### Upload notification did not arrive

**Symptom.** The file exists in ShareFile, but the requester received no upload notification.

1. Confirm the uploaded file is in the request destination. Record the filename and upload time.
2. Check whether **Notify me when files are uploaded** was enabled when the request was created. A copy of the initial request email serves a different purpose.
3. If you checked **Inbox > Sent**, use that view to confirm the request itself. Upload notifications do not appear there.
4. If notifications were enabled and the email is still missing, check spam or quarantine before escalating.

[ShareFile Sent Messages reference](https://docs.sharefile.com/en-us/sharefile/sharefile-app/sharefile-web/managing-inbox-and-sent-messages)

### What to include when escalating

Provide the request subject, approximate upload time and time zone, browser version, file size, destination folder, and the exact error wording. Remove request URLs, credentials, and client documents from screenshots or notes.

### Related samples

- [Set up a ShareFile file request](../product/)
- [CloudVault invitation troubleshooting](cloudvault.html#invitation-email-does-not-arrive){: #invitation-email-does-not-arrive }
