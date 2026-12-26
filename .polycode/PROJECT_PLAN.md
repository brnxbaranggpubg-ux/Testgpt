# BAROX VS v112 — Full Code Audit & Reliability Pass

## Goal
Audit the complete reconstructed Minecraft Fabric 1.21.4 client source, repair confirmed defects without removing working cosmetic features, improve Liquid Glass GUI consistency, and produce a verified v112 JAR.

## Acceptance criteria
- [x] Inspect repository, latest commit, release, and build workflow.
- [ ] Reconstruct v111 source through the canonical GitHub Actions pipeline.
- [ ] Validate Java package paths, module ID uniqueness, localization parity, Fabric metadata, mixin references, and required GUI/render classes.
- [ ] Record actionable findings with file and method; repair confirmed defects and add regression checks.
- [ ] Pass static checks and existing regression suite.
- [ ] Build with Java 21 / Gradle 8.12 and verify remapped JAR, metadata, classes/resources, and SHA-256.
- [ ] Run matching Fabric client smoke test if runtime is available; otherwise mark Not run.
- [ ] Publish only the verified v112 JAR after merge to main.

## Project findings
- Base main commit: 7fe4bfc3622625bd5fe2776fab3e36a0ceb7ceaf (v111).
- Target: Minecraft 1.21.4, Fabric, Java 21, mod id baroxvs.
- Source is reconstructed in .github/workflows/build.yml from a v006 archive plus cumulative patches and scripts; Java sources exist inside the Actions workspace.
- v111 CI run 45721992887 succeeded. This proves build success, not in-game rendering correctness.
- v111 release contains BAROX-VS-v111.jar.

## Architecture decision
Keep the cumulative source reconstruction pipeline as canonical for this pass. Add a dedicated v112 audit stage after all v111 patches and before Gradle compilation. Avoid a risky wholesale rewrite without line-level evidence. Preserve mod identity, settings, cosmetics, and mobile-friendly rendering paths.

## Stages
1. [x] Inspect repository, latest commit, release, and workflow.
2. [ ] Add v112 audit/version scripts and durable checks.
3. [ ] Run CI, collect failures, and repair confirmed issues.
4. [ ] Independently review changed scripts/workflow and compatibility.
5. [ ] Verify and deliver v112 JAR; report runtime test limits.

## Verification gates
Python syntax; module catalog uniqueness/count; locale JSON parse/key parity; Fabric metadata/mixin references; canonical Gradle build with Java 21/8.12; JAR integrity, metadata, required classes/resources, SHA-256; real Minecraft client launch only if runtime is available.

## Risks and recovery
Generated source can differ from assumptions, so audit reconstructed source rather than patch repository alone. Static checks can false-positive; only actionable findings with evidence will be fixed. Build failures will be traced to first actionable error and rerun. No release is published from audit branch.

## Delivery
BAROX-VS-v112.jar and GitHub release v112 only after successful CI and artifact inspection.
