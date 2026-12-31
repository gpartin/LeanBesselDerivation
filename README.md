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
`forwardRing_axis_smooth` and `forwardRing_center_distance` now prove that the
uncut forward ring's intensity center advances at least `n * dt / 100` over
`n` native ticks; `forwardRing_strict_travel` gives a strict advance for every
positive tick. The finite-aperture theorem controls the central field value,
not the cut packet's center.

`NarrowRing.lean` narrows that same forward ring and proves a nonzero spectrum,
explicit shell support, uncut axial center travel, and the central finite
aperture window. `J0Local.lean` proves the standard `J₀` origin derivatives;
`J0Angular.lean` proves its exact full-angle integral identity. The latter
proof is adapted from published Apache-2.0 work credited in its header and
`THIRD_PARTY_NOTICES.md`. These results do not yet identify the C19 ring's
Fourier profile with `J₀`.

`AngularMismatch.lean` bounds the radial sine-to-Fourier-chart discrepancy
on this exact spectrum by `(2/3) * (1/25)^4` in squared momentum. The angular
measure comparison is still open for the **prepared spectrum**.
`SineChartIntegral.lean` proves the exact sine-chart Jacobian and a generic
integrated error bound; `BesselRadialBound.lean` proves the full-angle `J₀`
radial-width bound. The proof still needs to factor the actual axial gate,
reduce its torus Fourier integral to the radial taper, and apply those bounds.
`PreparedRingChart.lean` now proves the exact prepared chart integral, its
spectral factors and finite support box, and the transverse-gate plateau
on occupied points. The axial integral and polar reduction remain open.
`IdealPolar.lean` and `ChartFactorization.lean` prove the general polar and
product-integral conversions. `PreparedIntegralFactor.lean` applies the product
conversion to the actual prepared ring, yielding an exact axial/transverse
integral factorization. Its transverse chart integral still needs a
supported sine/polar conversion and quantitative `J₀` comparison.
`TransversePlane.lean` now expresses that transverse integral on the
ordinary centered Brillouin square with its original smooth factors.

For a window ending at tick `N`, the field-amplitude error is at most

`N [3 dt r velocityBudget(dt,r) + dt (6/19) (radialWidth + axialWidth^2)] spectralMass(F)`.

Here `r` bounds all three coordinate momenta and `spectralMass(F)` is the
integral of the spectrum's modulus. This is a quantitative sufficient bound,
not a measured propagation distance or a claim of indefinitely unchanged
shape. `central_aperture_transverse_ring_window` is the combined theorem.

## Open gates

- Bound the difference between this ring's actual Fourier profile and the
  standard order-zero Bessel function. The exact angular identity is proved,
  but the prepared torus spectrum's angular measure and radial/axial error
  have not been connected to it.
- Extend the forward ring's proved uncut intensity-center motion to the
  spatially cut preparation, with a stated aperture-dependent error bound.
- Connect this free transverse tangent beam to a fully live nonlinear Ψ–χ
  radiation state or an operational optical detector. The present theorem is
  a matter-wave tangent result in external lattice coordinates.

See [STAGES.md](STAGES.md) and [RED_TEAM.md](RED_TEAM.md) for the proof boundary.
Run `python -X utf8 verify.py` for the complete owner build and declaration
axiom audit. Dependency revisions are pinned in `lakefile.toml`.
