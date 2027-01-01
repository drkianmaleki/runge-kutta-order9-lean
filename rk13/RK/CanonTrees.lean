/-
RK/CanonTrees.lean
==================
The rooted trees with at most 10 vertices, each once, and the proof that the table is complete.

The table below was printed by Lean from the definitions in `RK/Canon.lean`. It does not have to be
trusted: `closed10` has the kernel confirm that it is closed in the sense of `RK/Canon.lean`, and
from that `covers9` and `covers10` follow by the theorem `covers_of_closed` proved there.
The lengths 486 and 1205 are the known numbers of rooted trees with at most 9 and at most 10 vertices.
-/
import RK.Canon

set_option maxHeartbeats 0
set_option maxRecDepth 100000

namespace RK
open BTree

/-- The canonical forms of the rooted trees with 1, 2, ..., 10 vertices: one search tree per level. -/
def canonTable : List Trie := [
  -- 1 vertex: 1 tree
  .tip (.leaf),
  -- 2 vertices: 1 tree
  .tip (.graft .leaf .leaf),
  -- 3 vertices: 2 trees
  .node
   (.node
    (.node
     (.tip (.graft .leaf (.graft .leaf .leaf)))
     (.tip (.graft (.graft .leaf .leaf) .leaf)))
    (.empty))
   (.empty),
  -- 4 vertices: 4 trees
  .node
   (.node
    (.node
     (.node
      (.tip (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))
      (.node
       (.tip (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))
       (.tip (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
     (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
    (.empty))
   (.empty),
  -- 5 vertices: 9 trees
  .node
   (.node
    (.node
     (.node
      (.node
       (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
       (.node
        (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
        (.node
         (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
         (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
      (.node
       (.node
        (.empty)
        (.node
         (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
         (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
       (.node
        (.node
         (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))
         (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))
        (.empty))))
     (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))
    (.empty))
   (.empty),
  -- 6 vertices: 20 trees
  .node
   (.node
    (.node
     (.node
      (.node
       (.node
        (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
        (.node
         (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
         (.node
          (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
          (.node
           (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))
           (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
       (.node
        (.node
         (.empty)
         (.node
          (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
          (.node
           (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))
           (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
        (.node
         (.node
          (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))
          (.node
           (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))
           (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
         (.node
          (.node
           (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))
           (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
          (.empty)))))
      (.node
       (.node
        (.empty)
        (.node
         (.node
          (.empty)
          (.node
           (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))
           (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
         (.node
          (.node
           (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))
           (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
          (.empty))))
       (.node
        (.node
         (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))
         (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
        (.empty))))
     (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))
    (.empty))
   (.empty),
  -- 7 vertices: 48 trees
  .node
   (.node
    (.node
     (.node
      (.node
       (.node
        (.node
         (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
         (.node
          (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
          (.node
           (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
           (.node
            (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
            (.node
             (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
             (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))))
        (.node
         (.node
          (.empty)
          (.node
           (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
           (.node
            (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
            (.node
             (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
             (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))))
         (.node
          (.node
           (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
           (.node
            (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
            (.node
             (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
             (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
          (.node
           (.node
            (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
            (.node
             (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
             (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
           (.node
            (.node
             (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
             (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
            (.empty))))))
       (.node
        (.node
         (.empty)
         (.node
          (.node
           (.empty)
           (.node
            (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
            (.node
             (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
             (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
          (.node
           (.node
            (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
            (.node
             (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
             (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
           (.node
            (.node
             (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
             (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
            (.empty)))))
        (.node
         (.node
          (.node
           (.empty)
           (.node
            (.empty)
            (.node
             (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
             (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
          (.node
           (.node
            (.empty)
            (.node
             (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
             (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
           (.node
            (.node
             (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
             (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
            (.empty))))
         (.node
          (.node
           (.node
            (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf))))
            (.node
             (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))))
             (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
           (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
          (.empty)))))
      (.node
       (.node
        (.empty)
        (.node
         (.node
          (.empty)
          (.node
           (.node
            (.empty)
            (.node
             (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))
             (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
           (.node
            (.node
             (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
             (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
            (.empty))))
         (.node
          (.node
           (.node
            (.empty)
            (.node
             (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)))
             (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
           (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
          (.empty))))
       (.node
        (.node
         (.node
          (.empty)
          (.node
           (.empty)
           (.node
            (.node
             (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)))
             (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
            (.empty))))
         (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
        (.empty))))
     (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))
    (.empty))
   (.empty),
  -- 8 vertices: 115 trees
  .node
   (.node
    (.node
     (.node
      (.node
       (.node
        (.node
         (.node
          (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
          (.node
           (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
           (.node
            (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
            (.node
             (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
               (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))))))
         (.node
          (.node
           (.empty)
           (.node
            (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
            (.node
             (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
               (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))))))
          (.node
           (.node
            (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
            (.node
             (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
               (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))))
           (.node
            (.node
             (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
               (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))))
            (.node
             (.node
              (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
              (.node
               (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
               (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
             (.node
              (.node
               (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
               (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
              (.empty)))))))
        (.node
         (.node
          (.empty)
          (.node
           (.node
            (.empty)
            (.node
             (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
               (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))))
           (.node
            (.node
             (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
               (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))))
            (.node
             (.node
              (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
              (.node
               (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
               (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
             (.node
              (.node
               (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
               (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
              (.empty))))))
         (.node
          (.node
           (.node
            (.empty)
            (.node
             (.empty)
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
               (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))))
           (.node
            (.node
             (.empty)
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
               (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))))
            (.node
             (.node
              (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
              (.node
               (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
               (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
             (.node
              (.node
               (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
               (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
              (.empty)))))
          (.node
           (.node
            (.node
             (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf)))))
             (.node
              (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
              (.node
               (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
               (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))))
            (.node
             (.node
              (.empty)
              (.node
               (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
               (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
             (.node
              (.node
               (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))
               (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
              (.empty))))
           (.node
            (.node
             (.node
              (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
              (.node
               (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
               (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
             (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
            (.empty))))))
       (.node
        (.node
         (.empty)
         (.node
          (.node
           (.empty)
           (.node
            (.node
             (.empty)
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf))))
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
               (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))))
            (.node
             (.node
              (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
              (.node
               (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
               (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
             (.node
              (.node
               (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
               (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
              (.empty)))))
          (.node
           (.node
            (.node
             (.empty)
             (.node
              (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
              (.node
               (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
               (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))))
            (.node
             (.node
              (.empty)
              (.node
               (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
               (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
             (.node
              (.node
               (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))
               (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
              (.empty))))
           (.node
            (.node
             (.node
              (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
              (.node
               (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
               (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
             (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
            (.empty)))))
        (.node
         (.node
          (.node
           (.empty)
           (.node
            (.empty)
            (.node
             (.node
              (.tip (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
              (.node
               (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
               (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
             (.node
              (.node
               (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))
               (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
              (.empty)))))
          (.node
           (.node
            (.empty)
            (.node
             (.node
              (.empty)
              (.node
               (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
               (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))
             (.node
              (.node
               (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))
               (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
              (.empty))))
           (.node
            (.node
             (.node
              (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
              (.node
               (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
               (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
             (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
            (.empty))))
         (.node
          (.node
           (.node
            (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf))))
            (.node
             (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))))
             (.node
              (.node
               (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
              (.empty))))
           (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
          (.empty)))))
      (.node
       (.node
        (.empty)
        (.node
         (.node
          (.empty)
          (.node
           (.node
            (.empty)
            (.node
             (.node
              (.empty)
              (.node
               (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))
               (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))))
             (.node
              (.node
               (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))
               (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
              (.empty))))
           (.node
            (.node
             (.node
              (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
              (.node
               (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
               (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
             (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
            (.empty))))
         (.node
          (.node
           (.node
            (.empty)
            (.node
             (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)))
             (.node
              (.node
               (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
              (.empty))))
           (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
          (.empty))))
       (.node
        (.node
         (.node
          (.empty)
          (.node
           (.empty)
           (.node
            (.node
             (.tip (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)))
             (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
            (.empty))))
         (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
        (.empty))))
     (.tip (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))
    (.empty))
   (.empty),
  -- 9 vertices: 286 trees
  .node
   (.node
    (.node
     (.node
      (.node
       (.node
        (.node
         (.node
          (.node
           (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
           (.node
            (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
            (.node
             (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))))
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))))))))
          (.node
           (.node
            (.empty)
            (.node
             (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))))))))
           (.node
            (.node
             (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))))
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))))))
            (.node
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))))
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))))))
             (.node
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                (.empty))))))))
         (.node
          (.node
           (.empty)
           (.node
            (.node
             (.empty)
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))))
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))))))
            (.node
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))))
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))))))
             (.node
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                (.empty)))))))
          (.node
           (.node
            (.node
             (.empty)
             (.node
              (.empty)
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))))))
            (.node
             (.node
              (.empty)
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))))))
             (.node
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                (.empty))))))
           (.node
            (.node
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf))))))
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))))))
             (.node
              (.node
               (.empty)
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                (.empty)))))
            (.node
             (.node
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                (.empty))))
             (.node
              (.node
               (.node
                (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
              (.empty)))))))
        (.node
         (.node
          (.empty)
          (.node
           (.node
            (.empty)
            (.node
             (.node
              (.empty)
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))))))
             (.node
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                (.empty))))))
           (.node
            (.node
             (.node
              (.empty)
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))))))
             (.node
              (.node
               (.empty)
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                (.empty)))))
            (.node
             (.node
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                (.empty))))
             (.node
              (.node
               (.node
                (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
              (.empty))))))
         (.node
          (.node
           (.node
            (.empty)
            (.node
             (.empty)
             (.node
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                (.empty))))))
           (.node
            (.node
             (.empty)
             (.node
              (.node
               (.empty)
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                (.empty)))))
            (.node
             (.node
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                (.empty))))
             (.node
              (.node
               (.node
                (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
              (.empty)))))
          (.node
           (.node
            (.node
             (.node
              (.empty)
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf)))))))))
             (.node
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                (.empty)))))
            (.node
             (.node
              (.empty)
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                (.empty))))
             (.node
              (.node
               (.node
                (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
              (.empty))))
           (.node
            (.node
             (.node
              (.node
               (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
               (.node
                (.tip (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
               (.node
                (.node
                 (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                (.empty))))
             (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
            (.empty))))))
       (.node
        (.node
         (.empty)
         (.node
          (.node
           (.empty)
           (.node
            (.node
             (.empty)
             (.node
              (.node
               (.empty)
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                (.empty)))))
            (.node
             (.node
              (.node
               (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                (.empty))))
             (.node
              (.node
               (.node
                (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
              (.empty)))))
          (.node
           (.node
            (.node
             (.empty)
             (.node
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                (.empty)))))
            (.node
             (.node
              (.empty)
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                (.empty))))
             (.node
              (.node
               (.node
                (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
              (.empty))))
           (.node
            (.node
             (.node
              (.node
               (.empty)
               (.node
                (.tip (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
               (.node
                (.node
                 (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                (.empty))))
             (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
            (.empty)))))
        (.node
         (.node
          (.node
           (.empty)
           (.node
            (.empty)
            (.node
             (.node
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                (.empty))))
             (.node
              (.node
               (.node
                (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
              (.empty)))))
          (.node
           (.node
            (.empty)
            (.node
             (.node
              (.empty)
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))
                (.empty))))
             (.node
              (.node
               (.node
                (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
              (.empty))))
           (.node
            (.node
             (.node
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
               (.node
                (.node
                 (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                (.empty))))
             (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
            (.empty))))
         (.node
          (.node
           (.node
            (.node
             (.empty)
             (.node
              (.empty)
              (.node
               (.empty)
               (.node
                (.node
                 (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf)))))
                (.empty)))))
            (.node
             (.node
              (.empty)
              (.node
               (.empty)
               (.node
                (.node
                 (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                (.empty))))
             (.node
              (.node
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))
               (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
              (.empty))))
           (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
          (.empty)))))
      (.node
       (.node
        (.empty)
        (.node
         (.node
          (.empty)
          (.node
           (.node
            (.empty)
            (.node
             (.node
              (.empty)
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))
                 (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))))
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))
                 (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf))))
                (.empty))))
             (.node
              (.node
               (.node
                (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
              (.empty))))
           (.node
            (.node
             (.node
              (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
               (.node
                (.node
                 (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                (.empty))))
             (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
            (.empty))))
         (.node
          (.node
           (.node
            (.empty)
            (.node
             (.node
              (.empty)
              (.node
               (.empty)
               (.node
                (.node
                 (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                (.empty))))
             (.node
              (.node
               (.tip (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))
               (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
              (.empty))))
           (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
          (.empty))))
       (.node
        (.node
         (.node
          (.empty)
          (.node
           (.empty)
           (.node
            (.node
             (.node
              (.empty)
              (.node
               (.empty)
               (.node
                (.node
                 (.tip (.graft (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)))
                 (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                (.empty))))
             (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
            (.empty))))
         (.tip (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
        (.empty))))
     (.tip (.graft (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))
    (.empty))
   (.empty),
  -- 10 vertices: 719 trees
  .node
   (.node
    (.node
     (.node
      (.node
       (.node
        (.node
         (.node
          (.node
           (.node
            (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))))
            (.node
             (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))))
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))))
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))))))))))
           (.node
            (.node
             (.empty)
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))))
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))))))))))
            (.node
             (.node
              (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))))
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))))))))
             (.node
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))))))
               (.node
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
                  (.empty)))))))))
          (.node
           (.node
            (.empty)
            (.node
             (.node
              (.empty)
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))))))))
             (.node
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))))))
               (.node
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
                  (.empty))))))))
           (.node
            (.node
             (.node
              (.empty)
              (.node
               (.empty)
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))))))))
             (.node
              (.node
               (.empty)
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))))))
               (.node
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
                  (.empty)))))))
            (.node
             (.node
              (.node
               (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf)))))))
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))))))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))))))
               (.node
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))))
                  (.empty))))))
             (.node
              (.node
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))))
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                  (.empty)))))
              (.node
               (.node
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                (.empty))))))))
         (.node
          (.node
           (.empty)
           (.node
            (.node
             (.empty)
             (.node
              (.node
               (.empty)
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))))))))
              (.node
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))))))
               (.node
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
                  (.empty)))))))
            (.node
             (.node
              (.node
               (.empty)
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))))))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))))))
               (.node
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))
                  (.empty))))))
             (.node
              (.node
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))))
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                  (.empty)))))
              (.node
               (.node
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                (.empty)))))))
          (.node
           (.node
            (.node
             (.empty)
             (.node
              (.empty)
              (.node
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))))))
               (.node
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
                  (.empty)))))))
            (.node
             (.node
              (.empty)
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))))))
               (.node
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))))
                  (.empty))))))
             (.node
              (.node
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))))
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                  (.empty)))))
              (.node
               (.node
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                (.empty))))))
           (.node
            (.node
             (.node
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf)))))))))))
              (.node
               (.node
                (.empty)
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))))))))))
               (.node
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))))
                  (.empty))))))
             (.node
              (.node
               (.empty)
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                  (.empty)))))
              (.node
               (.node
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                (.empty)))))
            (.node
             (.node
              (.node
               (.node
                (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))))
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                  (.empty)))))
              (.node
               (.node
                (.empty)
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                (.empty))))
             (.node
              (.node
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
                  (.empty))))
               (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))))
              (.empty)))))))
        (.node
         (.node
          (.empty)
          (.node
           (.node
            (.empty)
            (.node
             (.node
              (.empty)
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))))))))
               (.node
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))))
                  (.empty))))))
             (.node
              (.node
               (.node
                (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))))
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                  (.empty)))))
              (.node
               (.node
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                (.empty))))))
           (.node
            (.node
             (.node
              (.empty)
              (.node
               (.node
                (.empty)
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))))))
               (.node
                (.node
                 (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))))
                  (.empty))))))
             (.node
              (.node
               (.empty)
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                  (.empty)))))
              (.node
               (.node
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                (.empty)))))
            (.node
             (.node
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))))
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                  (.empty)))))
              (.node
               (.node
                (.empty)
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                (.empty))))
             (.node
              (.node
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
                  (.empty))))
               (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))))
              (.empty))))))
         (.node
          (.node
           (.node
            (.empty)
            (.node
             (.empty)
             (.node
              (.node
               (.node
                (.empty)
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))))
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                  (.empty)))))
              (.node
               (.node
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                (.empty))))))
           (.node
            (.node
             (.empty)
             (.node
              (.node
               (.empty)
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))
                  (.empty)))))
              (.node
               (.node
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                (.empty)))))
            (.node
             (.node
              (.node
               (.node
                (.empty)
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))))
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                  (.empty)))))
              (.node
               (.node
                (.empty)
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                (.empty))))
             (.node
              (.node
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
                  (.empty))))
               (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))))
              (.empty)))))
          (.node
           (.node
            (.node
             (.node
              (.empty)
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf))))))
                  (.empty))))))
             (.node
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                  (.empty)))))
              (.node
               (.node
                (.node
                 (.empty)
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                (.empty)))))
            (.node
             (.node
              (.empty)
              (.node
               (.node
                (.empty)
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                (.empty))))
             (.node
              (.node
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
                  (.empty))))
               (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))))))
              (.empty))))
           (.node
            (.node
             (.node
              (.node
               (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
               (.node
                (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
                (.node
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                  (.empty)))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                  (.empty))))
               (.node
                (.node
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))))
                 (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
                (.empty))))
             (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf (.graft .leaf .leaf))))))
            (.empty))))))
       (.node
        (.node
         (.empty)
         (.node
          (.node
           (.empty)
           (.node
            (.node
             (.empty)
             (.node
              (.node
               (.empty)
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))))
                  (.empty)))))
              (.node
               (.node
                (.node
                 (.tip (.graft .leaf (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                (.empty)))))
            (.node
             (.node
              (.node
               (.node
                (.empty)
                (.node
                 (.empty)
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))))
               (.node
                (.node
                 (.empty)
                 (.node
                  (.tip (.graft .leaf (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                  (.empty)))))
              (.node
               (.node
                (.empty)
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                (.empty))))
             (.node
              (.node
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
                  (.empty))))
               (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))))
              (.empty)))))
          (.node
           (.node
            (.node
             (.empty)
             (.node
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                  (.empty)))))
              (.node
               (.node
                (.node
                 (.empty)
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                (.empty)))))
            (.node
             (.node
              (.empty)
              (.node
               (.node
                (.empty)
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                (.empty))))
             (.node
              (.node
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
                  (.empty))))
               (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)))))
              (.empty))))
           (.node
            (.node
             (.node
              (.node
               (.empty)
               (.node
                (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
                (.node
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                  (.empty)))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                  (.empty))))
               (.node
                (.node
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))))
                 (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
                (.empty))))
             (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)))))
            (.empty)))))
        (.node
         (.node
          (.node
           (.empty)
           (.node
            (.empty)
            (.node
             (.node
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.node
                  (.tip (.graft .leaf (.graft (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                  (.empty)))))
              (.node
               (.node
                (.empty)
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                (.empty))))
             (.node
              (.node
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
                  (.empty))))
               (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)))))
              (.empty)))))
          (.node
           (.node
            (.empty)
            (.node
             (.node
              (.empty)
              (.node
               (.node
                (.empty)
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)))))
                (.empty))))
             (.node
              (.node
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
                  (.empty))))
               (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)))))
              (.empty))))
           (.node
            (.node
             (.node
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                  (.empty)))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                  (.empty))))
               (.node
                (.node
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))))
                 (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
                (.empty))))
             (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)))))
            (.empty))))
         (.node
          (.node
           (.node
            (.node
             (.empty)
             (.node
              (.empty)
              (.node
               (.empty)
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf))))
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft .leaf (.graft .leaf .leaf)))))
                (.empty)))))
            (.node
             (.node
              (.empty)
              (.node
               (.empty)
               (.node
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf))))))
                 (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                (.empty))))
             (.node
              (.node
               (.node
                (.empty)
                (.node
                 (.empty)
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))))
                   (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
                  (.empty))))
               (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf)))))
              (.empty))))
           (.tip (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf)))))
          (.empty)))))
      (.node
       (.node
        (.empty)
        (.node
         (.node
          (.empty)
          (.node
           (.node
            (.empty)
            (.node
             (.node
              (.empty)
              (.node
               (.node
                (.empty)
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft .leaf (.graft (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))
                   (.tip (.graft (.graft .leaf .leaf) (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))))
                 (.node
                  (.node
                   (.tip (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))
                   (.tip (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf))))
                  (.empty))))
               (.node
                (.node
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf)))))
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf))))
                (.empty))))
             (.node
              (.node
               (.node
                (.node
                 (.tip (.graft (.graft .leaf (.graft .leaf (.graft .leaf (.graft .leaf .leaf)))) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))
                 (.node
                  (.tip (.graft (.graft .leaf (.graft .leaf (.graft (.graft .leaf .leaf) .leaf))) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft .leaf .leaf) (.graft .leaf .leaf))) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))))
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft (.graft .leaf (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))
                   (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf)))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
                  (.empty))))
               (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf))))
              (.empty))))
           (.node
            (.node
             (.node
              (.node
               (.empty)
               (.node
                (.empty)
                (.node
                 (.empty)
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf (.graft .leaf .leaf))) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                  (.empty)))))
              (.node
               (.node
                (.empty)
                (.node
                 (.tip (.graft (.graft (.graft .leaf .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                  (.empty))))
               (.node
                (.node
                 (.tip (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf)))
                 (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
                (.empty))))
             (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf))))
            (.empty))))
         (.node
          (.node
           (.node
            (.empty)
            (.node
             (.node
              (.empty)
              (.node
               (.empty)
               (.node
                (.node
                 (.node
                  (.empty)
                  (.node
                   (.tip (.graft (.graft (.graft .leaf (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)))
                   (.tip (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf)))))
                 (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                (.empty))))
             (.node
              (.node
               (.node
                (.empty)
                (.node
                 (.empty)
                 (.node
                  (.node
                   (.tip (.graft (.graft (.graft (.graft .leaf (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf)))
                   (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
                  (.empty))))
               (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft (.graft .leaf .leaf) .leaf))))
              (.empty))))
           (.tip (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) (.graft (.graft .leaf .leaf) .leaf))))
          (.empty))))
       (.node
        (.node
         (.node
          (.empty)
          (.node
           (.empty)
           (.node
            (.node
             (.node
              (.empty)
              (.node
               (.empty)
               (.node
                (.node
                 (.tip (.graft (.graft (.graft (.graft (.graft .leaf .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf)))
                 (.tip (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
                (.empty))))
             (.tip (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf)) (.graft .leaf .leaf))))
            (.empty))))
         (.tip (.graft (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) (.graft .leaf .leaf))))
        (.empty))))
     (.tip (.graft (.graft (.graft (.graft (.graft (.graft (.graft (.graft (.graft .leaf .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf) .leaf)))
    (.empty))
   (.empty)]

/-- The rooted trees with at most 9 vertices, each once. -/
def canonTrees9 : List BTree := treesOfTable canonTable 9

/-- The rooted trees with at most 10 vertices, each once. -/
def canonTrees10 : List BTree := treesOfTable canonTable 10

/-- The table is closed up to 10 vertices. -/
theorem closed10 : Closed canonTable 10 := by decide +kernel

/-- Every term with at most 9 vertices has its canonical form in `canonTrees9`. -/
theorem covers9 : Covers canonTrees9 9 := covers_of_closed closed10 (by decide)

/-- Every term with at most 10 vertices has its canonical form in `canonTrees10`. -/
theorem covers10 : Covers canonTrees10 10 := covers_of_closed closed10 (by decide)

/-- The table holds 1, 1, 2, 4, 9, 20, 48, 115, 286, 719 trees with 1, ..., 10 vertices, ... -/
theorem canonTable_counts :
    canonTable.map (fun T => T.toList.length) = [1, 1, 2, 4, 9, 20, 48, 115, 286, 719] := by
  decide +kernel

/-- ... every tree at level `k` has `k` vertices, ... -/
theorem canonTable_orders :
    ∀ k, k < 10 → ∀ t ∈ (level canonTable k).toList, t.order = k + 1 := by decide +kernel

/-- ... so there are 486 trees with at most 9 vertices and 1205 with at most 10. -/
theorem canonTrees_length : canonTrees9.length = 486 ∧ canonTrees10.length = 1205 := by
  decide +kernel

end RK
