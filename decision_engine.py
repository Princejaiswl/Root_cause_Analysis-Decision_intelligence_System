def decide_action(row):
    actions = []

    severity = "LOW"
    priority = 3
    confidence = 0.50
    impact = "Minor"

    # CPU issue
    if row["cpu"] > 85:
        actions.append(
            f"Scale up CPU for {row['service']} on {row['node']}"
        )
        severity = "HIGH"
        priority = 1
        confidence = 0.90
        impact = "Service Degradation"

    # Memory issue
    if row["memory"] > 90:
        actions.append(
            f"Restart {row['service']} on {row['node']}"
        )
        severity = "CRITICAL"
        priority = 1
        confidence = 0.95
        impact = "Service Outage"

    # Latency issue
    if row["latency"] > 350:
        actions.append(
            f"Check network for {row['service']} on {row['node']}"
        )
        severity = "MEDIUM"
        priority = 2
        confidence = 0.85
        impact = "User Experience Impact"

    # Deployment-related failure
    failure = row.get("failure", 0)

    if row["event_type"] == "deploy" and failure == 1:
        actions.append(
            f"Rollback deployment of {row['service']}"
        )
        severity = "CRITICAL"
        priority = 1
        confidence = 0.97
        impact = "Production Instability"

    if not actions:
        actions.append("No action needed")

    return {
        "actions": actions,
        "severity": severity,
        "priority": priority,
        "confidence": confidence,
        "impact": impact
    }
