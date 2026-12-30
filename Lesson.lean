import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace ExampleLab
/- Discrete zoom and dyadic-cover arithmetic. -/
theorem depth (m k : ℕ) (hm : m ≤ k*k) (hk : k ≤ m) :
    2^(m-k)*(2:ℕ)^(k*k-m) = 2^(k*k-k) := by
  rw [← pow_add]
  congr 1
  omega

theorem telescope (k : ℝ) (hk : 0 < k) :
    1/(k*(k+1)) = 1/k-1/(k+1) := by field_simp; ring

theorem budget (m : ℕ) :
    ∑ j ∈ Finset.range m, (1:ℝ)/(((j:ℝ)+1)*(j+2)) = 1-1/((m:ℝ)+1) := by
  induction m with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    push_cast
    have t := telescope ((n:ℝ)+1) (by positivity)
    rw [show (n:ℝ)+1+1 = n+2 by ring] at t
    rw [t]
    rw [show (n:ℝ)+1+1 = n+2 by ring]
    ring

theorem concentration (a b t : ℝ) (hb : 0 < b) (h : t*b ≤ a) :
    t ≤ a/b := (le_div_iff₀ hb).mpr h

theorem scale_cost (k s n e : ℕ) (h : e+s ≤ n) :
    k*s+k*e ≤ k*n := by
  rw [← Nat.left_distrib, Nat.add_comm]
  exact Nat.mul_le_mul_left k h

theorem camera : (2:ℕ)^(4*4-4)+1 = 4097 := by norm_num
end ExampleLab
#print axioms ExampleLab.depth
#print axioms ExampleLab.telescope
#print axioms ExampleLab.budget
#print axioms ExampleLab.concentration
#print axioms ExampleLab.scale_cost
#print axioms ExampleLab.camera
