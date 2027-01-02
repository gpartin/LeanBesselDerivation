# Red-team review — 2026-12-31

## Proofs checked

The consumer compiles actual applications of `Ehrenfest.packet_recurrence` and
`C19Airy.native_parabolic_root` against the pinned provider revisions. The
native-root bound is applied to the same packet that evolves by the centered
C19 transverse update. The shell condition now distinguishes the transverse
ring from the longitudinal band. The amplitude bound is pointwise for every
site and every tick in the declared window.

## Remaining material limitations

1. The generic `HasTransverseRingSupport` theorem is conditional, but the new
   `ringWitness` discharges it for a nonzero continuous field with positive
   spectral mass. Its explicit annulus is broad. This establishes a finite
   free-packet window, not a narrow Bessel `J₀` approximation.
2. The spatially cut preparation is proved to match the uncut packet only
   inside the shrinking C19 domain of dependence. Outside that finite cone,
   truncation widens the spectrum and no profile bound is claimed.
3. `prepared_native_ring_J0_profile` now proves an all-direction, quantitative
   `J₀` comparison for the **actual** narrow-ring initial preparation. It
   carries the central chart aperture, axial factor, both `2π` measure
   factors and smooth finite-width taper. The explicit error has a chart
   term and a `1/512` radial halfwidth term. The bound grows with transverse
   site distance; it does not establish a small relative error at every
   site. `prepared_radial_mass_pos` proves its radial coefficient is positive.
   It is for the uncut initial packet, not a later-time invariant
   beam. The external Apache-2.0 `J₀` integral proof remains attributed in
   `J0Angular.lean` and `THIRD_PARTY_NOTICES.md`.
4. The result is on the free transverse tangent imported from Ehrenfest.
   It does not certify a nonlinear coupled Ψ–χ beam, Maxwell polarization,
   optical propagation, a detector, or an electron.
5. The bound grows linearly with tick count. It establishes a finite window
   only when the right-hand side is small under a chosen preparation. The
   central theorem requires the aperture radius to cover all `N` C19 steps.
6. The forward-selected continuous witness has a proved axial smoothness
   certificate, positive group-velocity lower bound and exact uncut
   intensity-center displacement of at least `n * dt / 100`. This readout
   uses external lattice coordinates and the free transverse tangent.
   The spatially cut packet has a finite-window central-field bound but no
   proved center-motion bound. The separate four-mode carrier is not used as
   evidence for continuous-ring center travel.

## Verdict

The native finite-window theorem, **explicit nonzero continuous annular
preparation**, and initial quantitative `J₀` profile are substantive Lean
results. The cut-packet center-motion and nonlinear Ψ–χ/Maxwell gates remain
open. Submit only the scoped mathematical result. The Windows Lake full build
currently aborts with a scheduler stack overflow after the guarded direct
module checks pass; direct root compilation and all-declaration standard
axiom audit pass. LeanPool precheck must still pass before submission.
