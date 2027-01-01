/-
Task T13-R5 (track 13): R5: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs
Claim: Spec13.Member_R5
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Spec13.Members
import RK.Extra.R5

set_option autoImplicit false

namespace T13_R5
open RK

-- BEGIN of the proposed text
/-- Proved in `RK/Extra/R5.lean`, the package of 19 December 2026. -/
theorem main : Spec13.Member_R5 := RK.R5.complete
-- END of the proposed text

end T13_R5
