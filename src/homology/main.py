import random
import time

from homology.factory.point_cloud_factory import PointCloudFactory
from homology.factory.simplicial_complex_factory import SimplicialComplexFactory
from homology.filtrations.alpha_filtration import AlphaFiltration
from homology.filtrations.vietoris_rips_filtration import VietorisRipsFiltration
from homology.matrix_simplicial_complex import MatrixSimplicialComplex
from homology.persistence import Persistence
from homology.simplex import Simplex
from homology.simplicial_complex import SimplicialComplex

def persistence_analysis(points):
    PointCloudFactory.plot(points)

    filtration = AlphaFiltration(points).build()
    AlphaFiltration.plot_2d(points, filtration, 0.03)

    persistence = Persistence(filtration)
    persistence.plot_persistence_diagram(inf_time=0.105)
    persistence.plot_barcode_diagram(inf_time=0.105)


def main():
    n_points = 250

    points = PointCloudFactory.circle(0.1, [], n_points=n_points)
    persistence_analysis(points)
    
    points = PointCloudFactory.circle(0.1, [(0,0,0.07)], n_points=n_points)
    persistence_analysis(points)

    points = PointCloudFactory.circle(0.1, [(0,-0.05,0.04), (0,0.05,0.04)], n_points=n_points)
    persistence_analysis(points)

if __name__ == "__main__":
    main()
