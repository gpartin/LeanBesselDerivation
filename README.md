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

For a window ending at tick `N`, the field-amplitude error is at most

`N [3 dt r velocityBudget(dt,r) + dt (6/19) (radialWidth + axialWidth^2)] spectralMass(F)`.

Here `r` bounds all three coordinate momenta and `spectralMass(F)` is the
integral of the spectrum's modulus. This is a quantitative sufficient bound,
not a measured propagation distance or a claim of indefinitely unchanged
shape. `central_aperture_transverse_ring_window` is the combined theorem.

## Open gates in the older owner-main proof snapshot

- Construct a specific nonzero continuous finite-energy spectrum satisfying
  the ring support condition. The new nonzero four-direction field supplies a
  finite-mode control, not this continuous-spectrum witness.
- Prove its initial transverse profile is the standard order-zero Bessel
  function or bound its difference from that profile. No such identity is
  currently in the proof.
- Derive a nonzero longitudinal transport and finite-distance readout. The
  four-direction control has an axial phase carrier; that alone does not
  establish a moving energy envelope.
- Connect this free transverse tangent beam to a fully live nonlinear Ψ–χ
  radiation state or an operational optical detector. The present theorem is
  a matter-wave tangent result in external lattice coordinates.

See [STAGES.md](STAGES.md) and [RED_TEAM.md](RED_TEAM.md) for the proof boundary.
Run `python -X utf8 verify.py` for the complete owner build and declaration
axiom audit. Dependency revisions are pinned in `lakefile.toml`.
