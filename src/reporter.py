from src.metrics import get_metrics

def generate_report(issues, tree, output_path):
    report = generate_report_string(issues, tree)
    with open(output_path, "w") as f:
        f.write(report)

def generate_report_string(issues, tree):
    metrics = get_metrics(tree)

    report = "# 🧠 AI Code Review Report\n\n"

    report += "## 📊 Code Metrics\n"
    for k, v in metrics.items():
        report += f"- **{k.replace('_',' ').title()}**: {v}\n"

    report += "\n## ⚠️ Issues Found\n"
    if issues:
        for issue in issues:
            report += f"- {issue}\n"
    else:
        report += "✅ No issues found\n"

    return report
