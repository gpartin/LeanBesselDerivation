import LeanBesselDerivation

open Lean Elab Command

run_cmd do
  let env ← getEnv
  for i in [:env.header.moduleNames.size] do
    let mod := env.header.moduleNames[i]!
    if Name.isPrefixOf `LeanBesselDerivation mod then
      logInfo m!"AUDITED_MODULE {mod}"
      for decl in env.header.moduleData[i]!.constNames do
        let some info := env.find? decl | throwError "Missing declaration {decl}"
        if info.isUnsafe then throwError "Unsafe production declaration {decl}"
        for ax in ← Lean.collectAxioms decl do
          unless ax == ``propext || ax == ``Classical.choice || ax == ``Quot.sound do
            throwError "Unexpected axiom {ax} in {decl}"
  logInfo "C19_BESSEL_AUDIT_PASS"


#check C19Bessel.native_annular_profile_window
#check C19Bessel.native_annular_packet_runs_freely
#check C19Bessel.native_transverse_ring_window
#check C19Bessel.finite_aperture_domain
#check C19Bessel.central_aperture_transverse_ring_window
#check C19Bessel.four_turn_transverse_radius
#check C19Bessel.four_beam_nonzero
#check C19Bessel.four_beam_native_step
#check C19Bessel.four_beam_aperture_cone
#check C19Bessel.ringWitness_nonzero
#check C19Bessel.ringWitness_support
#check C19Bessel.ringWitness_spectral_mass_positive
#check C19Bessel.ringWitness_native_window
#check C19Bessel.ringWitness_central_aperture_window
#check C19Bessel.forward_band_center_distance
#check C19Bessel.forward_band_strict_travel
#check C19Bessel.smoothRing_axis_smooth
#check C19Bessel.forwardRing_nonzero
#check C19Bessel.forwardRing_axial_support
#check C19Bessel.forwardRing_velocity_lower
#check C19Bessel.forwardRing_axis_smooth
#check C19Bessel.forwardRing_center_distance
#check C19Bessel.forwardRing_strict_travel
#check C19Bessel.forwardRing_central_aperture_window
#check C19Bessel.j0_origin
#check C19Bessel.j0_second_deriv_origin
#check C19Bessel.fullAngleCosineExponentialKernel_eq_besselJZero
#check C19Bessel.fullAngleCosineExponentialKernel_eq_besselJZero_viaTauCeti
#check C19Bessel.narrowForwardRing_nonzero
#check C19Bessel.narrowForwardRing_ring_support
#check C19Bessel.narrowForwardRing_center_distance
#check C19Bessel.narrowForwardRing_central_aperture_window
#check C19Bessel.sine_sq_fourth_order
#check C19Bessel.narrowForwardRing_radial_sine_error
#check C19Bessel.prepared_native_ring_J0_profile
#check C19Bessel.prepared_radial_mass_pos
#print axioms C19Bessel.native_annular_profile_window
#print axioms C19Bessel.native_transverse_ring_window
#print axioms C19Bessel.central_aperture_transverse_ring_window
#print axioms C19Bessel.four_beam_aperture_cone
#print axioms C19Bessel.ringWitness_central_aperture_window
#print axioms C19Bessel.forward_band_center_distance
#print axioms C19Bessel.forward_band_strict_travel
#print axioms C19Bessel.smoothRing_axis_smooth
#print axioms C19Bessel.forwardRing_nonzero
#print axioms C19Bessel.forwardRing_axial_support
#print axioms C19Bessel.forwardRing_velocity_lower
#print axioms C19Bessel.forwardRing_center_distance
#print axioms C19Bessel.forwardRing_strict_travel
#print axioms C19Bessel.forwardRing_central_aperture_window
#print axioms C19Bessel.fullAngleCosineExponentialKernel_eq_besselJZero
#print axioms C19Bessel.fullAngleCosineExponentialKernel_eq_besselJZero_viaTauCeti
#print axioms C19Bessel.narrowForwardRing_central_aperture_window
#print axioms C19Bessel.narrowForwardRing_radial_sine_error
#print axioms C19Bessel.prepared_native_ring_J0_profile
#print axioms C19Bessel.prepared_radial_mass_pos

