/- GT-3112: Integer reflection coordinates, proof draft. -/
namespace IntegerReflectionCoordinates
theorem sum_difference_reconstruction (a b : Nat) (h : a ≤ b) :
    (a+b-(b-a))/2 = a ∧ (a+b+(b-a))/2 = b := by omega
theorem difference_of_squares (a b : Int) :
    (a+b)*(a+b)-(b-a)*(b-a)=4*a*b := by
  calc
    (a+b)*(a+b)-(b-a)*(b-a) = 4*(a*b) := by
      simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_comm b a]
      omega
    _ = 4*a*b := by rw [Int.mul_assoc]
theorem coordinate_parity (a b : Nat) (h : a ≤ b) :
    (a+b)%2=(b-a)%2 := by omega
#print axioms sum_difference_reconstruction
#print axioms difference_of_squares
#print axioms coordinate_parity
end IntegerReflectionCoordinates
