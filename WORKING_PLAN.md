# Current proof target

Construct one nonzero continuous annular spectrum, identify its initial
transverse readout with standard order-zero Bessel behavior up to an explicit
finite-width error, and prove a finite longitudinal travel window for that
same field. The V3.7 C19 action and centered update remain unchanged.

## Discovery and assumption audit

- C19Core `0604380407f4bf6806e378802ae226bcc0826383` defines the native
  action and C19 tangent. This is the action authority; it is not a nonlinear
  beam theorem.
- LeanEhrenfestDerivation `2eb46302bfcd9a310312a8da2253eae2bb25d1e1`
  supplies `Ehrenfest.packet_recurrence` and the continuous torus spectrum.
  `Providers.lean` already compiles an application to the same field.
- LeanAiryDerivation `4edef5aa3b5ffb196af5de85ec268ece763d0d56`
  supplies `C19Airy.chartGate_angle_support`,
  `C19Airy.axisCharacter_on_lift`, and `C19Airy.chart_integral`.
  Their coordinate gate and chart integration may be reused; their cubic
  Airy phase and profile are incompatible with a Bessel angular average.
- `C19Bessel.four_beam_aperture_cone` at owner commit
  `b3cbbbfee6da54145a03f5d0b6a79b3c09a29722` gives a nonzero finite
  four-mode control, not a continuous annular spectrum.
- Mathlib's `Complex.besselJ` defines the standard function through a
  regularized hypergeometric series. Its Bessel integral identity is marked
  TODO. `J0Angular.lean` now supplies the exact full-angle identity, adapted
  with Apache-2.0 attribution from `eragasa/projectkoios-formal` commit
  `207ec22c82b8d550a66fc272617f1487dc418bf3` and its
  cited `naoki-cpp/LeanCondensedMatter` proof. The identity was compiled
  against the pinned Lean 4.37.0 environment; it has not yet been applied
  to the prepared C19 spectrum.
- The current `forwardRing` is broad: its certified radial width is
  `323/4096` against squared radius `325/4096`. Its chart product also does
  not establish uniform angular weight. An exact or small-error `J₀` claim
  cannot follow from the existing support theorem alone. A narrower,
  angularly controlled preparation and the missing Mathlib angular identity
  are separate proof obligations; neither may be replaced by a formal name.
- The renewed discovery call on 2026-12-31 encountered a missing
  `LeanWardIdentityDerivation` checkout in the former workspace registry,
  and a missing `LeanHiggsSelfCouplingDerivation` checkout in the staged
  workspace registry.
  This is a discovery coverage gap. The compatible Core, Ehrenfest and Airy
  declarations above were inspected directly, and the shared 4.37.0 research
  preflight passed.

## Required implications

1. **Passed:** use a torus chart and a smooth radial gate to produce a
   continuous, nonzero spectrum with a positive inner transverse radius and
   finite outer radius; prove support and positive spectral mass.
2. **Passed:** transfer that exact spectrum through the existing native
   recurrence and finite-aperture cone. The four-mode witness remains distinct.
3. **Passed as a standalone identity:** the exact angular integral equals
   `2π * Complex.besselJ 0`; `J0Local.lean` also proves the origin value,
   first derivative and quadratic coefficient. **Open for this beam:** prove
   the prepared spectrum's angular measure and radial/axial width error
   imply a quantitative J0 profile. Its support bounds alone do not imply
   angular uniformity.
4. **Passed for the uncut forward ring and the narrower ring:** `forwardRing_axis_smooth` certifies
   the axial selector's derivative, and `forwardRing_center_distance` applies
   the exact Ehrenfest identity and native group-velocity bound to the same
   nonzero spectrum. Its intensity center advances at least `n * dt / 100`.
   The finite-aperture result is a central-field bound, not a center theorem
   for the spatially cut preparation.

   The `forwardRing` has a nonzero point, positive spectral weight,
   transverse ring support, positive axial spectral sign, a proved group-
   velocity lower bound, and the finite-aperture native window. The
   earlier derivative scratch attempts are preserved outside the owner
   repository under `C19/Workspace/local/research/bessel/`; the successful
   derivative certificate is now in `ForwardRing.lean`.

   `narrowForwardRing (9/256)` adds a second radial taper to that same
   field. Lean proves it is nonzero, has a strict radial shell, occupies only
   the transverse chart plateaus, and retains the exact uncut-center motion
   and central finite-aperture window. Its certified squared transverse
   radius/width are `2981/2621440` and `421/2621440`. The taper does not
   by itself make angular weights uniform.

## Quantitative chart mismatch (2026-12-31)

`AngularMismatch.lean` now proves, for every occupied point of the exact
`narrowForwardRing (9/256)`, that the squared-radius difference between
the C19 Fourier chart and the sine-coordinate taper is at most
`(2/3) * (1/25)^4`. This follows from the fourth-order sine-square error
and the proved support, not from fitted data. The bound is about
`1.71e-6` in squared lattice momentum. It controls **radius coordinates**;
it does not bound the Jacobian of the sine-to-angle measure or establish
uniform angular weighting. The next theorem must compare the actual torus
Fourier integral with a radially weighted plane integral, then use the
already-proved full-angle J0 identity and a radial-width estimate.

The present result remains a free transverse tangent in external lattice
coordinates. It is not a nonlinear Maxwell beam or material detector result.

## Active integral bridge

The current proof target is the same `narrowForwardRing (9/256)` and its
`Ehrenfest.synthesis` Fourier integral. The closest compiled owner declarations
are `narrowForwardRing_transverse_chart_plateau`,
`narrowForwardRing_radial_sine_error`, and
`fullAngleCosineExponentialKernel_eq_besselJZero` at owner commit
`6813e8f8025dc897a6a011507082ce458ce98dcc` (C19Core pin
`0604380407f4bf6806e378802ae226bcc0826383`). The Airy provider's
`chart_integral` uses its pinned revision
`4edef5aa3b5ffb196af5de85ec268ece763d0d56`. Mathlib's
`intervalIntegral.integral_deriv_smul_comp'` and `Real.hasDerivAt_arcsin`
supply the one-dimensional substitution needed to compare the actual torus
measure with a radial sine-plane measure. These dependencies match the
action, Fourier chart and field type; the missing implication is the
two-dimensional substitution plus explicit Jacobian and phase bounds.
Discovery through `c19.py before` was attempted on 2026-12-31 but stopped
at a missing registered `LeanHiggsSelfCouplingDerivation` checkout; this is
a coverage gap, not an absence result.

`SineChartIntegral.lean` now proves the exact two-coordinate sine-chart
substitution, its reciprocal-square-root Jacobian, the explicit inverse-sine
phase error, and an integrated taper error for any nonnegative supported
taper. `BesselRadialBound.lean` proves a Lipschitz radial-width estimate for
the full-angle `J₀` kernel. These modules build with the shared Lean 4.37.0
compiler and unchanged C19Core pin. They are **intermediate lemmas**: the
generic taper has not yet been identified with the actual
`narrowForwardRing` Fourier integral after factoring the axial spectrum.
The required remaining sequence is: apply `C19Airy.chart_packet` to that
ring; factor the axial gate and transverse plateau; convert the finite
three-coordinate chart integral to an axial factor times a two-coordinate
angle integral; apply the exact sine substitution and prove the radial
taper is integrable and nonnegative; use polar change of variables and the
full-angle identity; then apply the radial-width and chart-error bounds.
No quantitative `J₀` profile theorem for the prepared ring is yet proved.

For the next exact prepared-integral bridge, the nearest provider statement is
`C19Airy.chart_packet` in Airy pin
`4edef5aa3b5ffb196af5de85ec268ece763d0d56`: it already rewrites the
same `Ehrenfest.packetAt` Fourier synthesis using the normalized torus chart.
`C19Airy.axisCharacter_on_lift` at that pin identifies each chart character
with its real angle. The owner `narrowForwardRing` and
`narrowForwardRing_transverse_chart_plateau` are at `4e711fb` (C19Core pin
`0604380407f4bf6806e378802ae226bcc0826383`). The source action, packet
field type, torus normalization and lattice units agree. I will import and
apply `chart_packet` directly to the prepared spectrum before any further
measure conversion; the missing implication is factorization of that exact
three-coordinate chart integral and its radial taper. Public provider search
is unavailable while DNS is down; the `c19.py before` run also stopped on
the registered but absent Higgs self-coupling checkout.

`PreparedRingChart.lean` now applies `C19Airy.chart_packet` directly to the
actual `narrowForwardRing` at its prepared layer. It exposes all spectral
factors on that chart, proves the radial factor is exactly
`sin(radians u 0)^2 + sin(radians u 1)^2`, shows every nonzero chart value
lies inside the finite Fourier box, and proves the transverse aperture
factors equal one on occupied points. The axial aperture and gate remain
explicit. The next implication is a supported three-coordinate integral
factorization, not another support estimate. It must restrict to the central
chart box before removing aperture factors: the radial sine taper alone has
remote torus aliases.

`IdealPolar.lean` now compiles an exact polar-coordinate formula for a radial
plane Fourier integral with both transverse site coordinates retained.
`ChartFactorization.lean` compiles the normalized chart measure's exact
axial/transverse product-integral identity using Mathlib's
`measurePreserving_piFinSuccAbove` and `integral_prod_mul`. These are still
general tools. The first missing prepared-ring theorem is an equality of its
literal chart integrand with a product of one transverse factor and one axial
factor; the chart factorization theorem can then be applied. A supported
transverse sine substitution and radial-width comparison follow that equality.

`PreparedIntegralFactor.lean` now closes that first missing theorem:
`prepared_ring_integrand_factors` is an all-chart-point factorization of the
actual narrow ring, and `prepared_ring_initial_integral_factors` is the exact
axial/transverse product of its prepared Fourier integral. The axial factor
keeps the original chart and forward gates; the transverse factor keeps both
chart gates and both radial tapers. The next open implication is to convert
the transverse `Fin 2` chart integral into a supported sine-plane integral,
then use `IdealPolar`, the `J₀` identity and radial-width bound. No prepared
ring `J₀` estimate is claimed yet.

`TransversePlane.lean` now proves that the actual transverse `Fin 2` chart
integral equals the ordinary product-measure integral over the centered
Brillouin square. The remaining conversion is to restrict that square to
the occupied narrow band, change both angle coordinates to sine coordinates
with the proved Jacobian, and compare the resulting radial taper to `J₀`.

For the support restriction, the closest owner declarations are
`narrowForwardRing_sine_shell`, `angle_sq_le_sine_sq`,
`narrowForwardRing_nonzero`, and `narrow_ring_chart_box_support` at owner
`52c7268`; the Airy provider's chart-gate support is at pinned revision
`4edef5aa3b5ffb196af5de85ec268ece763d0d56`. The planned implication
uses the nonzero axial component of the existing `narrowPoint` witness to
transfer occupied full-spectrum support to the transverse factor. It keeps
the same C19Core action, torus normalization and finite ring preparation.
The mandatory `c19.py before` was retried for this goal, but its index build
again stopped at the missing registered Higgs self-coupling checkout.

`TransverseSupport.lean` now proves that the actual transverse factor vanishes
outside a central `1/25` turn-coordinate square. It transfers the nonzero
prepared axial witness to the full-ring support theorem, then replaces the
restricted Brillouin measure by ordinary planar measure on that square.
`TransverseRadial.lean` proves the original chart gates equal one wherever the
actual radial taper is nonzero on the square. Its
`prepared_ring_initial_radial_square` theorem consequently identifies the
literal prepared native packet with an axial integral times a planar radial
taper integral. `prepared_radial_taper_angle_support` tightens the nonzero
taper support to `|2πv₀|,|2πv₁| ≤ 1/25`. These are exact identities for the
declared preparation, not an ideal-ring substitution.

The next required implication is to transfer that integral to angle and
sine coordinates, retain both Jacobians, and apply the existing radial polar,
full-angle `J₀`, radial-width, and chart-error lemmas to obtain one quantitative
profile bound for the same prepared packet. The final `J₀` estimate is still
open; the exact radial integral identity is the current highest bridge.

`RadialAnnulus.lean` identifies the declared taper as a function only of
the sine-plane radius squared. Its nonzero support lies strictly between
radii `1/32` and `9/256`, so every occupied radius is at most `1/512` from
the midpoint `17/512`. Applying the full-angle Bessel Lipschitz theorem gives
a pointwise `2π |R| / 512` finite-width error at transverse distance `R`.
This is the width component of the final profile budget. The remaining
integral bridge must carry the prepared torus integral through scaled angle
and sine coordinates, then integrate the chart and width errors against the
nonnegative taper. The latest `c19.py before` attempt again stopped at the
missing registered Higgs self-coupling checkout; relevant local declarations
were checked manually and compiled against the exact owner pins.

For the remaining integral bridge, the nearest checked owner declarations
are `prepared_ring_initial_radial_square` and
`prepared_radial_taper_angle_support` at owner `fe7b9ef` (with exact
C19Core/Airy/Ehrenfest pins above), plus `sine_chart_double_integral` and
`sine_chart_taper_integral_error` in the same owner. Mathlib at pinned
`b19a33db3379b26e9dd8e640ee93c4f0548fca0a` supplies
`MeasureTheory.integral_prod`, compact-set integrability and interval
scaling. The new implication first rewrites the actual planar set integral
as nested interval integrals, then scales turn coordinates to angles and
uses the existing exact sine substitution. The action, field type, lattice
units, prepared initial layer and torus normalization are unchanged. A new
`c19.py before` attempt for this exact goal stopped at the same missing
registered Higgs checkout, so public proof-search coverage is incomplete.

`TransverseFubini.lean` now uses compact support and Mathlib Fubini to turn
the actual transverse integral into nested interval integrals.
`AngleScaling.lean` proves the two exact `2π` rescalings, an angular support
theorem, a wide two-coordinate sine substitution with both Jacobians, and
`prepared_ring_initial_sine_chart`: the same native prepared packet is an
axial factor times that sine-plane integral. `SineWeightFacts.lean` through
`PreparedJ0Profile.lean` now complete the nonnegative-weight, chart-error,
polar, all-direction angular and finite-width steps. The final theorem
`prepared_native_ring_J0_profile` passed the guarded direct Lean check
against the exact 4.37.0 owner pins. No ideal ring replaces the prepared
spectrum. `prepared_radial_mass_pos` proves its radial coefficient is
strictly positive. A full Windows Lake build aborted with a scheduler stack
overflow before reporting a theorem error. Direct root compilation and the
all-declaration standard-axiom audit passed across all 33 modules. Hosted
owner CI and the LeanPool precheck remain release gates.

Hosted CI on the first profile commit lost contact with its runner during
`verify.py` after a flood of repeated legacy-import warnings. No Lean theorem
error appeared in the hosted job summary. The verification command now limits
Lake output to errors and the workflow bounds the Lean worker count to limit
parallel build memory. This changes verification resource use only; it does
not change the proof, action, or dependency pins. The new hosted run must pass
before the owner PR is merged. A bounded per-module build identified a
deterministic hosted stack overflow while compiling `AngularDirection`,
although the same module compiled in the guarded local toolchain and LeanPool
port. The hosted workflow now runs one Lean worker with a 2 GiB thread stack;
this is a verification-resource adjustment whose result must be checked.

## Accepted-port parity and owner gate repair (2027-01-01)

The reviewed owner source a77e4f92eca3e7e9e5972b2df236b1b31beca8f3 is pinned by LeanPool #1808, merged fbf01ce066ec3b7e3ff0f309e87827883aacaa0e. Both prior hosted owner runs failed at ForwardRing.lean line 88 (200,000-heartbeat whnf), with dependent private theorem unknown at line 110. The accepted source checks the same derivative using its module layout. Preserve the actual owner action, current API, original argument and stable-step conditions; separate character derivative, real argument derivative and smooth transition derivative into explicit small helper lemmas, and leave the owner verification settings intact. The actual pinned Airy Preparation.lean character_along and Aperture.lean chartAperture_smooth statements were inspected; both already available, so no Airy owner change or pin upgrade is required. The accepted Tau Ceti full-angle theorem is directly applicable at order zero with the same Mathlib revision; pin TauCeti 8da081f38942c3b2b4930ac863f772106d6ef9d8, preserve and audit the longer original independent proof. No new physical inference. Full exact-head hosted protection remains the verification gate; no local cache or new Lean install was requested.

Both 2335b1c hosted runs progressed past the previous ForwardRing heartbeat and completed the AngleScaling target, then ended with exit 143 during AngularDirection (no Lean theorem failure or heartbeat diagnostic in either run; job elapsed 14m41s and 17m01s, no workflow timeout setting). The exact root import graph reaches every one of the 33 existing owner modules. Relocate the shared full-angle kernel definition unchanged into its own small module, leaving the longer original angular-moment proof and the TauCeti specialization independently imported by the root. Build the full root closure once rather than invoking Lake for each individual target; retain exact expected-module equality and every compiled declaration's foundation audit. No workflow timeout, heartbeat setting, dependency pin or mathematical statement is changed by this performance repair.
