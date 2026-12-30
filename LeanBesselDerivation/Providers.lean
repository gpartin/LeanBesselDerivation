import LeanAiryDerivation.RootApprox
import LeanAiryDerivation.Chart

/-! The imported recurrence and root bound are used at their exact pinned types. -/
namespace C19Bessel

#check Ehrenfest.packet_recurrence
#check C19Airy.chart_packet
#check C19Airy.native_parabolic_root

theorem root_budget_from_c19
    (dt r : ℝ) (ht : 0 < dt) (hd : dt ≤ 1/25)
    (hr : 0 ≤ r) (u : Fin 3 → ℝ)
    (hu : ∀ a, |Ehrenfest.radians u a| ≤ r) :
    ‖Ehrenfest.timeRoot dt (Ehrenfest.energySq (Ehrenfest.toTorus u)) -
      Ehrenfest.timeRoot dt (Ehrenfest.energySq (Ehrenfest.toTorus 0)) *
        C19Airy.phase (-C19Airy.parabolicAngle dt u)‖ ≤
      3*dt*r*C19Airy.velocityBudget dt r := by
  exact C19Airy.native_parabolic_root dt r ht hd hr u hu

end C19Bessel
