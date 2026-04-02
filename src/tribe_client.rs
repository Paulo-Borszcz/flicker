use anyhow::{Context, Result};
use serde::{Deserialize, Serialize};
use std::collections::HashMap;
use std::path::Path;

#[derive(Serialize)]
struct PredictRequest {
    path: String,
}

#[derive(Deserialize)]
pub struct PredictResponse {
    pub roi_activations: HashMap<String, f64>,
    pub n_seconds: u32,
}

pub fn predict(service_url: &str, path: &Path) -> Result<HashMap<String, f64>> {
    let client = reqwest::blocking::Client::new();

    let req = PredictRequest {
        path: path.to_string_lossy().into_owned(),
    };

    let resp = client
        .post(format!("{}/predict", service_url))
        .json(&req)
        .send()
        .context("Failed to reach tribe_service — is it running? (python tribe_service/main.py)")?;

    if !resp.status().is_success() {
        let status = resp.status();
        let body = resp.text().unwrap_or_default();
        anyhow::bail!("Service error {}: {}", status, body);
    }

    let data: PredictResponse = resp.json().context("Failed to parse service response")?;
    eprintln!("  analysed {}s of content, {} ROIs extracted", data.n_seconds, data.roi_activations.len());

    Ok(data.roi_activations)
}
