import Std

namespace FiroozbakhtBound

theorem last_two_distinct (a b p q : Int)
    (h : a * (p - 1) * (q - 1) = b * (p + 1) * (q + 1)) :
    ((a - b) * p - (a + b)) * ((a - b) * q - (a + b)) = 4 * a * b := by
  have h' := congrArg ((a - b) * ·) h
  grind

theorem last_two_equal (a b p : Int)
    (h : a * p * (p - 1) = b * (p * p + p + 1)) :
    (2 * (a - b) * p - (a + b)) ^ 2 =
      (a + b) ^ 2 + 4 * (a - b) * b := by
  have h' := congrArg ((4 * (a - b)) * ·) h
  grind

#print axioms last_two_distinct
#print axioms last_two_equal

end FiroozbakhtBound
