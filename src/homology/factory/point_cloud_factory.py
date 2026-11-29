from typing import Optional

import matplotlib.pyplot as plt
import numpy as np


class PointCloudFactory:
    """Factory for generating point clouds with different shapes."""

    @staticmethod
    def example_small() -> list[tuple[float, float]]:
        """Return a small example point cloud."""
        return [
            (0.38021546727456423, 0.4641920233959878), (0.7951628297672293, 0.4926363013586947),
            (0.566623772375203, 0.038325621649018426), (0.3369306814864865, 0.7103735061134965),
            (0.08272837815822842, 0.2263273314352896), (0.5180166301873989, 0.6271769943824689),
            (0.33691411899985035, 0.8402045183219995), (0.33244488399729255, 0.452463652047520),
            (0.11778991601260325, 0.6657734204021165), (0.9384303415747769, 0.2313873874340855)
        ]

    @staticmethod
    def circle(
        radius: float,
        holes: list[tuple[float, float, float]] = [],
        n_points: int = 100,
        batch_size: int = 10000,
        seed: Optional[int] = 42,
    ) -> list[tuple[float, float]]:
        """
        Uniformly sample a circular disk with zero or more circular holes.

        Each hole is given as (x, y, radius) and must lie inside the outer circle.
        """

        if radius <= 0 or n_points < 0 or batch_size <= 0:
            raise ValueError("Invalid radius, number of points, or batch size.")

        for hx, hy, hole_radius in holes:
            if hole_radius <= 0 or np.hypot(hx, hy) + hole_radius >= radius:
                raise ValueError("Each hole must be inside the outer circle.")

        if n_points == 0:
            return []

        rng = np.random.default_rng(seed)
        points = []

        while len(points) < n_points:
            theta = rng.uniform(0, 2 * np.pi, batch_size)
            candidate_radius = radius * np.sqrt(
                rng.uniform(0, 1, batch_size)
            )

            candidates = np.column_stack((
                candidate_radius * np.cos(theta),
                candidate_radius * np.sin(theta),
            ))

            mask = np.ones(batch_size, dtype=bool)

            for hx, hy, hole_radius in holes:
                mask &= (
                    (candidates[:, 0] - hx)**2
                    + (candidates[:, 1] - hy)**2
                    >= hole_radius**2
                )

            accepted = candidates[mask]
            remaining = n_points - len(points)

            points.extend(
                (float(x), float(y))
                for x, y in accepted[:remaining]
            )

        return points

    @staticmethod
    def plot(points: list[tuple[float, float]], margin: float = 0.05) -> None:
        """Plots an arbitrary point cloud."""
        if not points:
            return

        x = [p[0] for p in points]
        y = [p[1] for p in points]

        # Center and half-width of a square box that contains every point
        cx = (min(x) + max(x)) / 2
        cy = (min(y) + max(y)) / 2
        half = max(max(x) - min(x), max(y) - min(y)) / 2
        half = half * (1 + margin) if half > 0 else 1.0  # handle a single point

        plt.figure(figsize=(7, 7))
        plt.scatter(x, y, s=1, alpha=0.5)

        plt.gca().set_aspect("equal", adjustable="box")
        plt.xlim(cx - half, cx + half)
        plt.ylim(cy - half, cy + half)
        plt.show()
