# Current proof target

Construct one nonzero continuous annular spectrum, identify its initial
transverse readout with standard order-zero Bessel behavior up to an explicit
finite-width error, and prove a finite longitudinal travel window for that
same field. The V3.7 C19 action and centered update remain unchanged.

## Discovery and assumption audit

- C19Core `c4cc12f3c6b4e99cc7c6a2ce7bc9d0134d7729b7` defines the native
  action and C19 tangent. This is the action authority; it is not a nonlinear
  beam theorem.
- LeanEhrenfestDerivation `049346ea26f5c6586df445a10e1ab30d898239d9`
  supplies `Ehrenfest.packet_recurrence` and the continuous torus spectrum.
  `Providers.lean` already compiles an application to the same field.
- LeanAiryDerivation `bf381bb7ee779f41684697808569a62f2b7c6e94`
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
4. **Conditional theorem passed:** the existing Ehrenfest intensity-center
   readout gives a lower longitudinal distance bound for a nonzero smooth
   spectrum whose native axial velocity has a positive lower bound on its
   spectral support. **Open for this witness:** prove the axial selector's
   `AxisSmooth` derivative certificate and apply the bound to the same field.
   An axial Fourier phase by itself is not travel.

   A second `forwardRing` now has a nonzero point, positive spectral weight,
   transverse ring support, positive axial spectral sign, a proved group-
   velocity lower bound, and the finite-aperture native window. The
   uncompiled derivative scratch attempts are preserved outside the owner
   repository under `C19/Workspace/local/research/bessel/` and make no
   theorem claim.

The present result remains a free transverse tangent in external lattice
coordinates. It is not a nonlinear Maxwell beam or material detector result.
