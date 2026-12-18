# Formal Proof of Land's Carry-Over Soundness (`CarrySound.antt`)

This directory contains a machine-checked formalization of Land's core test-skipping (carry-over) law written in **AnTT**, the dependently-typed proof assistant from [`anthropics/rattle`](https://github.com/anthropics/rattle).

## What Is Proved

[`src/CarrySound.antt`](src/CarrySound.antt) models Land's exact carry predicates (`Observation`, `Read`, `Fact`, `trusted`, `agrees`, `flaky_on`, `carrier`, `decide`) and proves:

1. **`carry_sound` & `decide_sound`:** If a recorded run is **closed** (`complete`, `escapes_empty`, `!network`, `!foreign`, `!read_git`, `!running`, `!root`, `!has_secrets`), trusted, not flaky on the candidate tree `v₂`, and every observed read path has the exact same content digest in `v₂`, then the carried verdict is equal to re-running the unit on `v₂`.
2. **`unrelated_edit_agrees`:** Updating any path outside a unit's observed read-set preserves agreement (`Agrees`).
3. **`flaky_refutes_determinism` & `flaky_heals_on_read_change`:** Extensional flakiness (`Pass` and `Fail` agreeing on the same tree) refutes determinism (`→ ⊥`), blocks carrying on that tree, and heals automatically once any read path changes digest.
4. **Fail-closed laws (`fail_closed_*`):** Every unclosed condition (incomplete trace, escape, root, secrets, outbound network, foreign socket, `.git` metadata read, lingering process, or flakiness) strictly prevents minting or carrying.

## Honest Trust Boundary

A formal proof in type theory verifies the **decision logic**, not the Linux kernel. `carry_sound` takes as an explicit hypothesis that the guest kernel eBPF recorder is complete for closed runs (if a run is marked `Closed`, its outcome depends only on the paths recorded in `obs.reads`). That kernel/VM boundary is validated empirically by planted-bug mutation suites (`0` missed failures across `506` planted regressions) rather than proved in AnTT.

## Reproduce in One Command

```bash
./proof/verify.sh
```

On Linux x86-64, `./proof/verify.sh` clones `anthropics/rattle`, builds `antt` and `antt-core`, checks formatting, runs `antt check --no-cache`, asserts a clean trust report (`assumed: []`, `native_extensions: []`), and cross-checks every module with **both** independent kernels (`--kernel both`: `new` and Anthropic's Aeneas-verified `proved` kernel).

### Verified Output (Linux x86-64, `anthropics/rattle` `3237c1496b`)

```text
== 1. Format check ==
== 2. Typecheck (no cache, zero axioms, zero native extensions) ==
src/CarrySound.antt: 43 declaration(s) admitted, 0 rejected, 0 with holes
src/Lib.antt: 0 declaration(s) admitted, 0 rejected, 0 with holes
antt-project.json: 1 library checked together: 2 module(s), 43 declaration(s) admitted, 0 not, in 1.39 s
== 3. Trust report ==
verdict: accepted
trust: {"assumed": [], "clean": true, "native_extensions": [], "on_trust": [], "on_trust_elsewhere": 0}
== 4. Independent kernel check (antt-core) ==
kernel: new
  36 modules checked; not checked: 0
kernel: proved
  36 modules checked; not checked: 0
checked: 3727 items
native extensions enabled: none; items that took an answer from native code: 0
-- land.CarrySound.carry_sound: rests on 52 other items; native code: 0; axioms: none
-- land.CarrySound.decide_sound: rests on 57 other items; native code: 0; axioms: none
passed
```
