---
title: CloudVault Knowledge Base Articles
project: troubleshooting
---

# CloudVault Knowledge Base Articles

These articles use CloudVault, a fictional SaaS product, to demonstrate symptom-based troubleshooting.

## File upload fails

**Symptom:** The file never appears under **Files**, or CloudVault displays an upload error.

1. In **Members**, check that your workspace role is **Contributor** or **Admin**. Ask an admin for access if you have the **Viewer** role.
2. Check that the file is at most 100 MiB.
3. If you upload through the API, check the [HTTP status and suggested action](../api/#interpret-errors). If the upload session expired, create another session and retry.
4. Reopen **Files** and confirm that the file appears and can be downloaded.

If the issue persists, send support the workspace ID, the time of the attempt, the error message, and the file size. Omit tokens and signed upload URLs.

## Invitation email does not arrive

**Symptom:** An admin sent an invitation, but the recipient cannot find it.

1. In **Members**, verify the email address and invitation status.
2. If the status is **Active**, ask the recipient to sign in with the email address listed and open **Workspaces**.
3. If the status is **Pending**, ask the recipient to check spam or quarantine. Correct the address if needed, then send a new invitation.
4. After the recipient accepts, confirm that their entry shows **Active**.

For setup steps and role definitions, see [Invite a teammate](../product/cloudvault.html#invite-a-teammate).
