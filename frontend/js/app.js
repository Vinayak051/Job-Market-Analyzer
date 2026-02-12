function analyzeProfile() {
    const skills = document
        .getElementById("skillsInput")
        .value.toLowerCase()
        .split(",")
        .map(s => s.trim());

    let bestMatch = null;
    let maxScore = -1;

    CLUSTERS.forEach(cluster => {
        let score = cluster.skills.filter(s => skills.includes(s)).length;
        if (score > maxScore) {
            maxScore = score;
            bestMatch = cluster;
        }
    });

    document.getElementById("roleOutput").innerText =
        bestMatch ? bestMatch.role : "No suitable role found";

    document.getElementById("clusterOutput").innerText =
        bestMatch ? `Cluster ID: ${bestMatch.id}` : "—";

    renderChart(skills);
}
