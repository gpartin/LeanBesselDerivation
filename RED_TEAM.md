# Red-team review — 2026-12-29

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
   radial profile. Mathlib's current Bessel file lists Bessel integral
   identities as future work, so the order-zero angular identity requires a
   separate proof or explicit series comparison.
4. The result is on the free transverse tangent imported from Ehrenfest.
   It does not certify a nonlinear coupled Ψ–χ beam, Maxwell polarization,
   optical propagation, a detector, or an electron.
5. The bound grows linearly with tick count. It establishes a finite window
   only when the right-hand side is small under a chosen preparation. The
   central theorem requires the aperture radius to cover all `N` C19 steps.
6. The reference carrier has no nonzero longitudinal momentum or proved
   distance-traveled readout. The finite-mode control adds a common axial
   momentum, but a phase carrier is not an envelope speed or distance
   measurement. The continuous witness has an axial band centered at zero.
   `forward_band_center_distance` gives the exact distance consequence of
   a one-sided axial velocity band. A second nonzero continuous witness
   now has a positive axial group-velocity lower bound, but its axial
   selector has no compiled `AxisSmooth` certificate. The center-distance
   theorem cannot yet be applied to it. These remain finite-time
   central-profile results.

## Verdict

The native finite-window theorem, **explicit nonzero continuous annular
preparation**, and finite-mode control are substantive Lean results. Standard
Bessel profile and longitudinal propagation gates remain open; do not label this repository
a completed physical Bessel-beam derivation or submit it to LeanPool as one.
