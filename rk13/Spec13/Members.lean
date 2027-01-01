/-
Spec13/Members.lean
==================
What is claimed about the 18 named members with 13 stages, and about S1 with the pair parameters that the
pipeline certified on 5 December 2026 (`S1cert`). One claim per entry, each a named proposition, so that the judge
can compare a theorem with it.

This file holds definitions only. The words it uses (`CertifiedMember`, `PairsByFormula`, `AllFailAt`) are defined in
`RK/Pairs.lean`, `RK/Formulas.lean` and `RK/Defs.lean`, and the numbers in `RK/Data/<tag>.lean`.
-/
import RK.Pairs
import RK.Formulas
import RK.Data.S1
import RK.Data.S1cert
import RK.Data.EQ1
import RK.Data.W2
import RK.Data.S6
import RK.Data.N1
import RK.Data.T1
import RK.Data.T2
import RK.Data.T3
import RK.Data.H1
import RK.Data.H2
import RK.Data.H2eq
import RK.Data.DT1
import RK.Data.R4
import RK.Data.X4
import RK.Data.C4
import RK.Data.E5
import RK.Data.R5
import RK.Data.X5

namespace Spec13

/--
Everything that is claimed about one entry.

* `M`, with nodes `c`, is an explicit method with 13 stages and of order exactly 9. With the weights `bhat97` it is a
  9(7) pair on the same stages. `N` is `M` with one more stage, which its weights do not use; with the weights
  `bhat98` it is a 9(8) pair on 14 stages. (`CertifiedMember`, which also says that the embedded weights fail every
  condition of the next order.)
* Both pairs are what the closed formulas give for the parameters `t`, `xi`, `alpha`, `lam`. (`PairsByFormula`)
* `M` fails every one of the 719 conditions of order 10. (`AllFailAt M 10`)
-/
def MemberClaim (M : RK.Tableau) (c bhat97 : List Rat) (N : RK.Tableau) (c14 bhat98 : List Rat)
    (t xi alpha lam : Rat) : Prop :=
  RK.CertifiedMember M c bhat97 N c14 bhat98 ∧
  RK.PairsByFormula M bhat97 N bhat98 t xi alpha lam ∧
  RK.AllFailAt M 10

/-- The claim about the entry S1. -/
def Member_S1 : Prop :=
  MemberClaim RK.S1.member.tableau RK.S1.member.c RK.S1.pair97.bhat RK.S1.pair98.tableau RK.S1.pair98.c
    RK.S1.pair98.bhat RK.S1.param.t RK.S1.param.xi RK.S1.param.alpha RK.S1.param.lam

/-- The claim about the entry S1cert. -/
def Member_S1cert : Prop :=
  MemberClaim RK.S1cert.member.tableau RK.S1cert.member.c RK.S1cert.pair97.bhat RK.S1cert.pair98.tableau RK.S1cert.pair98.c
    RK.S1cert.pair98.bhat RK.S1cert.param.t RK.S1cert.param.xi RK.S1cert.param.alpha RK.S1cert.param.lam

/-- The claim about the entry EQ1. -/
def Member_EQ1 : Prop :=
  MemberClaim RK.EQ1.member.tableau RK.EQ1.member.c RK.EQ1.pair97.bhat RK.EQ1.pair98.tableau RK.EQ1.pair98.c
    RK.EQ1.pair98.bhat RK.EQ1.param.t RK.EQ1.param.xi RK.EQ1.param.alpha RK.EQ1.param.lam

/-- The claim about the entry W2. -/
def Member_W2 : Prop :=
  MemberClaim RK.W2.member.tableau RK.W2.member.c RK.W2.pair97.bhat RK.W2.pair98.tableau RK.W2.pair98.c
    RK.W2.pair98.bhat RK.W2.param.t RK.W2.param.xi RK.W2.param.alpha RK.W2.param.lam

/-- The claim about the entry S6. -/
def Member_S6 : Prop :=
  MemberClaim RK.S6.member.tableau RK.S6.member.c RK.S6.pair97.bhat RK.S6.pair98.tableau RK.S6.pair98.c
    RK.S6.pair98.bhat RK.S6.param.t RK.S6.param.xi RK.S6.param.alpha RK.S6.param.lam

/-- The claim about the entry N1. -/
def Member_N1 : Prop :=
  MemberClaim RK.N1.member.tableau RK.N1.member.c RK.N1.pair97.bhat RK.N1.pair98.tableau RK.N1.pair98.c
    RK.N1.pair98.bhat RK.N1.param.t RK.N1.param.xi RK.N1.param.alpha RK.N1.param.lam

/-- The claim about the entry T1. -/
def Member_T1 : Prop :=
  MemberClaim RK.T1.member.tableau RK.T1.member.c RK.T1.pair97.bhat RK.T1.pair98.tableau RK.T1.pair98.c
    RK.T1.pair98.bhat RK.T1.param.t RK.T1.param.xi RK.T1.param.alpha RK.T1.param.lam

/-- The claim about the entry T2. -/
def Member_T2 : Prop :=
  MemberClaim RK.T2.member.tableau RK.T2.member.c RK.T2.pair97.bhat RK.T2.pair98.tableau RK.T2.pair98.c
    RK.T2.pair98.bhat RK.T2.param.t RK.T2.param.xi RK.T2.param.alpha RK.T2.param.lam

/-- The claim about the entry T3. -/
def Member_T3 : Prop :=
  MemberClaim RK.T3.member.tableau RK.T3.member.c RK.T3.pair97.bhat RK.T3.pair98.tableau RK.T3.pair98.c
    RK.T3.pair98.bhat RK.T3.param.t RK.T3.param.xi RK.T3.param.alpha RK.T3.param.lam

/-- The claim about the entry H1. -/
def Member_H1 : Prop :=
  MemberClaim RK.H1.member.tableau RK.H1.member.c RK.H1.pair97.bhat RK.H1.pair98.tableau RK.H1.pair98.c
    RK.H1.pair98.bhat RK.H1.param.t RK.H1.param.xi RK.H1.param.alpha RK.H1.param.lam

/-- The claim about the entry H2. -/
def Member_H2 : Prop :=
  MemberClaim RK.H2.member.tableau RK.H2.member.c RK.H2.pair97.bhat RK.H2.pair98.tableau RK.H2.pair98.c
    RK.H2.pair98.bhat RK.H2.param.t RK.H2.param.xi RK.H2.param.alpha RK.H2.param.lam

/-- The claim about the entry H2eq. -/
def Member_H2eq : Prop :=
  MemberClaim RK.H2eq.member.tableau RK.H2eq.member.c RK.H2eq.pair97.bhat RK.H2eq.pair98.tableau RK.H2eq.pair98.c
    RK.H2eq.pair98.bhat RK.H2eq.param.t RK.H2eq.param.xi RK.H2eq.param.alpha RK.H2eq.param.lam

/-- The claim about the entry DT1. -/
def Member_DT1 : Prop :=
  MemberClaim RK.DT1.member.tableau RK.DT1.member.c RK.DT1.pair97.bhat RK.DT1.pair98.tableau RK.DT1.pair98.c
    RK.DT1.pair98.bhat RK.DT1.param.t RK.DT1.param.xi RK.DT1.param.alpha RK.DT1.param.lam

/-- The claim about the entry R4. -/
def Member_R4 : Prop :=
  MemberClaim RK.R4.member.tableau RK.R4.member.c RK.R4.pair97.bhat RK.R4.pair98.tableau RK.R4.pair98.c
    RK.R4.pair98.bhat RK.R4.param.t RK.R4.param.xi RK.R4.param.alpha RK.R4.param.lam

/-- The claim about the entry X4. -/
def Member_X4 : Prop :=
  MemberClaim RK.X4.member.tableau RK.X4.member.c RK.X4.pair97.bhat RK.X4.pair98.tableau RK.X4.pair98.c
    RK.X4.pair98.bhat RK.X4.param.t RK.X4.param.xi RK.X4.param.alpha RK.X4.param.lam

/-- The claim about the entry C4. -/
def Member_C4 : Prop :=
  MemberClaim RK.C4.member.tableau RK.C4.member.c RK.C4.pair97.bhat RK.C4.pair98.tableau RK.C4.pair98.c
    RK.C4.pair98.bhat RK.C4.param.t RK.C4.param.xi RK.C4.param.alpha RK.C4.param.lam

/-- The claim about the entry E5. -/
def Member_E5 : Prop :=
  MemberClaim RK.E5.member.tableau RK.E5.member.c RK.E5.pair97.bhat RK.E5.pair98.tableau RK.E5.pair98.c
    RK.E5.pair98.bhat RK.E5.param.t RK.E5.param.xi RK.E5.param.alpha RK.E5.param.lam

/-- The claim about the entry R5. -/
def Member_R5 : Prop :=
  MemberClaim RK.R5.member.tableau RK.R5.member.c RK.R5.pair97.bhat RK.R5.pair98.tableau RK.R5.pair98.c
    RK.R5.pair98.bhat RK.R5.param.t RK.R5.param.xi RK.R5.param.alpha RK.R5.param.lam

/-- The claim about the entry X5. -/
def Member_X5 : Prop :=
  MemberClaim RK.X5.member.tableau RK.X5.member.c RK.X5.pair97.bhat RK.X5.pair98.tableau RK.X5.pair98.c
    RK.X5.pair98.bhat RK.X5.param.t RK.X5.param.xi RK.X5.param.alpha RK.X5.param.lam

end Spec13
