from homology.factory.point_cloud_factory import PointCloudFactory
from homology.filtrations.alpha_filtration import AlphaFiltration
from homology.simplex import Simplex
from homology.simplicial_complex import SimplicialComplex


class SimplicialComplexFactory:
    """Factory for standard simplicial complexes used in examples and tests."""

    @staticmethod
    def n_simplicial(n: int) -> SimplicialComplex:
        """Return the (n - 1)-simplex on the vertices 0 to n - 1."""
        if n < 0:
            raise ValueError("Dimension must be non-negative")

        return SimplicialComplex([Simplex(tuple(range(n)))])

    @staticmethod
    def torus() -> SimplicialComplex:
        """Return a triangulation of the torus."""
        return SimplicialComplex(map(Simplex, [
                (1,2,4), (2,4,5), (2,3,5), (3,5,6), (1,3,6), (1,4,6),
                (4,5,7), (5,7,8), (5,6,8), (6,8,9), (4,6,9), (4,7,9),
                (1,7,8), (1,2,8), (2,8,9), (2,3,9), (3,7,9), (1,3,7)
            ]
        ))

    @staticmethod
    def torus_minimal() -> SimplicialComplex:
        """Return a minimal triangulation of the torus."""
        return SimplicialComplex(map(Simplex, [
                (1,3,7), (1,2,3), (2,3,6), (3,4,6), (4,6,7), (1,6,7), (2,5,6),
                (1,5,6), (2,5,7), (3,5,7), (1,4,5), (3,4,5), (1,2,4), (2,4,7)
            ]
        ))

    @staticmethod
    def klein_bottle() -> SimplicialComplex:
        """Return a triangulation of the Klein bottle."""
        return SimplicialComplex(map(Simplex, [
                (1,2,4), (2,4,5), (2,3,5), (3,5,6), (1,3,6), (1,7,6),
                (4,5,7), (5,7,8), (5,6,8), (6,8,9), (4,6,9), (4,7,9),
                (1,7,8), (1,2,8), (2,8,9), (2,3,9), (3,7,9), (1,4,3)
            ]
        ))

    @staticmethod
    def ring() -> SimplicialComplex:
        """Return a triangulation of the annulus."""
        return SimplicialComplex(map(Simplex, [
                (1,2,4),(1,3,6),(1,4,6),
                (2,3,5),(2,4,5),(3,5,6)
            ]
        ))

    @staticmethod
    def projective_plane() -> SimplicialComplex:
        """Return a triangulation of the projective plane."""
        return SimplicialComplex(map(Simplex, [
                (1,2,6), (2,3,4), (1,3,4), (1,2,5), (2,3,5),
                (1,3,6), (2,4,6), (1,4,5), (3,5,6), (4,5,6)
            ]
        ))

    @staticmethod
    def double_torus() -> SimplicialComplex:
        """Return a triangulation of the double torus."""
        return SimplicialComplex(map(Simplex, [
                (0, 1, 3), (0, 1, 5), (0, 2, 3), (0, 2, 6), (0, 4, 5), (0, 4, 9),
                (0, 6, 8), (0, 7, 8), (0, 7, 9), (1, 2, 4), (1, 2, 6), (1, 3, 4),
                (1, 5, 6), (2, 3, 5), (2, 4, 5), (3, 4, 9), (3, 5, 8), (3, 6, 7),
                (3, 6, 9), (3, 7, 8), (5, 6, 7), (5, 7, 9), (5, 8, 9), (6, 8, 9),
            ]
        ))

    @staticmethod
    def dunce_hat() -> SimplicialComplex:
        """Return a triangulation of the dunce hat."""
        return SimplicialComplex(map(Simplex, [
                (1,3,5), (1,5,6), (1,3,6), (2,4,5),
                (4,5,6), (4,6,8), (6,7,8), (3,6,7),
                (3,2,7), (1,2,7), (1,7,8), (1,2,4),
                (1,3,4), (3,4,8), (2,3,8), (1,2,8)
            ]
        ))

    @staticmethod
    def example() -> SimplicialComplex:
        """Return a mixed example complex with simplices of different dimensions."""
        return SimplicialComplex(map(Simplex, [
                (0, 1),
                (1, 2, 3, 4),
                (4, 5), (5, 6), (4, 6),
                (6, 7, 8),
                (8, 9)
            ]
        ))

    @staticmethod
    def alpha_complex_example(r: float) -> SimplicialComplex:
        """Return the alpha complex of the first point cloud at radius 0.2."""
        points = PointCloudFactory.example_small()
        alpha = AlphaFiltration(points).build()

        return alpha.filtration(r)
