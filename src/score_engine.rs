use serde::Serialize;
use std::collections::HashMap;

/// ROI weight table.
/// Negative weights = inhibitory (dlPFC suppresses craving when active).
/// Initial values seeded from Hedges' g (Jauhar et al. 2021, REF-03)
/// and incentive salience literature (Berridge REF-19/20).
struct RoiWeight {
    roi: &'static str,
    wanting: f64,
    liking: f64,
    craving: f64,
    social: f64,
}

const WEIGHTS: &[RoiWeight] = &[
    // Subcortical — primary reward (wanting + liking)
    RoiWeight { roi: "nucleus_accumbens",    wanting: 0.42, liking: 0.30, craving: 0.10, social: 0.00 },
    RoiWeight { roi: "vta_sn",              wanting: 0.35, liking: 0.00, craving: 0.05, social: 0.00 },
    RoiWeight { roi: "ventral_pallidum",    wanting: 0.00, liking: 0.22, craving: 0.00, social: 0.00 },
    RoiWeight { roi: "amygdala",            wanting: 0.10, liking: 0.00, craving: 0.12, social: 0.20 },

    // Cortical — reward value & hedonic (liking + wanting)
    RoiWeight { roi: "ofc_medial",          wanting: 0.15, liking: 0.30, craving: 0.00, social: 0.00 },
    RoiWeight { roi: "vmpfc",              wanting: 0.12, liking: 0.28, craving: 0.00, social: 0.00 },

    // Cortical — craving & urgency
    RoiWeight { roi: "insula_anterior",    wanting: 0.20, liking: 0.00, craving: 0.42, social: 0.00 },
    RoiWeight { roi: "acc_dorsal",          wanting: 0.00, liking: 0.00, craving: 0.39, social: 0.00 },
    RoiWeight { roi: "mpfc_dmn",            wanting: 0.00, liking: 0.00, craving: 0.25, social: 0.15 },

    // Cortical — inhibitory control (negative weight on craving)
    RoiWeight { roi: "dlpfc",              wanting: 0.00, liking: 0.00, craving: -0.25, social: 0.00 },

    // Cortical — social reward
    RoiWeight { roi: "ffa_fusiform",       wanting: 0.05, liking: 0.08, craving: 0.00, social: 0.18 },
    RoiWeight { roi: "tpj",               wanting: 0.00, liking: 0.00, craving: 0.00, social: 0.15 },
];

/// Subscale coefficients for TOTAL score.
/// α=wanting, β=liking, γ=craving, δ=social
const ALPHA: f64 = 0.35;
const BETA: f64  = 0.25;
const GAMMA: f64 = 0.25;
const DELTA: f64 = 0.15;

#[derive(Serialize)]
pub struct Scores {
    pub total: f64,
    pub wanting: f64,
    pub liking: f64,
    pub craving: f64,
    pub social: f64,
    pub addictive_gap: f64,
    pub interpretation: String,
    pub top_regions: Vec<TopRegion>,
    pub roi_activations: HashMap<String, f64>,
}

#[derive(Serialize)]
pub struct TopRegion {
    pub roi: String,
    pub activation: f64,
    pub primary_subscale: String,
}

pub fn compute(raw: &HashMap<String, f64>) -> Scores {
    let normalized = normalize(raw);

    let mut wanting = 0.0_f64;
    let mut liking  = 0.0_f64;
    let mut craving = 0.0_f64;
    let mut social  = 0.0_f64;

    let mut wanting_denom = 0.0_f64;
    let mut liking_denom  = 0.0_f64;
    let mut craving_denom = 0.0_f64;
    let mut social_denom  = 0.0_f64;

    for w in WEIGHTS {
        let activation = *normalized.get(w.roi).unwrap_or(&0.0);

        if w.wanting.abs() > 0.0 { wanting += w.wanting * activation; wanting_denom += w.wanting.abs(); }
        if w.liking.abs() > 0.0  { liking  += w.liking  * activation; liking_denom  += w.liking.abs();  }
        if w.craving.abs() > 0.0 { craving += w.craving * activation; craving_denom += w.craving.abs(); }
        if w.social.abs() > 0.0  { social  += w.social  * activation; social_denom  += w.social.abs();  }
    }

    // Normalize each subscale to [0, 100]
    let w_score = scale(wanting, wanting_denom);
    let l_score = scale(liking,  liking_denom);
    let c_score = scale(craving, craving_denom);
    let s_score = scale(social,  social_denom);

    let total = (ALPHA * w_score + BETA * l_score + GAMMA * c_score + DELTA * s_score)
        .clamp(0.0, 100.0);

    let gap = (w_score - l_score).clamp(0.0, 100.0);

    let top_regions = build_top_regions(&normalized);

    Scores {
        total: round2(total),
        wanting: round2(w_score),
        liking: round2(l_score),
        craving: round2(c_score),
        social: round2(s_score),
        addictive_gap: round2(gap),
        interpretation: interpret_gap(gap),
        top_regions,
        roi_activations: normalized,
    }
}

fn normalize(raw: &HashMap<String, f64>) -> HashMap<String, f64> {
    if raw.is_empty() { return HashMap::new(); }

    let values: Vec<f64> = raw.values().copied().collect();
    let mean = values.iter().sum::<f64>() / values.len() as f64;
    let std = {
        let variance = values.iter().map(|v| (v - mean).powi(2)).sum::<f64>() / values.len() as f64;
        variance.sqrt().max(1e-8)
    };

    raw.iter()
        .map(|(k, &v)| {
            let z = (v - mean) / std;
            // map z-score to [0, 1]: sigmoid-like clamp
            let normalized = ((z + 3.0) / 6.0).clamp(0.0, 1.0);
            (k.clone(), normalized)
        })
        .collect()
}

fn scale(weighted_sum: f64, denom: f64) -> f64 {
    if denom == 0.0 { return 0.0; }
    (weighted_sum / denom * 100.0).clamp(0.0, 100.0)
}

fn round2(v: f64) -> f64 {
    (v * 100.0).round() / 100.0
}

fn interpret_gap(gap: f64) -> String {
    match gap as u32 {
        0..=5   => "Conteúdo equilibrado — wanting e liking alinhados".into(),
        6..=20  => "Leve tendência aditiva — engajamento supera satisfação".into(),
        21..=40 => "Conteúdo potencialmente viciante — padrão de doomscrolling".into(),
        _       => "Alta assinatura de vício — wanting intenso sem liking correspondente".into(),
    }
}

fn build_top_regions(normalized: &HashMap<String, f64>) -> Vec<TopRegion> {
    let primary_subscale = |roi: &str| -> &'static str {
        match roi {
            "nucleus_accumbens" | "vta_sn" => "WANTING",
            "ventral_pallidum" | "ofc_medial" | "vmpfc" => "LIKING",
            "insula_anterior" | "acc_dorsal" | "mpfc_dmn" | "dlpfc" => "CRAVING",
            "ffa_fusiform" | "tpj" | "amygdala" => "SOCIAL",
            _ => "OTHER",
        }
    };

    let mut regions: Vec<TopRegion> = normalized
        .iter()
        .map(|(roi, &activation)| TopRegion {
            roi: roi.clone(),
            activation: round2(activation),
            primary_subscale: primary_subscale(roi).into(),
        })
        .collect();

    regions.sort_by(|a, b| b.activation.partial_cmp(&a.activation).unwrap());
    regions.truncate(5);
    regions
}
