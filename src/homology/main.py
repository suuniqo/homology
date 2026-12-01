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

def quick():
    points = [
        (0.38021546727456423, 0.46419202339598786),
        (0.7951628297672293, 0.49263630135869474),
        (0.566623772375203, 0.038325621649018426),
        (0.3369306814864865, 0.7103735061134965),
        (0.08272837815822842, 0.2263273314352896),
        (0.5180166301873989, 0.6271769943824689),
        (0.33691411899985035, 0.8402045183219995),
        (0.33244488399729255, 0.4524636520475205),
        (0.11778991601260325, 0.6657734204021165),
        (0.9384303415747769, 0.2313873874340855),
    ]

    vr = VietorisRipsFiltration(points).build()

    for tv in vr.threshold_values():
        print(tv)

    for tv in vr.filtration_order:
        print(tv)

def persistence_analysis(points):
    PointCloudFactory.plot(points)

    filtration = AlphaFiltration(points).build()
    AlphaFiltration.plot_2d(points, filtration, 0.03)

    persistence = Persistence(filtration)
    persistence.plot_persistence_diagram(inf_time=0.105)
    persistence.plot_barcode_diagram(inf_time=0.105)


def main():
    quick()
    # n_points = 250
    #
    # points = PointCloudFactory.circle(0.1, [], n_points=n_points)
    # persistence_analysis(points)
    #
    # points = PointCloudFactory.circle(0.1, [(0,0,0.07)], n_points=n_points)
    # persistence_analysis(points)
    #
    # points = PointCloudFactory.circle(0.1, [(0,-0.05,0.04), (0,0.05,0.04)], n_points=n_points)
    # persistence_analysis(points)

if __name__ == "__main__":
    main()
