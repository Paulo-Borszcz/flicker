use anyhow::Result;
use clap::Parser;
use std::path::PathBuf;

mod tribe_client;
mod score_engine;
mod output;

#[derive(Parser)]
#[command(name = "flicker", about = "Rate content addictiveness via predicted fMRI activation")]
struct Cli {
    /// Path to image or video file
    path: PathBuf,

    /// Service URL (default: http://localhost:8000)
    #[arg(long, default_value = "http://localhost:8000")]
    service: String,

    /// Output raw JSON instead of pretty-print
    #[arg(long)]
    json: bool,
}

fn main() -> Result<()> {
    let cli = Cli::parse();

    if !cli.path.exists() {
        anyhow::bail!("File not found: {}", cli.path.display());
    }

    let path = cli.path.canonicalize()?;

    eprintln!("→ Sending to TRIBE v2 service...");
    let roi_activations = tribe_client::predict(&cli.service, &path)?;

    eprintln!("→ Computing scores...");
    let scores = score_engine::compute(&roi_activations);

    if cli.json {
        println!("{}", serde_json::to_string_pretty(&scores)?);
    } else {
        output::print_pretty(&scores, &path);
    }

    Ok(())
}
