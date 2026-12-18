# Recognition from one orientation

The note extends He (2026), DOI `10.5281/zenodo.24807792`, on Question 5.5 of Aval, Djenabou and McNamara, *Quasisymmetric functions distinguishing trees* (2023), DOI `10.5802/alco.273`.

## Build

With Tectonic 0.17.0, run `tectonic note.tex`. Alternatively, run `pdflatex note.tex` twice. The bibliography is included in the main file.

## Mathematical coverage

The text gives the source-exponent lemma, single-coefficient recognition for trees and single-function recognition for outward forests. The linked Lean declaration `AvalOrientationMultiset.result` proves the finite-tree implication with full monomial coefficient functions. `paperMultiset_eq_iff` identifies equality of the two coefficient representations. The forest and set variants are written proofs.

Run `python3 verify.py` to enumerate the labelled trees on one to five vertices by Prüfer sequences and exhaust their orientations and proper colorings on an alphabet of size equal to the number of vertices. The output gives the bounds and counts for the source-exponent identity and the separation of tree shapes by both multisets. `verify-output.txt` gives the expected output.

The second calculation enumerates every orientation of every simple labelled graph on one to four vertices. It compares full coefficient signatures on the same finite palette against directed isomorphism types obtained by vertex permutations. Outward forests have no collisions with a different directed isomorphism type.

The note is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
