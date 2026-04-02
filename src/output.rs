use std::path::Path;
use crate::score_engine::Scores;

pub fn print_pretty(scores: &Scores, path: &Path) {
    let filename = path.file_name()
        .map(|n| n.to_string_lossy().into_owned())
        .unwrap_or_else(|| path.to_string_lossy().into_owned());

    println!();
    println!("  flicker — {}", filename);
    println!("  {}", "─".repeat(50));
    println!();

    println!("  TOTAL           {:>6.1}  {}", scores.total, bar(scores.total));
    println!();
    println!("  WANTING         {:>6.1}  {}  (dopamine / incentive salience)", scores.wanting, bar(scores.wanting));
    println!("  LIKING          {:>6.1}  {}  (hedonic pleasure / opioid)", scores.liking, bar(scores.liking));
    println!("  CRAVING         {:>6.1}  {}  (cue-reactivity / urgency)", scores.craving, bar(scores.craving));
    println!("  SOCIAL          {:>6.1}  {}  (social validation drive)", scores.social, bar(scores.social));
    println!();

    let gap = scores.addictive_gap;
    let gap_marker = if gap > 40.0 { "⚠" } else if gap > 20.0 { "△" } else { "·" };
    println!("  addictive_gap   {:>6.1}  {} {}", gap, gap_marker, scores.interpretation);
    println!();

    println!("  top regions:");
    for r in &scores.top_regions {
        println!("    {:<24} {:>5.2}  [{}]", r.roi, r.activation, r.primary_subscale);
    }
    println!();
}

fn bar(value: f64) -> String {
    let filled = (value / 100.0 * 20.0).round() as usize;
    let empty = 20usize.saturating_sub(filled);
    format!("[{}{}]", "█".repeat(filled), "░".repeat(empty))
}
