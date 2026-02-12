function renderChart(userSkills) {
    const data = CLUSTERS.map(c =>
        c.skills.filter(s => userSkills.includes(s)).length
    );

    const canvas = document.getElementById("similarityChart");
    const ctx = canvas.getContext("2d");

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    data.forEach((value, index) => {
        ctx.fillStyle = "#2563eb";
        ctx.fillRect(50 + index * 150, 200 - value * 30, 40, value * 30);
        ctx.fillText(`Cluster ${index}`, 50 + index * 150, 220);
    });
}
