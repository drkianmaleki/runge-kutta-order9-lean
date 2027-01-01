/-
Task T13-T3 (track 13): T3: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs
Claim: Spec13.Member_T3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Spec13.Members
import RK.Extra.T3

set_option autoImplicit false

namespace T13_T3
open RK

-- BEGIN of the proposed text
/-- Proved in `RK/Extra/T3.lean`, the package of 19 December 2026. -/
theorem main : Spec13.Member_T3 := RK.T3.complete
-- END of the proposed text

end T13_T3
