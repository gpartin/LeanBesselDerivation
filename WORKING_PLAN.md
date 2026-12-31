# Current proof target

Construct one nonzero continuous annular spectrum, identify its initial
transverse readout with standard order-zero Bessel behavior up to an explicit
finite-width error, and prove a finite longitudinal travel window for that
same field. The V3.7 C19 action and centered update remain unchanged.

## Discovery and assumption audit

- C19Core `8bf753e0ad5423692f08911c2234b47bc747c0b5` defines the native
  action and C19 tangent. This is the action authority; it is not a nonlinear
  beam theorem.
- LeanEhrenfestDerivation `7249d57f0f4393d9fec7b3a7575cfed15d49b6f6`
  supplies `Ehrenfest.packet_recurrence` and the continuous torus spectrum.
  `Providers.lean` already compiles an application to the same field.
- LeanAiryDerivation `2343d7515f8f254b280d14608a462a8d368d62c9`
  supplies `C19Airy.chartGate_angle_support`,
  `C19Airy.axisCharacter_on_lift`, and `C19Airy.chart_integral`.
  Their coordinate gate and chart integration may be reused; their cubic
  Airy phase and profile are incompatible with a Bessel angular average.
- `C19Bessel.four_beam_aperture_cone` at owner commit
  `b3cbbbfee6da54145a03f5d0b6a79b3c09a29722` gives a nonzero finite
  four-mode control, not a continuous annular spectrum.
- Mathlib's `Complex.besselJ` defines the standard function through a
  regularized hypergeometric series. Its Bessel integral identity is marked
  TODO, so a proof that a circular angular average equals `besselJ 0` must
  be supplied rather than assumed.

## Required implications

1. **Passed:** use a torus chart and a smooth radial gate to produce a
   continuous, nonzero spectrum with a positive inner transverse radius and
   finite outer radius; prove support and positive spectral mass.
2. **Passed:** transfer that exact spectrum through the existing native
   recurrence and finite-aperture cone. The four-mode witness remains distinct.
3. Establish the angular integral identity for standard `Complex.besselJ 0`
   or a proved series approximation for the same spectrum, with a finite
   radial and axial width error.
4. **Passed for the uncut forward ring:** `forwardRing_axis_smooth` certifies
   the axial selector's derivative, and `forwardRing_center_distance` applies
   the exact Ehrenfest identity and native group-velocity bound to the same
   nonzero spectrum. Its intensity center advances at least `n * dt / 100`.
   The finite-aperture result is a central-field bound, not a center theorem
   for the spatially cut preparation.

   A second `forwardRing` now has a nonzero point, positive spectral weight,
   transverse ring support, positive axial spectral sign, a proved group-
   velocity lower bound, and the finite-aperture native window. The
   earlier derivative scratch attempts are preserved outside the owner
   repository under `C19/Workspace/local/research/bessel/`; the successful
   derivative certificate is now in `ForwardRing.lean`.

The present result remains a free transverse tangent in external lattice
coordinates. It is not a nonlinear Maxwell beam or material detector result.
