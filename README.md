# LeanBesselDerivation

[Support independent mathematical research](https://emergentphysicslab.com/sponsor)

## Accepted LeanPool proof and archived preprint (newer than this main snapshot)

[A Finite-Width Bessel Profile from a Reciprocal Cubic Lattice: Initial transverse J0 approximation and forward center travel in Lean 4](https://doi.org/10.5281/zenodo.25883891) (version 1.0, January 1, 2027); [stable concept DOI](https://doi.org/10.5281/zenodo.25883890) and [exact paper archive](paper/README.md).

[LeanPool PR #1808](https://github.com/LeanPool/lean-pool/pull/1808) merged at the [immutable accepted source](https://github.com/LeanPool/lean-pool/tree/fbf01ce066ec3b7e3ff0f309e87827883aacaa0e/LeanPool/C19Bessel). Its [project card](https://github.com/LeanPool/lean-pool/blob/fbf01ce066ec3b7e3ff0f309e87827883aacaa0e/LeanPool/projects/cubic-lattice-bessel-profile.yaml) registers `C19Bessel.prepared_native_ring_J0_profile` and `C19Bessel.prepared_radial_mass_pos`.

The accepted card registers the literal prepared narrow-forward-ring initial transverse J0 profile with explicit finite-width and chart errors, and the strictly positive radial mass. The accepted production source also establishes positive axial intensity-center travel under StableStep and a positive tick index. This is an initial-profile estimate for a prepared free transverse packet, not later shape persistence, arbitrary nonlinear propagation, measured physical light, or an empirical result. The independent classical angular identity is attributed to Tau Ceti and the historic ProjectKoios/LeanCondensedMatter source.

The [reviewed owner source](https://github.com/gpartin/LeanBesselDerivation/tree/a77e4f92eca3e7e9e5972b2df236b1b31beca8f3) is newer than the legacy main proof snapshot documented below; its hosted checks did not pass. [Owner parity PR #3](https://github.com/gpartin/LeanBesselDerivation/pull/3) remains unmerged at archive preparation. This paper archive does not alter the older owner proof or establish that the newer theorem compiles on this main snapshot.

## Verified scope of the older owner-main proof snapshot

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
uncut forward ring's intensity center advances at least `n * dt / 100` under the stated `StableStep dt` condition over
`n` native ticks; `forwardRing_strict_travel` gives a strict advance for every
positive tick under `StableStep dt`. The finite-aperture theorem controls the central field value,
not the cut packet's center.

`NarrowRing.lean` narrows that same forward ring and proves a nonzero spectrum,
explicit shell support, uncut axial center travel, and the central finite
aperture window. `J0Local.lean` proves the standard `J₀` origin derivatives;
`J0Angular.lean` proves its exact full-angle integral identity. The latter
proof is adapted from published Apache-2.0 work credited in its header and
`THIRD_PARTY_NOTICES.md`. The owner also keeps that independently checked
longer proof while the native profile uses the order-zero specialization of
the pinned Tau Ceti integral in `J0AngularTauCeti.lean`, as in the accepted
LeanPool port. `prepared_native_ring_J0_profile` now connects the
initial prepared C19 ring to `J₀` with explicit chart and width errors.

`AngularMismatch.lean` bounds the radial sine-to-Fourier-chart discrepancy
on this exact spectrum by `(2/3) * (1/25)^4` in squared momentum. The angular
measure comparison for the **prepared spectrum** is proved below.
`SineChartIntegral.lean` proves the exact sine-chart Jacobian and a generic
integrated error bound; `BesselRadialBound.lean` proves the full-angle `J₀`
radial-width bound. The prepared-packet proof factors the actual axial gate,
reduces its torus Fourier integral to the radial taper, and applies those bounds.
`PreparedRingChart.lean` now proves the exact prepared chart integral, its
spectral factors and finite support box, and the transverse-gate plateau
on occupied points. The axial integral and polar reduction are proved below.
`IdealPolar.lean` and `ChartFactorization.lean` prove the general polar and
product-integral conversions. `PreparedIntegralFactor.lean` applies the product
conversion to the actual prepared ring, yielding an exact axial/transverse
integral factorization. Its transverse chart integral now has a supported
sine/polar conversion and quantitative `J₀` comparison.
`TransversePlane.lean` now expresses that transverse integral on the
ordinary centered Brillouin square with its original smooth factors.
`TransverseFubini.lean` through `PreparedJ0Profile.lean` carry the literal
prepared packet through its supported angle and sine charts, prove the
all-direction angular `J₀` rule, and combine the chart and `1/512` radial
halfwidth errors. The final theorem is for the initial, uncut prepared
packet; it does not certify a later-time shape-invariant or Maxwell beam.
In compact notation, it bounds
`‖(2π)^2 Ψ_initial − A M_radial (2π J₀((17/512) R))‖` by
`‖A‖ (E_chart M_chart + (2π R/512) M_radial)`, where `R` is the
transverse site distance and both masses integrate the declared smooth
taper. The estimate applies at every site, with error increasing in `R`.
`prepared_radial_mass_pos` proves the finite-width profile coefficient is
strictly positive, so the radial comparison is not vacuous.

For a window ending at tick `N`, the field-amplitude error is at most

`N [3 dt r velocityBudget(dt,r) + dt (6/19) (radialWidth + axialWidth^2)] spectralMass(F)`.

Here `r` bounds all three coordinate momenta and `spectralMass(F)` is the
integral of the spectrum's modulus. This is a quantitative sufficient bound,
not a measured propagation distance or a claim of indefinitely unchanged
shape. `central_aperture_transverse_ring_window` is the combined theorem.

## Open gates in the older owner-main proof snapshot

- Extend the initial uncut prepared-ring `J₀` bound to later native ticks
  with an explicit time-dependent profile error.
- Extend the forward ring's proved uncut intensity-center motion to the
  spatially cut preparation, with a stated aperture-dependent error bound.
- Connect this free transverse tangent beam to a fully live nonlinear Ψ–χ
  radiation state or an operational optical detector. The present theorem is
  a matter-wave tangent result in external lattice coordinates.

See [STAGES.md](STAGES.md) and [RED_TEAM.md](RED_TEAM.md) for the proof boundary.
Run `python -X utf8 verify.py` for the complete owner build and declaration
axiom audit. Dependency revisions are pinned in `lakefile.toml`.

## LeanPool acceptance

[LeanPool PR #1808](https://github.com/LeanPool/lean-pool/pull/1808) merged January 1, 2027 UTC at [fbf01ce](https://github.com/LeanPool/lean-pool/commit/fbf01ce066ec3b7e3ff0f309e87827883aacaa0e). See [accepted source and owner parity](LEANPOOL_ACCEPTANCE.md) for exact scope and provenance.
