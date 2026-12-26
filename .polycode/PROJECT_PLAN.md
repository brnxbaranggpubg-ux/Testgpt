# BAROX VS v113 — Module Cleanup & Visual Polish

## Goal
Review every registered module and its implementation, remove only demonstrably redundant or broken entries, and polish the remaining module presentation and settings while preserving Minecraft 1.21.4 / Fabric / Java 21 compatibility and mobile performance.

## Current baseline
- Base branch: v112-full-code-audit (draft PR #104).
- Baseline CI: run 52005717844 passed; 33 Java files, 99 unique module IDs, 675 locale keys.
- Canonical Java sources are reconstructed by .github/workflows/build.yml; source files are not checked in as ordinary Java files.
- v112 has not been merged into main. v113 is based on the verified v112 branch so no prior work is discarded.
- Existing Liquid Glass GUI is the visual baseline.

## Architecture / safety decisions
- Preserve working module behavior and saved config compatibility.
- Do not delete a module merely because its name looks similar to another; trace its behavior, registration, UI settings, persistence, rendering hooks and dependencies.
- For duplicate/unused modules, prefer a compatibility alias or hidden/deprecated entry where saved configs may refer to it; hard deletion requires evidence that it is unreachable and has no persisted state consumers.
- Use one coherent module card/setting visual language, but retain lightweight rendering paths for mobile.
- Do not add a costly blur dependency or shader requirement.

## Stages
1. [x] Inspect repo, current v112 draft branch, CI and canonical reconstruction workflow.
2. [ ] Export/inspect the complete module catalog and trace each registered module to its behavior and consumers.
3. [ ] Build a categorized inventory: keep, merge, rename, hide/deprecate, remove; justify every proposed removal.
4. [ ] Implement shared visual polish for module rows/cards/settings, plus targeted per-module fixes.
5. [ ] Implement only safe cleanup; preserve config migration and backwards compatibility.
6. [ ] Add regression checks for module IDs, config migration, settings coverage, localization and renderer hooks.
7. [ ] Run Java 21 / Gradle 8.12 CI, inspect JAR, verify checksum and deliver the artifact.
8. [ ] Prepare a visual concept preview; distinguish it from an in-game screenshot.
9. [ ] Record any runtime rendering tests not possible in the CI environment as Not run.

## Acceptance criteria
- Every registered module has a documented purpose, category, toggle path, settings and visual implementation.
- No duplicate module IDs or dead registrations.
- No feature removed without call-graph/config evidence.
- Consistent Liquid Glass module cards and readable setting controls at desktop and mobile sizes.
- Turkish, English and German locale keys remain in parity.
- Build and JAR integrity checks pass.
- In-game render validation is reported separately from static/build validation.

## Risks
- The source reconstruction workflow is cumulative and fragile; preserve v112 baseline and add one versioned patch/check stage.
- Cosmetic rendering changes can affect frame time and shader compatibility; prefer existing lightweight material paths.
- User config files may contain module IDs; migration must preserve known IDs.
