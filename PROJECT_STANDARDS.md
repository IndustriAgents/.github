# Project standards

- Use the same one-sentence description on the repository, project page, and documentation. Link the About website field to the most relevant project guide. Add a small set of relevant topics. For adapters include `industrial-automation`, `model-context-protocol`, and the protocol.
- Start the README with a title, purpose, support limits, and a working example with expected output. Put migration history in release notes and move detailed reference material into docs. Keep breaking-change notices linked near installation.
- Use sentence case, concise link text, and up to three useful badges. Include a screenshot when it helps someone recognize the expected result. Check light and dark themes and supply alt text.
- Link each adapter back to IndustriConnect. Point installer repositories to the source repository and link back to downloads from the source README.
- Identify a maintainer, license, contribution route, and private vulnerability reporting channel. Put shared support guidance and issue forms in the public .github repository. Keep specialized instructions in their project.

## Lifecycle

Use **Experimental** for changing interfaces, **Preview** for documented evaluation builds, **Beta** for tested releases with known compatibility limits, **Stable** for maintained interfaces with a published compatibility policy, and **Archived** for retired projects. Record the evidence for each capability separately.

## Protocol support

Maintain a versioned support table in IndustriConnect with one row per backend. Link to it from the profile and publish the same data on the website. Update it when a protocol submodule changes. Track the pinned revision separately from upstream development.

| Backend | Supported operations | Simulator coverage | Hardware evidence | Version | Limitations |
| --- | --- | --- | --- | --- | --- |
| Example only | Read a value | Link to test | Pending | Tag or commit | Document unsupported operations |

For hardware claims, link a dated test report with the equipment model, firmware, adapter version, and operations tested. Use “Pending” when evidence is unavailable. Keep roadmap items in a separate section.

## Merge and release rules

1. Protect the default branch against deletion and force pushes. Route changes through pull requests and require resolved conversations. Verify automated submodule updates still work.
2. Require checks only after confirming they run for every applicable pull request. Run simulator tests for adapter changes. Check documentation links on a schedule.
3. Require a second maintainer’s review for changes to write permissions, authentication, or publishing workflows when reviewer coverage exists. Assign owners for these paths.
4. Before publishing, install the built package in a clean environment and run the documented quickstart. Record the version, compatibility changes, known limits, and migration steps in the release notes.
5. Label issues by type and affected project. Use “good first issue” only when the issue includes setup steps, expected behavior, and a way to verify the fix.
