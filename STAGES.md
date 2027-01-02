# Bessel-beam derivation plan

## Finish line

Start with the unchanged V3.7 C19 action and its free transverse tangent.
Prepare one finite angular-spectrum beam, prove its exact centered-step
evolution, and bound the change of its transverse profile over a stated finite
propagation window. Relate the low-momentum profile to the order-zero Bessel
angular average. An ideal infinite-energy, indefinitely nondiffracting beam is
not the finite preparation claimed here.

## Proof discovery and reuse

The C19Workspace `before NEW` search on 2026-12-29 found no direct Bessel
certificate in 60 local checkouts. The public refresh failed because DNS could
not resolve github.com; the last public snapshot is a coverage gap, not an
absence theorem. The closest compatible providers are:

- C19Core `0604380407f4bf6806e378802ae226bcc0826383`: unchanged native
  action and centered update.
- LeanEhrenfestDerivation `2eb46302bfcd9a310312a8da2253eae2bb25d1e1`:
  `Ehrenfest.packet_recurrence`, the free transverse packet's exact recurrence.
- LeanAiryDerivation `4edef5aa3b5ffb196af5de85ec268ece763d0d56`:
  `C19Airy.chart_packet` and `C19Airy.native_parabolic_root`. Its cubic-phase
  Airy preparation is not a Bessel preparation.
- LeanGouyDerivation `a6082140987fd584486a8356abcd3ffc55a44de7`:
  Gaussian chart and carrier-relative readout. This is a comparison only; a
  Gaussian spectrum is not an annular spectrum.
- LeanMoshinskyDerivation `7377f0b6339c162465942cb3a3fd36e4ec5dd297`:
  finite aperture error on a different shutter geometry. Do not transfer its
  bound to the annular beam without proving an application.
- LeanStressEnergyDerivation `fafdcd9bffcc3a0e0457168619d78bc5fb8c193c`:
  `StressEnergy.c19_pair_finite_domain` supplies the finite-site full-action
  cone pattern. Its `Fintype Site` assumption does not apply directly to the
  infinite-lattice free transverse packet here. `FiniteAperture.lean` proves
  the corresponding scalar tangent cone without importing incompatible data.

## Required gates

1. Compile `#check` and an actual application of the pinned Airy/Ehrenfest
   packet results in this consumer.
2. Prove exact C19 evolution for the same angular-spectrum initial data at
   every integer tick, without replacing the native dispersion.
3. Derive the common low-momentum carrier phase for a narrow annulus and a
   quantitative bound from the native root, aperture width and time window.
4. Identify the angular average with the order-zero Bessel profile, including
   an explicit normalization and a finite angular-sampling error if sampled.
5. State the finite-distance central-profile result, limits and counterchecks.
   Run owner verification and a declaration/axiom audit before publication.

No gate may be reported as the whole derivation until its statement connects
the same prepared field, native update, and measured profile.

## Research checkpoint (2026-12-31; verified on shared Lean 4.37.0)

This compatibility branch carries the unchanged research proof sources from `42bc7d267cecf265f74f02bb08db70582bf8d00e` onto the shared Lean 4.37.0 dependency lock. The checkpoints below describe the original research verification; the shared-version replay is governed by hosted CI.

1. **Passed:** imported `#check` and compiled provider application.
2. **Passed in the free transverse tangent:** `exact_native_shell_history`.
3. **Passed conditionally:** `native_transverse_ring_window`, with separate
   radial and axial widths and a sitewise finite-tick bound. The support
   hypothesis is discharged by the later nonzero continuous witnesses.
4. **Passed conditionally for a finite spatial aperture:**
   `finite_aperture_domain` and `central_aperture_transverse_ring_window`
   transfer the bound to both initial layers cut to a finite box. Standard
   Bessel `J₀` identification remains open. Longitudinal intensity-center
   motion is now proved for the uncut forward ring, not for the cut packet.
5. **Passed for a separate finite-mode control:** `four_turn_transverse_radius`,
   `four_turn_axial_carrier`, `four_beam_nonzero`, `four_beam_native_step`, and
   `four_beam_aperture_cone` establish a nonzero four-direction ring with exact
   C19 evolution and finite-aperture causal agreement. A finite set of modes
   is not a continuous annular spectrum and does not prove a `J₀` profile.
6. **Passed for a nonzero continuous annulus:** `ringWitness_nonzero`,
   `ringWitness_support`, and `ringWitness_spectral_mass_positive` certify one
   smooth torus spectrum on an explicit positive-inner-radius annulus.
   `ringWitness_native_window` and `ringWitness_central_aperture_window`
   transfer the native tick and finite spatial-aperture bounds to this exact
   nonzero field. Its broad annulus is not a narrow J0 approximation, and its
   axial band is centered at zero.
7. **Partial:** proof audit passes; physical and publication claim boundaries
   are recorded in `RED_TEAM.md`.
8. **Passed conditionally:** `forward_band_center_distance` and
   `forward_band_strict_travel` derive an exact positive axial center-distance
   bound from the native Ehrenfest identity for any nonzero smooth spectrum
   with a verified one-sided velocity band. The current `ringWitness` has no
   proved one-sided axial band. These theorems do not establish that this
   particular annular preparation travels.
9. **Passed for the uncut forward ring:** `forwardRing_nonzero`,
   `forwardRing_ring_support`, `forwardRing_axial_support`,
   `forwardRing_velocity_lower`, and `forwardRing_central_aperture_window`
   certify a nonzero continuous annulus with positive axial native group
   velocity and a finite native aperture window. `forwardRing_axis_smooth`,
   `forwardRing_center_distance`, and `forwardRing_strict_travel` certify an
   exact positive intensity-center displacement for this same uncut field.
   The spatially cut field has a central-value bound, not a center-motion
   theorem. Standard `J₀` identification remains open.
10. **Passed for the narrower uncut ring:** `narrowForwardRing_nonzero`,
    `narrowForwardRing_ring_support`, `narrowForwardRing_center_distance`,
    and `narrowForwardRing_central_aperture_window` certify the same
    preparation's nonzero spectrum, tighter shell, positive center travel,
    and central finite-aperture field window. Angular uniformity is open.
11. **Passed for the mathematical kernel only:**
    `fullAngleCosineExponentialKernel_eq_besselJZero` proves the exact
    full-angle `J₀` identity. The owner proof still needs a theorem relating
    the actual torus spectrum and its angular weighting to that kernel, with
    explicit radial and axial error. That is the first remaining scientific
    gate before a completed Bessel-profile claim or LeanPool submission.
12. **Passed for the occupied-ring radius chart:**
    `narrowForwardRing_radial_sine_error` bounds the squared-radius mismatch
    by `(2/3) * (1/25)^4`. This does not yet transfer the torus measure to a
    uniform angular measure. The actual Fourier-to-J0 profile theorem is
    still open.
13. **Passed for general integral tools, not yet the prepared profile:**
    `sine_chart_double_integral` retains both sine-coordinate Jacobians;
    `sine_chart_taper_integral_error` bounds the integrated chart and phase
    errors for a nonnegative supported taper; `full_angle_kernel_lipschitz`
    and `besselJZero_radial_lipschitz` control radial-width error. The actual
    `narrowForwardRing` packet has not yet been reduced to this taper
    integral. Thus the Bessel-profile gate and LeanPool readiness stay open.
14. **Passed for the actual prepared chart and occupied support:**
    `narrow_ring_initial_chart`, `radialSinSq_on_lift`,
    `narrow_ring_exact_chart_factors`, `narrow_ring_chart_box_support`, and
    `narrow_ring_transverse_aperture_on_support` connect the prepared spectrum
    to the normalized chart, literal sine radius, finite support box, and
    transverse gate plateau. The three-coordinate integral still needs
    factorization and a supported polar change of variables.
15. **Passed as general integral lemmas:** `ideal_radial_plane_polar` converts
    a radial plane integral to polar coordinates with both transverse site
    coordinates; `chart_integral_axial_transverse_factor` splits a factored
    chart integral into axial and transverse integrals. Their hypotheses
    have not yet been discharged for the prepared ring's literal integrand.
16. **Passed for the actual prepared axial/transverse split:**
    `prepared_ring_integrand_factors` proves the literal chart integrand is
    a product at every point, including zeros and remote aliases.
    `prepared_ring_initial_integral_factors` proves the full initial ring
    Fourier integral is the product of its exact axial and transverse
    integrals. The transverse conversion and `J₀` error are closed in stage 18.
17. **Passed for the actual transverse product measure:**
    `prepared_transverse_pair_integral` carries the exact prepared
    transverse factor from the `Fin 2` chart measure to the ordinary
    product measure on the centered Brillouin square. The support
    restriction, sine substitution and `J₀` error are closed in stage 18.
18. **Passed for the initial prepared ring:**
    `prepared_native_ring_J0_profile` connects the literal narrow-forward-ring
    packet to an all-direction `J₀` profile. It retains the axial factor,
    both `2π` chart factors, the finite-width radial mass and two explicit
    error budgets: the sine-chart Jacobian/phase error and the `1/512`
    radial halfwidth error. It concerns the uncut initial packet. Later-time
    `J₀` persistence, a cut-packet center theorem and a fully coupled
    Maxwell beam remain open.
