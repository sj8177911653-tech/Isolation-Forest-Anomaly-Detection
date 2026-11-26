
const form = document.getElementById("uploadForm");
const fileInput = document.getElementById("csvFile");
const message = document.getElementById("message");
const button = document.getElementById("detectBtn");

const contamination = document.getElementById("contamination");
const estimators = document.getElementById("estimators");

contamination.addEventListener("input", () => {
    document.getElementById("contValue").textContent = contamination.value;
});

estimators.addEventListener("input", () => {
    document.getElementById("estValue").textContent = estimators.value;
});

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    if (!fileInput.files.length) {
        message.textContent = "Please select a CSV file.";
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);
    formData.append("contamination", contamination.value);
    formData.append("estimators", estimators.value);

    button.disabled = true;
    button.textContent = "Analyzing...";
    message.textContent = "Running Isolation Forest...";

    try {
        const response = await fetch("/detect", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Detection failed.");
        }

        document.getElementById("totalCount").textContent = data.total_records;
        document.getElementById("normalCount").textContent = data.normal;
        document.getElementById("anomalyCount").textContent = data.anomalies;

        drawChart(data);
        updateTable(data);

        message.textContent = "Anomaly detection completed successfully!";
        message.style.color = "green";

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "red";
    } finally {
        button.disabled = false;
        button.textContent = "Detect Anomalies";
    }
});

function drawChart(data) {
    const normal = data.points.filter(p => p.label === "Normal");
    const anomalies = data.points.filter(p => p.label === "Anomaly");

    const traces = [
        {
            x: normal.map(p => p.x),
            y: normal.map(p => p.y),
            mode: "markers",
            type: "scatter",
            name: "Normal",
            marker: { color: "#2563eb", size: 8 }
        },
        {
            x: anomalies.map(p => p.x),
            y: anomalies.map(p => p.y),
            mode: "markers",
            type: "scatter",
            name: "Anomaly",
            marker: { color: "#ef4444", size: 11, symbol: "x" }
        }
    ];

    Plotly.react("chart", traces, {
        title: "Normal vs Anomalous Data Points",
        xaxis: { title: data.x_feature },
        yaxis: { title: data.y_feature },
        template: "plotly_white",
        height: 480
    }, { responsive: true });
}

function updateTable(data) {
    const tbody = document.getElementById("resultsBody");
    tbody.innerHTML = "";

    data.points.forEach(point => {
        const row = document.createElement("tr");

        [
            point.x.toFixed(4),
            point.y.toFixed(4),
            point.label,
            point.score.toFixed(5)
        ].forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        tbody.appendChild(row);
    });
}
