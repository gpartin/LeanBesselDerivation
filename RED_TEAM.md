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
3. The reference profile is `Ehrenfest.synthesis F`, not a proved `J₀`
   radial profile. `J0Angular.lean` now proves the exact full-angle integral
   identity for Mathlib's `Complex.besselJ 0`, with source attribution.
   `NarrowRing.lean` proves a nonzero tighter spectrum, chart plateau,
   native center travel, and a finite-aperture central-field window. No
   theorem yet rewrites this spectrum's torus integral as a uniform angular
   integral with a controlled radial and axial error. Its radial support is
   only a necessary condition. `AngularMismatch.lean` narrows the coordinate
   radius discrepancy to an explicit fourth-order bound, but does not
   control the angular integration measure. `SineChartIntegral.lean` now
   supplies an exact chart substitution and generic weighted integral bound,
   and `BesselRadialBound.lean` supplies the `J₀` radial Lipschitz bound.
   `PreparedRingChart.lean` now identifies the spectrum's exact chart
   integral, finite support box, factorization and transverse aperture
   plateau. It has not yet separated the axial integral or transformed the
   supported transverse integral to polar coordinates. Dropping the central
   chart aperture globally would be invalid because the sine taper has
   remote aliases. The exact polar and chart-product integral lemmas are now
   available. `PreparedIntegralFactor.lean` now factors the **actual**
   prepared ring's three-coordinate integral into axial and transverse
   integrals without losing any original gate. The remaining transverse
   product-measure step is now also proved. The support restriction,
   chart-to-sine conversion and polar estimate are still required. A J0
   claim remains blocked.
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
preparation**, exact J0 angular identity, and finite-mode control are
substantive Lean results. The bridge from the prepared spectrum to a
quantitative J0 profile and the finite-aperture center-motion gate remain
open; do not label this repository a completed physical Bessel-beam
derivation or submit it to LeanPool as one.
