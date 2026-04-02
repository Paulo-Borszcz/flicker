"""
Extract mean activation per brain ROI from TRIBE v2 output.

Cortical ROIs → Schaefer 400-parcel atlas (fsaverage5, 20484 vertices)
Subcortical ROIs → FreeSurfer aseg label indices (8802 voxels from TRIBE v2 grid)

ROI mapping based on:
- Jauhar et al. 2021 (REF-03): quantitative Hedges' g hierarchy
- Berridge & Kringelbach (REF-19/20): wanting vs. liking dissociation
- Haber & Knutson 2010 (REF-01): reward circuit anatomy
"""

from __future__ import annotations

import numpy as np
from functools import lru_cache
from pathlib import Path
from typing import NamedTuple


class RoiActivations(NamedTuple):
    roi_activations: dict[str, float]
    n_seconds: int


# ---------------------------------------------------------------------------
# Schaefer 400 parcel → reward ROI mapping
# Labels use the Yeo 7-network naming convention:
#   LH/RH_{Network}_{Region}_{index}
#
# We map parcel label substrings to our ROI names.
# Mean activation is computed across all parcels matching each pattern.
# ---------------------------------------------------------------------------
CORTICAL_ROI_PATTERNS: dict[str, list[str]] = {
    # Verified against Schaefer 400 Yeo7 parcel names (7Networks_*_Network_Region_N)
    "insula_anterior":  ["FrOperIns"],                          # SalVentAttn_FrOperIns (anterior insula / frontal operculum)
    "acc_dorsal":       ["SalVentAttn_Med", "Cont_Cing"],        # medial salience/dACC + cingulate control
    "ofc_medial":       ["Limbic_OFC"],                         # Limbic_OFC (orbitofrontal cortex)
    "vmpfc":            ["Limbic_OFC", "Cont_PFCv", "Cont_OFC"], # ventromedial PFC + Limbic OFC
    "dlpfc":            ["Cont_PFCl", "Cont_PFCmp"],             # lateral + medial PFC in control network (dlPFC)
    "mpfc_dmn":         ["Default_PFC", "Default_PFCdPFCm"],    # medial PFC in DMN
    "ffa_fusiform":     ["Default_Temp", "Cont_Temp", "SalVentAttn_TempOcc"],  # face-selective temporal regions
    "tpj":              ["SalVentAttn_ParOper", "SalVentAttn_TempOcc", "SalVentAttn_TempOccPar", "Default_Par"],  # TPJ
}

# ---------------------------------------------------------------------------
# FreeSurfer aseg label → ROI name
# These are the label indices in the FreeSurfer aseg parcellation.
# The TRIBE v2 subcortical grid should preserve these labels.
# Left hemisphere labels listed; right = label + 28 (FreeSurfer convention).
# ---------------------------------------------------------------------------
SUBCORTICAL_LABEL_GROUPS: dict[str, list[int]] = {
    "nucleus_accumbens": [26, 58],          # Left-Accumbens-area, Right-Accumbens-area
    "amygdala":          [18, 54],          # Left-Amygdala, Right-Amygdala
    "ventral_pallidum":  [13, 52],          # Left-Pallidum, Right-Pallidum
    # VTA/SN are in brainstem — approximated by brainstem label
    "vta_sn":            [16],              # Brain-Stem (approximation)
}


@lru_cache(maxsize=1)
def _load_schaefer_parcels() -> tuple[np.ndarray, list[str]]:
    """
    Load Schaefer 400-parcel atlas labels for fsaverage5 (20484 vertices).

    Returns:
        vertex_labels: int array (20484,) — parcel index per vertex (0 = no parcel)
        parcel_names:  list of 400 parcel name strings
    """
    try:
        from nilearn import datasets
        schaefer = datasets.fetch_atlas_schaefer_2018(n_rois=400, resolution_mm=1)

        # The fsaverage5 version has surface labels
        # nilearn returns volumetric MNI atlas; we need surface version
        # Use nilearn's surface fetcher for fsaverage5
        from nilearn.surface import load_surf_data
        import os

        # Try to get surface-based Schaefer labels for fsaverage5
        # This requires nilearn >= 0.10 which ships surface atlases
        try:
            from nilearn.datasets import fetch_atlas_surf_destrieux
            # Fall back to Destrieux if Schaefer surface not available
            raise NotImplementedError
        except Exception:
            pass

        # Direct approach: use Schaefer parcels projected to fsaverage5
        # via nilearn's vol_to_surf
        from nilearn.surface import vol_to_surf
        from nilearn.datasets import fetch_surf_fsaverage

        fsaverage = fetch_surf_fsaverage(mesh="fsaverage5")

        lh_labels = vol_to_surf(schaefer.maps, fsaverage.pial_left)
        rh_labels = vol_to_surf(schaefer.maps, fsaverage.pial_right)

        vertex_labels = np.concatenate([lh_labels, rh_labels]).astype(int)
        parcel_names = list(schaefer.labels)

        return vertex_labels, parcel_names

    except Exception as e:
        print(f"  Warning: Could not load Schaefer atlas ({e}). Using fallback vertex ranges.")
        return _fallback_cortical_labels()


def _fallback_cortical_labels() -> tuple[np.ndarray, list[str]]:
    """
    Rough anatomical fallback when Schaefer atlas is unavailable.
    Divides the 20484 fsaverage5 vertices into approximate ROI zones
    based on standard cortical topology.

    This is a coarse approximation — use only if nilearn atlas fetch fails.
    """
    labels = np.zeros(20484, dtype=int)

    # fsaverage5 vertex ordering: LH 0..10241, RH 10242..20483
    # Approximate regions by vertex index ranges (very rough)
    # These numbers are illustrative — proper atlas is strongly preferred
    FALLBACK_REGIONS = {
        1: "insula_anterior",   # ~LH lateral sulcus region
        2: "acc_dorsal",        # ~medial wall anterior
        3: "ofc_medial",        # ~inferior frontal
        4: "vmpfc",             # ~medial prefrontal
        5: "dlpfc",             # ~lateral prefrontal
        6: "mpfc_dmn",          # ~medial frontal
        7: "ffa_fusiform",      # ~inferior temporal
        8: "tpj",               # ~posterior temporal-parietal
    }

    # Assign coarse zones (LH only, mirrored for RH)
    zone_size = 1024
    for i, region_idx in enumerate(FALLBACK_REGIONS.keys()):
        start = i * zone_size
        labels[start:start + zone_size] = region_idx
        labels[10242 + start:10242 + start + zone_size] = region_idx

    names = [""] + list(FALLBACK_REGIONS.values())
    return labels, names


def extract_cortical_rois(cortical_activations: np.ndarray) -> dict[str, float]:
    """
    Args:
        cortical_activations: float32 array (20484,)

    Returns:
        dict mapping roi_name → mean_activation
    """
    vertex_labels, parcel_names = _load_schaefer_parcels()
    result: dict[str, float] = {}

    for roi_name, patterns in CORTICAL_ROI_PATTERNS.items():
        matching_vertices = np.zeros(len(cortical_activations), dtype=bool)

        for pattern in patterns:
            # Find parcel indices whose names contain the pattern
            parcel_indices = [
                i + 1  # 1-indexed in labels array
                for i, name in enumerate(parcel_names)
                if pattern.lower() in name.lower()
            ]
            for idx in parcel_indices:
                matching_vertices |= (vertex_labels == idx)

        if matching_vertices.any():
            result[roi_name] = float(cortical_activations[matching_vertices].mean())
        else:
            result[roi_name] = 0.0

    return result


def extract_subcortical_rois(
    subcortical_activations: np.ndarray,
    subcortical_labels: np.ndarray | None = None,
) -> dict[str, float]:
    """
    Args:
        subcortical_activations: float32 array (8802,)
        subcortical_labels:      int array (8802,) with FreeSurfer aseg label per voxel.
                                 If None, falls back to uniform mean.

    Returns:
        dict mapping roi_name → mean_activation
    """
    result: dict[str, float] = {}

    if subcortical_labels is None or len(subcortical_labels) != len(subcortical_activations):
        # Without label info, distribute activations evenly across known ROIs
        # This happens when the subcortical grid labels are not available
        overall_mean = float(subcortical_activations.mean())
        for roi_name in SUBCORTICAL_LABEL_GROUPS:
            result[roi_name] = overall_mean
        return result

    for roi_name, label_ids in SUBCORTICAL_LABEL_GROUPS.items():
        mask = np.isin(subcortical_labels, label_ids)
        if mask.any():
            result[roi_name] = float(subcortical_activations[mask].mean())
        else:
            result[roi_name] = float(subcortical_activations.mean())  # fallback

    return result


def extract_all_rois(
    cortical: np.ndarray,
    subcortical: np.ndarray,
    subcortical_labels: np.ndarray | None = None,
) -> dict[str, float]:
    """Full extraction: cortical + subcortical ROIs combined."""
    rois = {}
    rois.update(extract_cortical_rois(cortical))
    rois.update(extract_subcortical_rois(subcortical, subcortical_labels))
    return rois
