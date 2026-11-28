# RedRocks.net maintenance rules

## Project identity

- This repository is the source for redrocks.net.
- Preserve the existing visual identity, navigation structure, URL patterns, and publishing conventions unless the user explicitly requests a redesign or migration.
- Keep generated files and source files consistent with the repository's existing generation workflow.

## Publishing

- Use the existing `PUBLISH.command` as the canonical publishing workflow.
- Do not recreate or replace its image preprocessing, page generation, sitemap generation, Git commit, push, or verification steps in another script or Skill.
- Before publishing, review the generated diff and confirm that the changes match the user's request.
- Treat publishing as an explicit action: do not run `PUBLISH.command` unless the user has asked to publish or has clearly authorized deployment.

## Editing guidance

- Prefer small, focused changes that preserve existing content and behavior.
- Check generated output after changing source content or generator scripts.
- Keep assets appropriately sized and preserve the site's existing image formats and naming conventions.
- When a change affects layout or navigation, verify desktop and mobile behavior before publishing.
