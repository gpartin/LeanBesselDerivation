/-
Original owner code: Copyright (c) 2026 Greg Partin (MIT).
This short order-zero specialization follows the accepted LeanPool #1808
source (8a69859df763a9b4ed3b5c46ef8543b108f04518); the adapted LeanPool
file carries an Apache-2.0 notice. See THIRD_PARTY_NOTICES.md.
-/
module

public import LeanBesselDerivation.J0Angular
public import TauCeti.Analysis.SpecialFunctions.Bessel.J.Basic
import Mathlib.Tactic

/-! # Order-zero specialization of the pinned Tau Ceti Bessel integral

The independent, longer angular-moment proof remains in J0Angular and is
still part of the audited owner library. The native ring proof can reuse
the same pinned full-angle theorem as its accepted LeanPool port.
-/

@[expose] public section
open MeasureTheory
open scoped Interval
namespace C19Bessel

/-- The pinned full-angle Bessel theorem specialized to real argument and order zero. -/
theorem fullAngleCosineExponentialKernel_eq_besselJZero_viaTauCeti (z : ℝ) :
    fullAngleCosineExponentialKernel z =
      ((2 * Real.pi : ℝ) : ℂ) * Complex.besselJ 0 (z : ℂ) := by
  have h := Complex.integral_zero_two_pi_exp_I_mul_cos_mul_exp (z : ℂ) (0 : ℤ)
  simp only [Int.cast_zero, zero_mul, Complex.exp_zero, mul_one, zpow_zero] at h
  unfold fullAngleCosineExponentialKernel
  calc
    (∫ θ : ℝ in (0 : ℝ)..(2 * Real.pi),
        Complex.exp (Complex.I * (((z * Real.cos θ : ℝ) : ℂ)))) =
      ∫ θ : ℝ in (0 : ℝ)..(2 * Real.pi),
        Complex.exp (Complex.I * (z : ℂ) * (Real.cos θ : ℂ)) := by
          congr 1
          funext θ
          congr 1
          push_cast
          ring
    _ = ((2 * Real.pi : ℝ) : ℂ) * Complex.besselJ 0 (z : ℂ) := by
      convert h using 1
      push_cast
      ring

end C19Bessel
