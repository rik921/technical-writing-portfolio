---
title: Publishing and Quality Checks
project: docs-as-code
---

# Publishing and Quality Checks

Use this workflow to propose a change to a writing sample and verify the published result. The [documentation lifecycle](documentation-lifecycle.html) explains where these steps fit into a release.

## Author and preview

1. Update your local `main` branch and create a focused branch, such as `docs/clarify-upload-limits`.
2. Edit the Markdown file in Visual Studio Code. If the change affects the API contract, update the OpenAPI YAML alongside the guide.
3. Run the GitHub Pages-compatible Jekyll build and check the generated site.

   ```bash
   bundle install
   bundle exec jekyll build
   python3 scripts/check_links.py _site
   ```

4. Open a pull request. Include the reason for the change, affected pages, and checks you ran. Ask a subject-matter expert to verify technical behavior and a writer to review structure and terminology.

## Publish and verify

The pull request workflow builds the site and checks internal links and fragments. Fix any failures before merging. Once GitHub Pages publishes the updated `main` branch, open the production page and follow the changed links from the homepage.

If a page must move, preserve the old URL or update inbound links before publishing. Keep the new page path and any revised anchor IDs in the pull request description.
