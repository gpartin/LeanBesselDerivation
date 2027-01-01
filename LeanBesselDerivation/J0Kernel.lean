/-
Copyright (c) 2026 Eugene Joseph M. Ragasa.
SPDX-License-Identifier: Apache-2.0
Author: Eugene Joseph M. Ragasa
Source proof author: naok1
The shared kernel definition is relocated unchanged from J0Angular.lean,
which preserves the complete source notices and the independent proof.
-/
module

public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Complex

/-! # Shared full-angle cosine kernel -/

@[expose] public section
open MeasureTheory
open scoped Interval
namespace C19Bessel

/-- `BG-SPECIAL-DEF-001`: the full-angle exponential cosine kernel. -/
noncomputable def fullAngleCosineExponentialKernel (z : ℝ) : ℂ :=
  ∫ θ : ℝ in (0 : ℝ)..(2 * Real.pi),
    Complex.exp (Complex.I * (((z * Real.cos θ : ℝ) : ℂ)))

end C19Bessel
