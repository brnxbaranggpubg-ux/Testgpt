# BAROX VS v114 — Animated GUI Redesign

## Goal
Redesign the in-game GUI around the supplied second screenshot while keeping it readable and usable with the mobile touch overlay shown in the first screenshot. Add restrained, low-cost animation throughout the GUI.

## Design direction
- Dark graphite/navy Liquid Glass surfaces with purple primary and cyan secondary accents.
- Three-column desktop ClickGUI: category rail, searchable module list, selected-module inspector.
- Compact mobile layout: no clipped panels, usable tap targets, preserve search and category access, allow scrolling.
- Main menu, module browser, settings, and HUD editor share one visual language.
- Avoid full-screen opaque overlays and excessive blur/framebuffer effects.

## Animation direction
- Short eased screen entrance/exit and panel transitions.
- Staggered module-row reveal and subtle selected/hover feedback.
- Smooth category/search/filter and inspector transitions.
- Slow, low-amplitude glass highlight sweep; honor reduced/low-performance profile where possible.
- No per-frame object allocations or expensive framebuffer sampling.

## Acceptance criteria
1. Minecraft 1.21.4 / Fabric / Java 21 compatibility and mod ID baroxvs remain unchanged.
2. All existing module IDs, config keys, input behavior, and settings remain intact.
3. Main menu, ClickGUI, module list, settings inspector, and HUD editor use consistent Liquid Glass styling.
4. Desktop three-column layout remains readable at 16:9 and shorter landscape aspect ratios.
5. Mobile/touch layout avoids overlap/clipping and maintains practical tap targets.
6. Animation is time-based, bounded, and does not block input or create unbounded work.
7. EN/DE/TR localization key sets remain aligned.
8. Static audit, Java compilation, JAR integrity, metadata checks, and source regression checks pass.
9. Deliver compiled JAR from a successful GitHub Actions run. No claim of in-game visual verification without a real client launch.

## Implementation milestones
1. Inspect v113 patch chain, generated UI architecture, and CI constraints.
2. Add a v114 incremental patch and regression checker; preserve existing IDs/config.
3. Apply layout, responsive behavior, and shared animation/material refinements.
4. Run static checks and Java 21 Gradle build through GitHub Actions.
5. Inspect JAR entries/metadata and report any tests that cannot be run in-game.

## Risks / constraints
- Java sources are reconstructed during CI from incremental scripts; generated source files are not checked in directly.
- Keep edits as exact-anchor transformations with fail-fast checks to avoid silently patching the wrong source revision.
- Existing draft PR #105 (v113) is not merged. v114 is based on its branch to avoid overwriting the user's main branch; integration to main remains a separate explicit decision.
