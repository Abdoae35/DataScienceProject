import base64
import json
from pathlib import Path

nb_path = Path("/Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb")
fig_dir = Path("/Users/macbookpro/Desktop/DataSciencePRoject/doc/report_builder/figures")
fig_dir.mkdir(parents=True, exist_ok=True)

nb = json.loads(nb_path.read_text(encoding="utf-8"))

cell_to_fig = {
    "cell-3-1-missingno-diagnosis": "fig1_missingno_diagnosis.png",
    "cell-3-3-distribution-plot-and-export": "fig2_imputation_distributions.png",
    "cell-4-4-chart1-correlations": "fig3_chart1_driver_correlations.png",
    "cell-4-5-chart2-pm25-scatter": "fig4_chart2_pm25_vs_life_expectancy.png",
    "cell-4-6-chart3-healthcare-hospital": "fig5_chart3_healthcare_and_beds.png",
    "cell-4-7-chart4-buffering-violin": "fig6_chart4_healthcare_buffering_violin.png",
    "cell-4-8-chart5-temporal-trends": "fig7_chart5_temporal_trajectories.png",
}

saved = 0
for cell in nb["cells"]:
    cid = cell.get("id")
    if cid in cell_to_fig:
        for out in cell.get("outputs", []):
            if out.get("output_type") == "display_data" and "image/png" in out.get("data", {}):
                raw_png = base64.b64decode(out["data"]["image/png"])
                dest = fig_dir / cell_to_fig[cid]
                dest.write_bytes(raw_png)
                print(f"[EXTRACTED] {dest.name} ({len(raw_png) / 1024:.1f} KB)")
                saved += 1

assert saved == 7, f"Expected 7 figures, extracted {saved}"
print(f"Successfully extracted all {saved} notebook figures into doc/report_builder/figures/")
