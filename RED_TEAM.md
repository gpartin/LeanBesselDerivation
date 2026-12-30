# Red-team review — 2026-12-29

## Proofs checked

The consumer compiles actual applications of `Ehrenfest.packet_recurrence` and
`C19Airy.native_parabolic_root` against the pinned provider revisions. The
native-root bound is applied to the same packet that evolves by the centered
C19 transverse update. The shell condition now distinguishes the transverse
ring from the longitudinal band. The amplitude bound is pointwise for every
site and every tick in the declared window.

## Remaining material limitations

1. `HasTransverseRingSupport` is a hypothesis. A nonzero, explicitly prepared
   `F` has not been certified, so the theorem does not yet demonstrate an
   actual Bessel-like packet. The zero spectrum satisfies the hypothesis.
2. Spectral ring confinement is not a finite real-space aperture. A spatial
   truncation generally widens the momentum distribution; its contribution
   to the error has not been bounded.
3. The reference profile is `Ehrenfest.synthesis F`, not a proved `J₀`
   radial profile. Mathlib's current Bessel file lists Bessel integral
   identities as future work, so the order-zero angular identity requires a
   separate proof or explicit series comparison.
4. The result is on the free transverse tangent imported from Ehrenfest.
   It does not certify a nonlinear coupled Ψ–χ beam, Maxwell polarization,
   optical propagation, a detector, or an electron.
5. The bound grows linearly with tick count. It establishes a finite window
   only when the right-hand side is small under a chosen preparation.

## Verdict

The native finite-window **conditional ring theorem** is a substantive Lean
result. The Bessel-profile and finite-aperture gates remain open; do not label
this repository a completed physical Bessel-beam derivation or submit it to
LeanPool as one.
