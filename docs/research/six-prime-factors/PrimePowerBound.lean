import Std

namespace FiroozbakhtBound

def geom (p : Nat) : Nat → Nat
  | 0 => 1
  | e + 1 => 1 + p * geom p e

theorem geom_telescopes (p e : Nat) (hp : 0 < p) :
    (p - 1) * geom p e + 1 = p ^ (e + 1) := by
  induction e with
  | zero => simp [geom]; omega
  | succ e ih =>
      simp only [geom, Nat.mul_add, Nat.mul_one]
      have h := congrArg (p * ·) ih
      rw [Nat.mul_add, Nat.mul_one] at h
      rw [Nat.pow_succ, Nat.mul_comm (p ^ (e + 1)) p, ← h]
      rw [← Nat.mul_assoc, Nat.mul_comm (p - 1) p, Nat.mul_assoc]
      omega

#print axioms geom_telescopes

end FiroozbakhtBound
