# Release policy

Use vMAJOR.MINOR.PATCH for versioned libraries. Increment the major version for incompatible stable APIs, minor for compatible additions and patch for fixes. Use release candidates for evaluation. Document breaking changes explicitly during 0.x development.

Before tagging, check the installed artifact in a clean environment, run the documented example, and record the commit, supported runtimes, compatibility changes, test evidence and known limitations. Include upgrade and recovery steps. Group release notes under Added, Changed, Fixed and Removed as applicable. Credit contributors with links to their public pull requests. Preserve previous tags.

For each new project include a working example, private reporting route, code license, lifecycle, owner, checks on pull requests, and a release workflow with explicit publishing conditions. [Standards](PROJECT_STANDARDS.md)
