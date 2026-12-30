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

`SampledModes.lean` additionally constructs a nonzero four-direction transverse
ring with a common axial Fourier carrier. Lean verifies its exact native
centered update and proves that cutting both initial layers to a finite box
leaves its central field unchanged until the C19 causal cone reaches the edge.
This sampled beam is a separate construction: four point modes are not a
continuous annular `Spectrum`, and its transverse profile is not certified as
the standard Bessel function.

`SmoothRing.lean` constructs a separate nonzero **continuous** spectrum with a
positive inner transverse radius. Lean proves its support, positive spectral
mass, exact native update, finite-tick profile bound, and central finite-aperture
bound. This closes the earlier zero-spectrum loophole for a concrete field.
The annulus is broad and does not by itself imply a `J₀` profile.

`Longitudinal.lean` proves a conditional axial center-distance bound from
the exact native Ehrenfest law. A concrete application to the continuous
annular witness still requires a one-sided axial spectral band.

`ForwardRing.lean` constructs a second nonzero continuous ring with a smooth
axial selector. Lean proves its axial spectral sign, a positive native axial
group-velocity lower bound, and the same finite-aperture profile window.
The selector's `AxisSmooth` certificate is still open, so the center-distance
theorem is not yet applied to this field.

For a window ending at tick `N`, the field-amplitude error is at most

`N [3 dt r velocityBudget(dt,r) + dt (6/19) (radialWidth + axialWidth^2)] spectralMass(F)`.

Here `r` bounds all three coordinate momenta and `spectralMass(F)` is the
integral of the spectrum's modulus. This is a quantitative sufficient bound,
not a measured propagation distance or a claim of indefinitely unchanged
shape. `central_aperture_transverse_ring_window` is the combined theorem.

## Open gates

- Prove its initial transverse profile is the standard order-zero Bessel
  function or bound its difference from that profile. No such identity is
  currently in the proof.
- Derive a nonzero longitudinal transport and finite-distance readout. The
  four-direction control has an axial phase carrier, while the explicit
  original continuous witness has an axial band centered at zero. The
  forward-selected witness has positive group velocity, but its smoothness
  bridge to the center theorem has not compiled. Neither yet establishes
  a certified moving intensity center for that same field.
- Connect this free transverse tangent beam to a fully live nonlinear Ψ–χ
  radiation state or an operational optical detector. The present theorem is
  a matter-wave tangent result in external lattice coordinates.

See [STAGES.md](STAGES.md) and [RED_TEAM.md](RED_TEAM.md) for the proof boundary.
Run `python -X utf8 verify.py` for the complete owner build and declaration
axiom audit. Dependency revisions are pinned in `lakefile.toml`.
