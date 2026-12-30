# LeanBesselDerivation

[Support independent mathematical research](https://emergentphysicslab.com/sponsor)

## Verified scope

This is a **research-stage Bessel-like beam derivation**, not a completed
Bessel-beam theorem. From the unchanged V3.7/C19Core free transverse tangent,
Lean proves exact centered-step evolution of a continuous Fourier packet and a
finite-tick bound for a packet spectrally prepared in a narrow **two-dimensional
transverse ring** with a separate longitudinal momentum width. A separate
theorem cuts both initial layers off outside a finite spatial box and proves
exact agreement with the uncut packet inside the shrinking C19 cone. The
combined bound applies to the finite-aperture field at the central lattice
site for every tick up to the declared window.

For a window ending at tick `N`, the field-amplitude error is at most

`N [3 dt r velocityBudget(dt,r) + dt (6/19) (radialWidth + axialWidth^2)] spectralMass(F)`.

Here `r` bounds all three coordinate momenta and `spectralMass(F)` is the
integral of the spectrum's modulus. This is a quantitative sufficient bound,
not a measured propagation distance or a claim of indefinitely unchanged
shape. `central_aperture_transverse_ring_window` is the combined theorem.

## Open gates

- Construct a specific nonzero continuous finite-energy spectrum satisfying
  the ring support condition. A finite real-space box is already applied to
  either initial layer, but the theorem is conditional on that spectrum.
- Prove its initial transverse profile is the standard order-zero Bessel
  function or bound its difference from that profile. No such identity is
  currently in the proof.
- Connect this free transverse tangent beam to a fully live nonlinear Ψ–χ
  radiation state or an operational optical detector. The present theorem is
  a matter-wave tangent result in external lattice coordinates.

See [STAGES.md](STAGES.md) and [RED_TEAM.md](RED_TEAM.md) for the proof boundary.
Run `python -X utf8 verify.py` for the complete owner build and declaration
axiom audit. Dependency revisions are pinned in `lakefile.toml`.
