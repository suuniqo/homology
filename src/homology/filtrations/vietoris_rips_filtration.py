import math
from collections import defaultdict
from itertools import product

import homology.utils.math as utils
from homology.filtered_simplicial_complex import FilteredSimplicialComplex
from homology.simplex import Simplex


class VietorisRipsFiltration:
    """Factory for building the Vietoris-Rips filtration of a point cloud."""

    def __init__(self, points: list[tuple[float, ...]]):
        """Initialize the filtration with a point cloud."""
        self._points = points
        self._n = len(points)

    def _max_simplex(self, simplex: Simplex, common_neigs: set[int], neigs: dict[int, set[int]]) -> set[Simplex]:
        """Return the maximal simplices extending the given simplex."""
        res = set()

        for w in sorted(common_neigs):
            new = Simplex(tuple(list(simplex.vertices) + [w]))
            res.add(new)

            res.update(
                self._max_simplex(
                    new,
                    {x for x in common_neigs if x > w}.intersection(neigs[w]),
                    neigs
                )
            )

        return res

    def build(self) -> FilteredSimplicialComplex:
        """Build the Vietoris-Rips filtration of the point cloud."""
        dist_rev: dict[float, set[Simplex]] = defaultdict(set)
        for i, j in product(range(self._n), repeat=2):
            if i < j:
                d = utils.sq_distance(self._points[i], self._points[j])
                dist_rev[d].update([Simplex((i, j))])

        neig: dict[int, set[int]] = defaultdict(set)

        sc = FilteredSimplicialComplex(Simplex((i,)) for i in range(self._n))

        for d in sorted(dist_rev.keys()):
            time = math.sqrt(d) / 2
            sc.insert(dist_rev[d], time)
            
            for simplicial in dist_rev[d]:
                u, v = simplicial
                neig[u].add(v)
                neig[v].add(u)

                sc.insert(
                    self._max_simplex(simplicial, neig[u].intersection(neig[v]), neig), 
                    time
                )
            
        return sc
