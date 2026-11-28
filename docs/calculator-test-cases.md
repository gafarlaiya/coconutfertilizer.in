# Calculator test cases (independently calculated)

Grades: urea 46% N, SSP 16% P2O5, DAP 18% N + 46% P2O5, MOP 60% K2O.

1. 500:320:1,200 g, straight fertilizers: urea 1,087 g; SSP 2,000 g; MOP 2,000 g per palm.
2. 1,000:500:2,000 g: urea 2,174 g; SSP 3,125 g; MOP 3,333 g.
3. 160:120:405 g (CPCRI year 2): urea 348 g; SSP 750 g; MOP 675 g.
4. 1,000:500:2,000 g with DAP: DAP 1,087 g gives 195.7 g N; urea = (1,000 - 195.7) / 0.46 = 1,748.6 g; MOP 3,333 g.
5. DAP oversupply: target 50 g N and 200 g P2O5 gives DAP N 78 g, above the target, so the calculator warns.
6. Fertigation check: one application 70 g urea + 60 g DAP + 170 g MOP = 43.0 N, 27.6 P2O5, 102 K2O; x7 = 301, 193, 714; x6 = 258, 166, 612.
7. Geometry: 7.5 m square = 177.78/ha = 71.95/acre; 7.5 m triangular = 205.28/ha = 83.08/acre; 9 m square = 123.46/ha = 49.97/acre.
8. Options that must not change a result: soil P class and green manure.

These run in tests/calc.test.js (all pass).
