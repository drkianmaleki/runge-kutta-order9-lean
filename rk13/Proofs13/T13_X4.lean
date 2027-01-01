/-
Task T13-X4 (track 13): X4: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs
Claim: Spec13.Member_X4
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Spec13.Members
import RK.Extra.X4

set_option autoImplicit false

namespace T13_X4
open RK

-- BEGIN of the proposed text
/-- Proved in `RK/Extra/X4.lean`, the package of 19 December 2026. -/
theorem main : Spec13.Member_X4 := RK.X4.complete
-- END of the proposed text

end T13_X4
