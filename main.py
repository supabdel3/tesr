from fastapi import FastAPI, Query
from fastapi.responses import HTMLResponse
import json

app = FastAPI()

with open("data.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

@app.get("/markets")
def get_markets(org: str | None = Query(default=None)):
    if org:
        return [m for m in markets if f"orgAcronyme={org}" in m["url"]]
    return markets

@app.get("/", response_class=HTMLResponse)
def index():
    return """
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Les Marchés</title>
</head>
<body>

<h2>Liste des marchés publics</h2>

<input type="text" id="org" placeholder="orgAcronyme (ex: p8x)">
<button onclick="loadData()">Filtrer</button>

<br><br>

<table border="1" cellpadding="8">
  <thead>
    <tr>
      <th>URL</th>
      <th>Date mise en ligne</th>
      <th>First seen</th>
    </tr>
  </thead>
  <tbody id="data"></tbody>
</table>

<script>
function loadData() {
  const org = document.getElementById("org").value;
  let url = "/markets";
  if (org) {
    url += "?org=" + encodeURIComponent(org);
  }

  fetch(url)
    .then(res => res.json())
    .then(data => {
      const tbody = document.getElementById("data");
      tbody.innerHTML = "";
      data.forEach(item => {
        const row = `
          <tr>
            <td><a href="${item.url}" target="_blank">Lien</a></td>
            <td>${item.date_mise_en_ligne || "-"}</td>
            <td>${item.first_seen}</td>
          </tr>
        `;
        tbody.innerHTML += row;
      });
    });
}

// تحميل أولي
loadData();
</script>

</body>
</html>
"""
