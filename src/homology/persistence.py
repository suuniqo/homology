from typing import Optional

from homology.filtered_simplicial_complex import FilteredSimplicialComplex

class Persistence:
    def __init__(self, filtration: FilteredSimplicialComplex):
        self.filtration: FilteredSimplicialComplex = filtration
        self.pairings: Optional[list[tuple[int, int]]] = None

    def _generalized_boundary_matrix(self) -> list[int]:
        simplices = self.filtration.filtration_order
        n = len(simplices)
        cols = [0] * n

        for i, row in enumerate(simplices):
            for j, col in enumerate(simplices):
                if row.is_face(col) and col.dim() - row.dim() == 1:
                    cols[j] |= 1 << i

        return cols

    def _low(self, cols: list[int], i: int) -> Optional[int]:
        return cols[i].bit_length() - 1 if cols[i] != 0 else None

    def _reduce_matrix(self, cols: list[int]) -> tuple[dict[int, int], list[int]]:
        low_to_col = {}
        zeros = []

        n = len(cols)
        for j in range(n):
            low = self._low(cols, j)

            while low is not None and (pivot := low_to_col.get(low)) is not None:
                cols[j] ^= cols[pivot]
                low = self._low(cols, j)

            if low is not None:
                low_to_col[low] = j
            else:
                zeros.append(j)
        
        return low_to_col, zeros

    def persistence_points(self) -> list[tuple[int, int]]:
        if self.pairings is not None:
            return self.pairings

        boundary_matrix = self._generalized_boundary_matrix()
        low_to_col, zeros = self._reduce_matrix(boundary_matrix)

        pairings = list(low_to_col.items())
        pairings.extend([(c, -1) for c in zeros if c not in low_to_col])

        self.pairings = pairings

        return pairings

    def plot_persistence_diagram(self) -> None:
        pairings = self.persistence_points()

        # TODO
        pass

    def plot_barcode(self) -> None:
        pairings = self.persistence_points()

        # TODO
        pass
