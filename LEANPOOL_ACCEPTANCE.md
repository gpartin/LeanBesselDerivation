# LeanPool acceptance and owner parity

[LeanPool PR #1808](https://github.com/LeanPool/lean-pool/pull/1808) merged January 1, 2027 at 00:04:56 UTC at [fbf01ce](https://github.com/LeanPool/lean-pool/tree/fbf01ce066ec3b7e3ff0f309e87827883aacaa0e/LeanPool/C19Bessel).

- [Exact accepted head 8a69859](https://github.com/LeanPool/lean-pool/commit/8a69859df763a9b4ed3b5c46ef8543b108f04518)
- [Pinned submitted owner proof a77e4f9](https://github.com/gpartin/LeanBesselDerivation/tree/a77e4f92eca3e7e9e5972b2df236b1b31beca8f3)
- [Accepted project card](https://github.com/LeanPool/lean-pool/blob/fbf01ce066ec3b7e3ff0f309e87827883aacaa0e/LeanPool/projects/cubic-lattice-bessel-profile.yaml)

The accepted theorem proves an initial transverse Bessel J0 profile for the actual prepared finite-width forward ring, with explicit chart and radial-width errors for every native timestep and cubic site. The normalized radial coefficient is strictly positive. Axial center travel is for the uncut prepared ring under `StableStep dt` and a positive tick index. Later profile persistence, physical Maxwell identification, nonlinear propagation and empirical confirmation remain open.

The owner preserves its existing complete independently checked angular-moment proof and source attributions in `J0Angular.lean`. The alternate `J0AngularTauCeti.lean` proof specializes Tau Ceti's `Complex.integral_zero_two_pi_exp_I_mul_cos_mul_exp` at order zero, matching the accepted reuse approach. The pinned Tau Ceti revision is 8da081f38942c3b2b4930ac863f772106d6ef9d8. Both angular proofs remain in the owner declaration audit; native angular-direction and finite-radial-width results use the accepted Tau Ceti route. The original Core, Ehrenfest, Airy and Mathlib revisions are preserved. The accepted Airy helper name changes are not imported as names into the independent owner package: the pinned owner Airy already exposes the required `chartAperture_smooth` and `character_along` providers.

The submitted owner source was not yet green in hosted CI, as recorded in the LeanPool PR. This owner correction separates the axial selector derivative into small explicit chain-rule lemmas, preserving its original statement and all existing theorem APIs. No heartbeat limit is increased and no verifier gate is removed. Quiet tactic normal forms from the accepted port are applied where owner-compatible.

Formal LeanPool acceptance is not journal peer review or physical experimental validation. The original owner MIT license remains; the Apache-2.0 source contributions and their original attribution are preserved in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

The shared full-angle kernel definition is factored into J0Kernel.lean so the native TauCeti proof need not load the complete independent angular-moment proof. The root still imports both, and the owner verifier checks exact all-module coverage and every declaration. This removes repeated Lake target traversal without removing any verification gate.
