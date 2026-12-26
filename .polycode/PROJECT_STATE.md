# BAROX VS v112 — Project State

## Confirmed
- Base: v111 commit 7fe4bfc3622625bd5fe2776fab3e36a0ceb7ceaf.
- PR: https://github.com/brnxbaranggpubg-ux/Testgpt/pull/104 (draft; not merged).
- Final verified source commit: 4a64f2d47a8cb444af379ab162197a6930181b81.
- Final CI run: 52005717844 — success.
- Static audit: 33 Java files; 99 unique modules; 675 locale keys; 1 mixin config; 0 TODO/FIXME; 0 direct console-output warnings.
- Confirmed cleanup: BaroxConfig migration/recovery diagnostics now use SLF4J rather than direct System.out/System.err output.
- Build: Java 21 / Gradle 8.12; Minecraft 1.21.4 / Fabric.
- JAR: BAROX-VS-v112.jar; 594,501 bytes (from final workflow artifact).
- SHA-256: c42a6c4741c4fd7962dbe8d80cd5a707f0fcda60ab3d043f65950c3fd331e743.
- ZIP/JAR integrity passed; fabric.mod.json reports mod id baroxvs, version 1.12.0, Minecraft 1.21.4, Java >=21.
- Bytecode inspection confirms config migration and recovery messages call SLF4J Logger.info / Logger.warn.
- Required GUI, HUD, cosmetic, mixin and render classes/resources were present in the JAR.

## Not run / limitations
- No real Minecraft client launch or in-game rendering test was available. Compile and archive checks do not prove GUI appearance or runtime compatibility.
- The pass is a structural/static audit plus a focused logging fix, not a literal rewrite of every Java class. No unreported gameplay or rendering defect was invented.

## Delivery
- Verified build artifact from workflow run 52005717844.
- Draft PR is not merged and no GitHub Release v112 has been published.
