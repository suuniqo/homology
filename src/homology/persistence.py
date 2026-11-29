from typing import Optional

import matplotlib.pyplot as plt
import numpy as np

from homology.filtered_simplicial_complex import FilteredSimplicialComplex


class Persistence:
    """Compute and plot the persistence pairs of a filtered complex."""

    def __init__(self, filtration: FilteredSimplicialComplex) -> None:
        """Initialize the persistence object for the given filtration."""
        self.filtration: FilteredSimplicialComplex = filtration
        self.pairings: Optional[list[tuple[int, int]]] = None

    def _generalized_boundary_matrix(self) -> list[int]:
        """
        Return the GF(2) boundary matrix as bitmask columns.

        The i-th bit of column j is set when simplex i is a face of simplex j
        and has dimension one less. Columns follow the filtration order.
        """
        simplices = self.filtration.filtration_order

        n = len(simplices)
        cols = [0] * n

        index = {simplex.vertices: i for i, simplex in enumerate(simplices)}

        for j, simplex in enumerate(simplices):
            vertices = simplex.vertices

            if len(vertices) == 1:
                continue

            col = 0
            for k in range(len(vertices)):
                col |= 1 << index[vertices[:k] + vertices[k + 1:]]

            cols[j] = col

        return cols

    def _low(self, cols: list[int], i: int) -> Optional[int]:
        """Computes the low(i) for a given column i or None if it is not defined."""
        return cols[i].bit_length() - 1 if cols[i] != 0 else None

    def _reduce_matrix(self, cols: list[int]) -> tuple[dict[int, int], list[int]]:
        """
        Reduces the columns of the GF(2) generalized boundary matrix
        and returns the final lows as well as the zeroed columns.
        """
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
        """
        Returns persistence pairs as (birth, death) simplex indices,
        where a death of -1 denotes an homology class that doesn't die.
        """
        if self.pairings is not None:
            return self.pairings

        boundary_matrix = self._generalized_boundary_matrix()
        low_to_col, zeros = self._reduce_matrix(boundary_matrix)

        pairings = list(low_to_col.items())
        pairings.extend([(c, -1) for c in zeros if c not in low_to_col])

        self.pairings = pairings

        return pairings

    # Palette used for homology dimensions.
    COLORS = ["blue", "red", "green", "orange"]

    def _kth_color(self, k: int) -> str:
        """Return the palette color for the given homology dimension."""
        return self.COLORS[k % len(self.COLORS)]

    def plot_persistence_diagram(self, inf_time: float = 1.0) -> None:
        """Plots the persistence diagram, where inf_time denotes the cutoff considered as infinity."""
        pairings = self.persistence_points()
        simplices = self.filtration.filtration_order

        # Real appearance times, clamped to the allowed range
        # (np.clip also maps +inf thresholds to inf_time)
        times = np.array([self.filtration.threshold(s) for s in simplices], dtype=float)
        times = np.clip(times, 0, inf_time)

        dgms = {}
        for b, d in pairings:
            k = simplices[b].dim()
            birth = times[b]
            death = inf_time if d == -1 else times[d]
            dgms.setdefault(k, []).append((birth, death))

        lo, hi = -0.05 * inf_time, 1.05 * inf_time

        fig, ax = plt.subplots(figsize=(6, 4.2))

        # Diagonal and line at infinity
        ax.plot([0, inf_time], [0, inf_time], "--", c="k", lw=1.2)
        if any(d == -1 for _, d in pairings):
            ax.plot([0, inf_time], [inf_time, inf_time], "--", c="k", lw=1.2,
                    label=r"$\infty$")

        # Points
        for k in sorted(dgms):
            pts = np.array(dgms[k])
            ax.scatter(pts[:, 0], pts[:, 1], s=40, c=self._kth_color(k),
                       label=rf"dgm$_{k}$", zorder=3)

        ax.set_xlim(lo, hi)
        ax.set_ylim(lo, hi)
        ax.set_xlabel("Birth Time")
        ax.set_ylabel("Death Time")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.legend(loc="lower right", frameon=True)

        plt.tight_layout()
        plt.show()

    def plot_barcode_diagram(self, inf_time: float = 1.0) -> None:
        """Plots the persistence barcode, where inf_time denotes the cutoff considered as infinity."""
        pairings = self.persistence_points()
        simplices = self.filtration.filtration_order

        # Real appearance times, clamped to [0, inf_time]
        times = np.array([self.filtration.threshold(s) for s in simplices], dtype=float)
        times = np.clip(times, 0, inf_time)

        # Group (birth, death) by homology dimension
        dgms = {}
        for b, d in pairings:
            k = simplices[b].dim()
            birth = times[b]
            death = inf_time if d == -1 else times[d]
            dgms.setdefault(k, []).append((birth, death))

        dims = sorted(dgms, reverse=True)  # highest dimension on top, H0 at the bottom

        # Panel heights proportional to the number of bars
        heights = [len(dgms[k]) for k in dims]
        fig, axes = plt.subplots(
            len(dims), 1, sharex=True, figsize=(6, 4.2),
            gridspec_kw={"height_ratios": heights, "hspace": 0.0},
            squeeze=False,
        )
        axes = axes[:, 0]

        for ax, k in zip(axes, dims):
            pts = np.array(dgms[k])
            # Sort so the longest-living bars are on top, shortest at the bottom
            order = np.lexsort((pts[:, 0], pts[:, 1]))  # by death, then birth
            pts = pts[order]

            y = np.arange(len(pts))
            ax.barh(y, pts[:, 1] - pts[:, 0], left=pts[:, 0], height=1.0,
                    color=self._kth_color(k), edgecolor="none")

            ax.set_ylim(-0.5, len(pts) - 0.5)
            ax.set_yticks([])
            ax.set_ylabel(rf"$H_{k}$", rotation=0, labelpad=20, va="center")
            for side in ("top", "right", "left"):
                ax.spines[side].set_visible(False)
            ax.spines["bottom"].set_visible(False)

        # Black separator lines between panels
        for ax in axes[1:]:
            ax.axhline(len(ax.patches) - 0.5, color="k", lw=0.8, clip_on=False)

        # Only the bottom panel shows the x axis
        axes[-1].spines["bottom"].set_visible(True)
        axes[-1].set_xlim(-0.05 * inf_time, 1.05 * inf_time)
        axes[-1].tick_params(axis="x", direction="out")

        plt.tight_layout()
        plt.show()
